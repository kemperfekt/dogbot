# DogBot (WuffChat)

A chat assistant that explains a dog's behaviour from the dog's point of view, based on four instincts (hunting, territorial, pack, sexual) and the training content of a certified dog-training consultant.

**Status (November 2026):** V2 is closed; it reflects the state of August 2025. The V2 backend is shut down. V3 is being rebuilt in this repository; see the issues and `docs/adr/`.

## Timeline

| Period | Version | What happened |
| --- | --- | --- |
| Apr–May 2025 | V1 | First prototype: GPT agents with a dummy flow, MVP tagged `v1.30-stable` on 2025-05-21 |
| May–Jun 2025 | V2 | Rebuilt with a clean state machine (FSM), deployed on Scalingo on 2025-05-30; extended as "enhanced FSM" until 2025-06-27 |
| Jun–Aug 2025 | First V3 attempt | Agentic architecture (beliefs, goals, tools) on `feature/agentic-v0.3` and a matching frontend; abandoned, frontend reset to the V2 API on 2025-08-22 |
| from Nov 2026 | V3 | New build in this repository: the model leads the conversation, measured against a test set |

## Repositories

| Repository | Content |
| --- | --- |
| [dogbot](https://github.com/kemperfekt/dogbot) | This meta repository: concepts in `.CLAUDE_CONTENT/`, decisions in `docs/adr/`, from now on V3 |
| [dogbot-api](https://github.com/kemperfekt/dogbot-api) | V2 backend (FastAPI, Python); first V3 attempt on branch `feature/agentic-v0.3` |
| [dogbot-web](https://github.com/kemperfekt/dogbot-web) | V2 chat frontend (Vite, React, Tailwind, PWA); first V3 attempt on branch `v3-attempt-1/frontend` |
| [dogbot-data](https://github.com/kemperfekt/dogbot-data) | Knowledge base (`data/dogbot_content.xlsx`) and scripts that load it into Weaviate |
| [dogbot-www](https://github.com/kemperfekt/dogbot-www) | Static landing page for wuffchat.de |

The `wuff-*` repositories are snapshots made for external demos in August 2025. They contain only `main`, without branches and tags.

## How V2 works

```mermaid
flowchart LR
    U[Dog owner] --> W[dogbot-web]
    W -->|X-API-Key| A[dogbot-api]
    A --> F[State machine, 14 steps]
    F --> G[OpenAI GPT-4]
    F --> V[Weaviate]
    V -.loaded by.- D[dogbot-data]
```

- The conversation follows fixed steps, from greeting via symptom, confirmation and context to the explanation from the dog's perspective, an exercise and optional feedback (`dogbot-api/src/models/flow_models.py`, `src/core/flow_engine.py`).
- GPT-4 phrases the answers; Weaviate finds the matching symptom and instinct texts.
- Security: API key per request, rate limiting with slowapi, session tokens with expiry (`dogbot-api/src/core/security/`, `tests/test_security.py`).

## What V2 did not achieve

- **No free conversation.** Every turn is bound to a state. Answers that did not fit the expected step led to repetitions and dead ends. This is the main reason for the V3 approach (ADR-002).
- **No secret API key.** The frontend sends the key from the browser bundle, so it was effectively public.
- **No measured quality.** There was no test set; improvements were judged case by case.

## Lessons for V3

1. Fixed rules in code for conversation logic made the bot rigid; in V3 the model leads the conversation and code only enforces hard limits.
2. Rebuilding an agent framework by hand (beliefs, goals, planners) added complexity without better answers; this ended the first V3 attempt.
3. Quality needs a yardstick: V3 starts with a test set and a score per run.

## License

See [LICENSE](LICENSE).
