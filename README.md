# DogBot (WuffChat)

[![CI](https://github.com/kemperfekt/dogbot/actions/workflows/ci.yml/badge.svg)](https://github.com/kemperfekt/dogbot/actions/workflows/ci.yml)

A chat assistant that explains a dog's behaviour from the dog's point of view, based on four instincts (hunting, territorial, pack, sexual) and the training content of Philipp Kemper, who writes the knowledge base.

**Status (November 2026):** V2 is closed; it reflects the state of August 2025. The V2 backend is shut down. V3 is being rebuilt in this repository; see the issues and `docs/adr/`.

**Baseline (December 2026, #18):** Balu's prompt `balu-v7` on `gpt-5.4-mini` meets 88.0 % of the 163 test-set criteria over two runs (target 85 %), and the edge cases S17 to S19 pass in both. In the groundedness check, 76 % of Balu's advice comes from the knowledge base, and he gives web advice in none of the eight trap scenarios. Reports are in [`evaluation/reports/`](evaluation/reports/).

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

## State and lessons learned

V2 is closed with the tag `v2-final` in all five repositories. All links below point to that tag.

### What V2 achieved

- **A complete conversation from start to finish.** A dog owner describes a behaviour and gets the explanation from the dog's perspective, an exercise and the option to give feedback. The steps are defined in [`flow_models.py`](https://github.com/kemperfekt/dogbot-api/blob/v2-final/src/models/flow_models.py) and run by [`flow_engine.py`](https://github.com/kemperfekt/dogbot-api/blob/v2-final/src/core/flow_engine.py).
- **Answers grounded in the knowledge base.** Weaviate finds the matching symptom and instinct texts, loaded from [`dogbot_content.xlsx`](https://github.com/kemperfekt/dogbot-data/tree/v2-final/data) by dogbot-data; GPT-4 only phrases them.
- **Live in production.** Deployed on Scalingo on 2025-05-30, with a PWA frontend ([dogbot-web](https://github.com/kemperfekt/dogbot-web/tree/v2-final)) and a landing page ([dogbot-www](https://github.com/kemperfekt/dogbot-www/tree/v2-final)). The deployment was shut down in late 2025 for cost reasons.
- **Basic protection.** API key per request, rate limiting and session tokens with expiry ([`src/core/security/`](https://github.com/kemperfekt/dogbot-api/tree/v2-final/src/core/security), [`test_security.py`](https://github.com/kemperfekt/dogbot-api/blob/v2-final/tests/test_security.py)).

### What V2 did not achieve

- **No free conversation.** Every turn is bound to a state. Answers that did not fit the expected step led to repetitions and dead ends. The "enhanced FSM" until 2025-06-27 softened this with better prompts, but kept the fixed steps.
- **No secret API key.** The frontend sends the key from the browser ([`Chat.jsx`](https://github.com/kemperfekt/dogbot-web/blob/v2-final/src/components/Chat.jsx)), so it was effectively public. It is worthless since the backend is shut down.
- **No real users.** V2 was live, but only tested by its developer; there was no feedback from dog owners.
- **No measured quality.** There was no test set; improvements were judged case by case. Unit tests covered the code, not the quality of the answers, and some frontend tests are outdated (kemperfekt/dogbot-web#6).

### The first V3 attempt

From June to August 2025 a hand-built agent architecture with beliefs, goals and a flow tuner replaced the state machine ([`src/v3/` on `feature/agentic-v0.3`](https://github.com/kemperfekt/dogbot-api/tree/feature/agentic-v0.3/src/v3)). It never completed the happy path: the agent extracted the dog's name, breed and concern correctly, but the goals were not marked as done, so it kept asking for the same information. Several rounds of fixes in the goal and belief logic did not solve this. That was one reason the attempt was abandoned, and the frontend was reset to the V2 API on 2025-08-22.

### Lessons for V3

1. Fixed rules in code for conversation logic made the bot rigid; in V3 the model leads the conversation and code only enforces hard limits.
2. Rebuilding an agent framework by hand (beliefs, goals, planners) added complexity without better answers; this ended the first V3 attempt.
3. Quality needs a yardstick: V3 starts with a test set and a score per run.
4. Keys belong on the server: any key in V3 lives only in environment variables (story 5.4).
5. Keep work leftovers out of the repository from the start: logs, coverage files and debug scripts had to be removed afterwards (V.3).

## License

See [LICENSE](LICENSE).
