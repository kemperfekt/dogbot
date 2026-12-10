"""Chat API (story 2.4, #17): one endpoint for the chat, one for health checks.

Run: uv run uvicorn dogbot.api:app --host 0.0.0.0 --port 8000
Needs OPENAI_API_KEY in the environment. Answers are not streamed (p95 below 3 s).

POST /chat  {"message": "...", "session_id": "..."}  ->  {"session_id": "...", "answer": "..."}
            Without session_id a new conversation starts.
GET /healthz  ->  200 "ok", without calling the model.
GET /  ->  the chat UI (ADR-010), files in `static/`.
"""

import json
import logging
from pathlib import Path

from starlette.applications import Starlette
from starlette.concurrency import run_in_threadpool
from starlette.requests import Request
from starlette.responses import FileResponse, JSONResponse, PlainTextResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles

from . import limits
from .agent import Agent
from .openai_api import Client, create_response
from .sessions import Busy, Sessions

log = logging.getLogger("dogbot")

# Chat UI (ADR-010): one static page from the same origin as /chat.
STATIC = Path(__file__).parent / "static"
PAGE_HEADERS = {
    "Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; "
    "form-action 'self'",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
}


def error(status: int, message: str) -> JSONResponse:
    return JSONResponse({"error": message}, status_code=status)


def create_app(
    agent: Agent | None = None,
    client: Client = create_response,
    sessions: Sessions | None = None,
    rate: limits.RateLimit | None = None,
) -> Starlette:
    agent = agent or Agent()
    sessions = Sessions() if sessions is None else sessions
    rate = rate or limits.RateLimit()

    async def chat(request: Request) -> JSONResponse:
        ip = limits.client_ip(
            request.headers.get("x-forwarded-for"), request.client and request.client.host
        )
        if over := rate.check(ip):
            reason, retry = over
            text = {
                "ip": "Too many messages; please wait a moment.",
                "day": "Balu is resting for today; please come back tomorrow.",
            }[reason]
            return JSONResponse(
                {"error": text}, status_code=429, headers={"Retry-After": str(retry)}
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
        session_id = session_id or sessions.start()
        try:
            history = sessions.take(session_id)
        except Busy:
            return error(409, "Balu is still answering the previous message.")
        if history is None:
            return error(404, "Unknown or expired session; start without session_id.")
        if sum(item.get("role") == "user" for item in history) >= limits.MAX_TURNS:
            sessions.finish(session_id, None)
            return error(409, "This conversation is long enough; please start a new one.")
        turn = [{"role": "user", "content": message.strip()}]
        new_items = None
        try:
            answer = await run_in_threadpool(agent.answer, history + turn, client)
            new_items = turn + answer.output
        except Exception as exc:  # the model call failed; the session stays as it was
            log.error("model call failed: %s", type(exc).__name__)
            return error(502, "Balu cannot answer right now. Please try again later.")
        finally:
            sessions.finish(session_id, new_items)
        return JSONResponse({"session_id": session_id, "answer": answer.text})

    async def healthz(request: Request) -> PlainTextResponse:
        return PlainTextResponse("ok")

    async def page(request: Request) -> FileResponse:
        return FileResponse(STATIC / "index.html", headers=PAGE_HEADERS)

    return Starlette(
        routes=[
            Route("/", page),
            Route("/chat", chat, methods=["POST"]),
            Route("/healthz", healthz),
            Mount("/static", StaticFiles(directory=STATIC), name="static"),
        ]
    )


def __getattr__(name: str) -> Starlette:
    # `uvicorn dogbot.api:app` builds the app on first access, so importing stays cheap.
    if name == "app":
        globals()["app"] = create_app()
        return globals()["app"]
    raise AttributeError(name)
