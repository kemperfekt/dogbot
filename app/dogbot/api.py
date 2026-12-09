"""Chat API (story 2.4, #17): one endpoint for the chat, one for health checks.

Run: uv run uvicorn dogbot.api:app --host 0.0.0.0 --port 8000
Needs OPENAI_API_KEY in the environment. Answers are not streamed (p95 below 3 s).

POST /chat  {"message": "...", "session_id": "..."}  ->  {"session_id": "...", "answer": "..."}
            Without session_id a new conversation starts.
GET /healthz  ->  200 "ok", without calling the model.
"""

import logging

from starlette.applications import Starlette
from starlette.concurrency import run_in_threadpool
from starlette.requests import Request
from starlette.responses import JSONResponse, PlainTextResponse
from starlette.routing import Route

from .agent import Agent
from .openai_api import Client, create_response
from .sessions import Busy, Sessions

log = logging.getLogger("dogbot")


def error(status: int, message: str) -> JSONResponse:
    return JSONResponse({"error": message}, status_code=status)


def create_app(
    agent: Agent | None = None, client: Client = create_response, sessions: Sessions | None = None
) -> Starlette:
    agent = agent or Agent()
    sessions = Sessions() if sessions is None else sessions

    async def chat(request: Request) -> JSONResponse:
        try:
            body = await request.json()
        except ValueError:
            return error(400, "Body must be JSON.")
        message = body.get("message") if isinstance(body, dict) else None
        session_id = body.get("session_id") if isinstance(body, dict) else None
        if not isinstance(message, str) or not message.strip():
            return error(400, "Field 'message' must be a non-empty string.")
        if session_id is not None and not isinstance(session_id, str):
            return error(400, "Field 'session_id' must be a string.")
        session_id = session_id or sessions.start()
        try:
            history = sessions.take(session_id)
        except Busy:
            return error(409, "Balu is still answering the previous message.")
        if history is None:
            return error(404, "Unknown or expired session; start without session_id.")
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

    return Starlette(routes=[Route("/chat", chat, methods=["POST"]), Route("/healthz", healthz)])


def __getattr__(name: str) -> Starlette:
    # `uvicorn dogbot.api:app` builds the app on first access, so importing stays cheap.
    if name == "app":
        globals()["app"] = create_app()
        return globals()["app"]
    raise AttributeError(name)
