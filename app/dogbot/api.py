"""Chat API (story 2.4, #17): one endpoint for the chat, one for health checks.

Run: uv run uvicorn dogbot.api:app --host 0.0.0.0 --port 8000
Needs OPENAI_API_KEY in the environment. Answers are not streamed (p95 below 3 s).

POST /chat  {"message": "...", "session_id": "..."}  ->  {"session_id": "...", "answer": "..."}
            Without session_id a new conversation starts. Each visitor gets two trial
            conversations (limits.py); after them, 403 with {"code": "trial_over"}.
            Only requests from the chat page itself are accepted (Origin, Sec-Fetch-Site).
GET /healthz  ->  200 "ok", without calling the model.
GET /robots.txt  ->  lets search engines read the page, so that they see the noindex.
Every response carries X-Robots-Tag noindex: the demo stays out of search results.
GET /  ->  the chat UI (ADR-010), files in `static/`.
"""

import json
import logging
from pathlib import Path

from starlette.applications import Starlette
from starlette.concurrency import run_in_threadpool
from starlette.middleware import Middleware
from starlette.requests import Request
from starlette.responses import FileResponse, JSONResponse, PlainTextResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from . import limits
from .agent import Agent
from .openai_api import Client, create_response
from .sessions import Busy, Sessions

log = logging.getLogger("dogbot")

# Chat UI (ADR-010): one static page from the same origin as /chat.
STATIC = Path(__file__).parent / "static"
# The demo stays out of search results. A crawler sees the noindex only if robots.txt lets
# it read the page; a blocked address can still be listed because other pages link to it.
# Reading pages costs nothing: only POST /chat calls the model. Crawlers that collect
# training data stay out, as on attentionmatters.dev.
NO_ROBOTS = (b"x-robots-tag", b"noindex, nofollow")
ROBOTS_TXT = """\
User-agent: *
Disallow: /chat

User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: CCBot
User-agent: meta-externalagent
Disallow: /
"""
PAGE_HEADERS = {
    "Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; "
    "form-action 'self'",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
}
POLICY = [(name.lower().encode(), value.encode()) for name, value in PAGE_HEADERS.items()]


class ResponseHeaders:
    """Adds X-Robots-Tag and the page policy to every response, also to static files."""

    def __init__(self, app: ASGIApp):
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        async def tagged(message: Message) -> None:
            if message["type"] == "http.response.start":
                message["headers"] = [*message["headers"], NO_ROBOTS, *POLICY]
            await send(message)

        await self.app(scope, receive, tagged)


def error(status: int, message: str) -> JSONResponse:
    return JSONResponse({"error": message}, status_code=status)


def from_chat_page(request: Request) -> bool:
    """True if a browser sent the request from the chat page itself.

    Browsers set `Origin` on every POST and, since 2023, `Sec-Fetch-Site`; plain scripts
    usually send neither. This stops casual scripts, not a remote-controlled browser:
    the daily budget stays the hard limit.
    """
    site = request.headers.get("sec-fetch-site")
    if site is not None and site != "same-origin":
        return False
    origin = request.headers.get("origin", "")
    host = request.headers.get("host", "")
    return bool(host) and origin.split("://", 1)[-1] == host


def trial_over() -> JSONResponse:
    """The visitor's trial conversations are used up; the UI shows how to get in touch."""
    return JSONResponse(
        {"error": "The trial conversations are used up.", "code": "trial_over"}, status_code=403
    )


