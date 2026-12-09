# app

The V3 application: agent core (story 2.3) and chat API (story 2.4).

| File | Content |
| --- | --- |
| `dogbot/balu.md` | Balu's system prompt (story 2.2, #15), German. Philipp approves every change; every change is measured on the test set (ADR-005). |
| `dogbot/prompt.py` | Loads the prompt; `NAME` is its version label in evaluation reports. |
| `dogbot/agent.py` | Agent core (story 2.3, #16): one call to the OpenAI Responses API per message, with the system prompt, the whole knowledge base (ADR-009) and the conversation history. The caller owns the history (ADR-002). |
| `dogbot/knowledge.py` | Reads `knowledge/` as one text for the context. |
| `dogbot/openai_api.py` | Minimal Responses API client with retries, standard library only. |

`tools/check_imports.py` (run by `tools/check.sh`) allows only the standard library and approved packages here; agent frameworks and state-machine libraries fail (ADR-002).

See `CLAUDE.md` for the guardrails.
