# app

The V3 application: agent core (story 2.3) and chat API (story 2.4).

| File | Content |
| --- | --- |
| `dogbot/balu.md` | Balu's system prompt (story 2.2, #15), German. Philipp approves every change; every change is measured on the test set (ADR-005). |
| `dogbot/prompt.py` | Loads the prompt; `NAME` is its version label in evaluation reports. |
| `dogbot/agent.py` | Agent core (story 2.3, #16): one call to the OpenAI Responses API per message, with the system prompt, the whole knowledge base (ADR-009) and the conversation history. The caller owns the history (ADR-002). |
| `dogbot/knowledge.py` | Reads `knowledge/` as one text for the context. |
| `dogbot/api.py` | Chat API (story 2.4, #17), Starlette: `POST /chat` with `{"message", "session_id"}` returns `{"session_id", "answer"}`; without `session_id` a new conversation starts. `GET /healthz` answers `ok` without calling the model. Only requests from the chat page itself reach the model: `POST /chat` needs an `Origin` that matches the host and, if the browser sends it, `Sec-Fetch-Site: same-origin` (stops plain scripts, not a remote-controlled browser). Every response sends `X-Robots-Tag: noindex, nofollow`; `GET /robots.txt` lets search engines read the page so that they see it, and keeps out `/chat` and crawlers that collect training data. |
| `dogbot/static/` | Chat UI (story 4.2, #23, ADR-010): `index.html`, `style.css`, `app.js`, plain JavaScript without a build step, served at `GET /`. Keeps only the `session_id` in the browser tab (`sessionStorage`); shows answers as text, never as HTML. |
| `dogbot/sessions.py` | Sessions in memory: only the history per session (ADR-002), kept on the server so that clients cannot forge Balu's answers. At most 500 sessions, idle ones expire after one hour; a restart ends running conversations. |
| `dogbot/limits.py` | Basic protection (story 4.3, #24, #79): message at most 1,000 characters, body at most 8 KiB, 6 messages per minute and 40 per hour per client IP, 300 messages per day for the instance. Two trial conversations per visitor, at most 10 messages each, then `403` with `{"code": "trial_over"}` and the UI shows a note with an e-mail link (German or English by browser language); a cookie `wuffchat_trial` (HttpOnly, Secure, 30 days) counts the conversations of a browser, and a client IP may start at most 2 conversations in 24 hours. A daily budget of 0.50 USD, counted from the usage OpenAI reports, stops model calls until the next UTC day. Client IPs are kept only as salted hashes; counters are in memory and reset on restart. |
| `dogbot/openai_api.py` | Minimal Responses API client with retries, standard library only. |

Run locally (needs `OPENAI_API_KEY`): `uv run uvicorn dogbot.api:app --port 8000`. The container image (`Dockerfile` in the repository root) runs the same command as user 10001 on a read-only file system; the workflow *Image* builds and smoke-tests it and publishes it from `main`.

`tools/check_imports.py` (run by `tools/check.sh`) allows only the standard library and approved packages here; agent frameworks and state-machine libraries fail (ADR-002).

See `CLAUDE.md` for the guardrails.