def create_app(
    agent: Agent | None = None,
    client: Client = create_response,
    sessions: Sessions | None = None,
    rate: limits.RateLimit | None = None,
    trials: limits.Trials | None = None,
    budget: limits.Budget | None = None,
) -> Starlette:
    agent = agent or Agent()
    sessions = Sessions() if sessions is None else sessions
    rate = rate or limits.RateLimit()
    trials = trials or limits.Trials()
    budget = budget or limits.Budget()
    resting = "Balu is resting for today; please come back tomorrow."

    async def chat(request: Request) -> JSONResponse:
        if not from_chat_page(request):
            return error(403, "Requests must come from the chat page.")
        visitor = limits.visitor(
            limits.client_ip(
                request.headers.get("x-forwarded-for"), request.client and request.client.host
            )
        )
        if retry := rate.check(visitor):
            return JSONResponse(
                {"error": "Too many messages; please wait a moment."},
                status_code=429,
                headers={"Retry-After": str(retry)},
            )
        raw = b""
        async for chunk in request.stream():
            raw += chunk
            if len(raw) > limits.MAX_BODY_BYTES:
                return error(413, "Request body too large.")
        try:
            body = json.loads(raw)
        except ValueError:
            return error(400, "Body must be JSON.")
        message = body.get("message") if isinstance(body, dict) else None
        session_id = body.get("session_id") if isinstance(body, dict) else None
        if not isinstance(message, str) or not message.strip():
            return error(400, "Field 'message' must be a non-empty string.")
        if session_id is not None and not isinstance(session_id, str):
            return error(400, "Field 'session_id' must be a string.")
        if len(message) > limits.MAX_MESSAGE_CHARS:
            return error(413, f"Message longer than {limits.MAX_MESSAGE_CHARS} characters.")
        session_id = session_id or None  # an empty id starts a new conversation as well
        history, trial = [], None
        if session_id:
            try:
                history = sessions.take(session_id)
            except Busy:
                return error(409, "Balu is still answering the previous message.")
            if history is None:
                return error(404, "Unknown or expired session; start without session_id.")
            if sum(item.get("role") == "user" for item in history) >= limits.MAX_TURNS:
                sessions.finish(session_id, None)
                return trial_over()
        else:
            used = limits.trials_used(request.cookies.get(limits.TRIAL_COOKIE))
            if used < limits.TRIALS_PER_VISITOR:
                trial = trials.take(visitor)
            if trial is None:
                return trial_over()
        # Everything is checked; only now does the request count against the day.
        reserved = budget.reserve()
        if not reserved or not rate.take_day():
            if reserved:
                budget.settle(0.0)
            if trial is not None:
                trials.release(visitor, trial)
            if session_id:
                sessions.finish(session_id, None)
            return JSONResponse(
                {"error": resting}, status_code=429, headers={"Retry-After": "3600"}
            )
        if session_id is None:
            session_id = sessions.start()
            sessions.take(session_id)
        turn = [{"role": "user", "content": message.strip()}]
        new_items = None
        spent = limits.UNKNOWN_COST_USD  # if the request is cancelled, the call still runs
        try:
            answer = await run_in_threadpool(agent.answer, history + turn, client)
            new_items = turn + answer.output
            spent = limits.cost(agent.model, answer.usage)
        except Exception as exc:  # the model call failed; the session stays as it was
            spent = 0.0
            log.error("model call failed: %s", type(exc).__name__)
            return error(502, "Balu cannot answer right now. Please try again later.")
        finally:
            budget.settle(spent)
            sessions.finish(session_id, new_items)
            if new_items is None and trial is not None:
                trials.release(visitor, trial)
        response = JSONResponse({"session_id": session_id, "answer": answer.text})
        if trial is not None:  # the first answer uses up one of the visitor's trial conversations
            used = limits.trials_used(request.cookies.get(limits.TRIAL_COOKIE))
            response.set_cookie(
                limits.TRIAL_COOKIE,
                str(used + 1),
                max_age=limits.TRIAL_COOKIE_SECONDS,
                httponly=True,
                secure=True,
                samesite="strict",
            )
        return response

    async def healthz(request: Request) -> PlainTextResponse:
        return PlainTextResponse("ok")

    async def robots(request: Request) -> PlainTextResponse:
        return PlainTextResponse(ROBOTS_TXT)

    async def page(request: Request) -> FileResponse:
        return FileResponse(STATIC / "index.html")

    return Starlette(
        routes=[
            Route("/", page),
            Route("/chat", chat, methods=["POST"]),
            Route("/healthz", healthz),
            Route("/robots.txt", robots),
            Mount("/static", StaticFiles(directory=STATIC), name="static"),
        ],
        middleware=[Middleware(ResponseHeaders)],
    )


def __getattr__(name: str) -> Starlette:
    # `uvicorn dogbot.api:app` builds the app on first access, so importing stays cheap.
    if name == "app":
        globals()["app"] = create_app()
        return globals()["app"]
    raise AttributeError(name)
