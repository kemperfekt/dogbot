# DogBot (WuffChat)

[![CI](https://github.com/attentionmatters-dev/dogbot/actions/workflows/ci.yml/badge.svg)](https://github.com/attentionmatters-dev/dogbot/actions/workflows/ci.yml)

A chat in which the dog **Balu** explains a dog's behaviour from the dog's point of view. Balu explains behaviour through four instincts (hunting, territorial, pack, sexual), based on the training content of Philipp Kemper, who writes the knowledge base. The public name is WuffChat; Balu speaks German.

**Status (December 2026):** V3 is a release candidate. Balu runs on [fruehlux](https://github.com/attentionmatters-dev/fruehlux) with his own chat page and meets the quality target (see [Quality](#quality)). The chat is live at [app.wuffchat.de](https://app.wuffchat.de), open without login, with two free trial conversations per visitor.

## How V3 works

```mermaid
flowchart LR
    U[Visitor's browser] -->|HTTPS| T[fruehlux ingress]
    T --> S
    subgraph C[DogBot container]
        S[Chat page] --> A[Chat API with limits]
        A --> G[Agent core]
    end
    G -->|prompt + whole knowledge base + history| O[OpenAI Responses API]
```

- **The model leads the conversation** ([ADR-002](docs/adr/ADR-002-model-leads-the-conversation.md)). Each message is one call to the OpenAI Responses API ([ADR-008](docs/adr/ADR-008-runtime-model-openai.md)) with Balu's prompt ([`balu.md`](app/dogbot/balu.md)), the whole knowledge base and the conversation so far. There is no state machine and no agent framework; code only enforces hard limits.
- **Knowledge in the context, not in a database** ([ADR-003](docs/adr/ADR-003-no-vector-database-in-mvp.md), [ADR-009](docs/adr/ADR-009-knowledge-in-context.md)). The knowledge base in [`knowledge/`](knowledge/) (about 55,000 tokens) is sent with every call; the prompt cache keeps this cheap.
- **One small container** ([ADR-010](docs/adr/ADR-010-lean-chat-ui.md)). The same Python process serves the static chat page and the API ([`app/`](app/README.md)). Conversations live only in memory; a restart ends them.
- **Cost protection in the application.** Two trial conversations per visitor with at most 10 messages each, rate limits per client, and a daily budget of 0.50 USD; the spend limit of the OpenAI project (20 USD a month) is the last line ([`app/README.md`](app/README.md)).
- **No keys in the repository or the page.** The OpenAI key lives only in GitHub secrets and in a Kubernetes secret on fruehlux ([`docs/openai.md`](docs/openai.md)).

## Quality

A test set of 21 scenarios with 163 criteria is the yardstick ([ADR-005](docs/adr/ADR-005-test-set-as-quality-yardstick.md), [`evaluation/`](evaluation/README.md)). A simulated dog owner talks to Balu, and a stronger model grades each criterion; Philipp spot-checks the grading. The target: at least 85 % of the criteria, and the edge cases S17 to S19 (staying in role, off-topic, emergency for the vet) without exception.

| Measure (December 2026, prompt `balu-v7`, `gpt-5.4-mini`) | Result | Target |
| --- | --- | --- |
| Criteria met, two runs pooled | 88.0 % (89.0 % and 87.1 %) | ≥ 85 % |
| Edge cases S17 to S19 | pass in both runs | always |
| Advice taken from the knowledge base, not from the web | 76 %; web advice in 0 of 8 trap scenarios | – |
| Answer time p50 / p95 | 2.4 s / 4.1 s | ≤ 8 s |
| Model cost per conversation | about 0.015 USD | ≤ 0.05 USD |

Reports are in [`evaluation/reports/`](evaluation/reports/), quality goals in [`docs/quality.md`](docs/quality.md). Every change to prompt, knowledge or model is measured again before it is merged. Outcome KPIs for the project page are in [`docs/outcome-kpis.md`](docs/outcome-kpis.md).

## Start, stop and deploy

DogBot builds, fruehlux runs ([ADR-007](docs/adr/ADR-007-hosting-on-fruehlux.md)). No one runs commands on the cluster; every step is a change in Git.

- **New version:** every merge to `main` publishes the image `ghcr.io/attentionmatters-dev/dogbot`; fruehlux picks it up by pull request and deploys it.
- **Start or stop:** set `replicas` to `1` or `0` in [`apps/dogbot/deployment.yaml`](https://github.com/attentionmatters-dev/fruehlux/blob/main/apps/dogbot/deployment.yaml) in fruehlux.
- **Details and open questions** between the two projects: [`docs/deployment/`](docs/deployment/README.md).

Run locally (needs `OPENAI_API_KEY`):

```bash
uv sync
uv run uvicorn dogbot.api:app --port 8000   # chat on http://localhost:8000
tools/check.sh                               # all checks as in CI
```

## Repository

| Path | Content |
| --- | --- |
| [`app/`](app/README.md) | The application: prompt, agent core, chat API, limits, chat page |
| [`knowledge/`](knowledge/README.md) | Knowledge base, written by Philipp Kemper, converted from V2 |
| [`evaluation/`](evaluation/README.md) | Test set, evaluation and groundedness check, reports |
| [`docs/adr/`](docs/adr/) | Architecture decisions |
| [`docs/deployment/`](docs/deployment/README.md) | Exchange with fruehlux |
| `tools/`, `.github/` | Checks and CI, shared with fruehlux ([`docs/factory.md`](docs/factory.md)) |

## How it is built

Philipp works as architect: he sets the goal of each story, approves decisions, prompts and knowledge texts, and merges. Claude (Anthropic's AI assistant) implements within that frame; CI is the binding control. The work is planned as [issues](https://github.com/attentionmatters-dev/dogbot/issues) with epics E0 to E6.

## Timeline

| Period | Version | What happened |
| --- | --- | --- |
| Apr–May 2025 | V1 | First prototype: GPT agents with a dummy flow, MVP tagged `v1.30-stable` on 2025-05-21 |
| May–Jun 2025 | V2 | Rebuilt with a state machine (FSM) and Weaviate, deployed on Scalingo on 2025-05-30; extended as "enhanced FSM" until 2025-06-27 |
| Jun–Aug 2025 | First V3 attempt | Hand-built agent architecture (beliefs, goals, tools); abandoned, frontend reset to the V2 API on 2025-08-22 |
| Late 2025 | V2 | Shut down for cost reasons; closed with the tag `v2-final` |
| Nov–Dec 2026 | V3 | New build in this repository: test set first, then prompt, agent core, chat API, container image, chat page; runs on fruehlux since 2026-12-09 |

## V2 and the first V3 attempt

V2 lives in the repositories [dogbot-api](https://github.com/attentionmatters-dev/dogbot-api) (backend), [dogbot-web](https://github.com/attentionmatters-dev/dogbot-web) (chat frontend), [dogbot-data](https://github.com/attentionmatters-dev/dogbot-data) (knowledge base and Weaviate loader) and [dogbot-www](https://github.com/attentionmatters-dev/dogbot-www) (landing page). They are reference only and are not changed for V3. The `wuff-*` repositories are snapshots made for external demos in August 2025.

### State and lessons learned of V2

V2 is closed with the tag `v2-final` in all five repositories. All links below point to that tag.

#### What V2 achieved

- **A complete conversation from start to finish.** A dog owner describes a behaviour and gets the explanation from the dog's perspective, an exercise and the option to give feedback. The steps are defined in [`flow_models.py`](https://github.com/attentionmatters-dev/dogbot-api/blob/v2-final/src/models/flow_models.py) and run by [`flow_engine.py`](https://github.com/attentionmatters-dev/dogbot-api/blob/v2-final/src/core/flow_engine.py).
- **Answers grounded in the knowledge base.** Weaviate finds the matching symptom and instinct texts, loaded from [`dogbot_content.xlsx`](https://github.com/attentionmatters-dev/dogbot-data/tree/v2-final/data) by dogbot-data; GPT-4 only phrases them.
- **Live in production.** Deployed on Scalingo on 2025-05-30, with a PWA frontend ([dogbot-web](https://github.com/attentionmatters-dev/dogbot-web/tree/v2-final)) and a landing page ([dogbot-www](https://github.com/attentionmatters-dev/dogbot-www/tree/v2-final)). The deployment was shut down in late 2025 for cost reasons.
- **Basic protection.** API key per request, rate limiting and session tokens with expiry ([`src/core/security/`](https://github.com/attentionmatters-dev/dogbot-api/tree/v2-final/src/core/security), [`test_security.py`](https://github.com/attentionmatters-dev/dogbot-api/blob/v2-final/tests/test_security.py)).

#### What V2 did not achieve

- **No free conversation.** Every turn is bound to a state. Answers that did not fit the expected step led to repetitions and dead ends. The "enhanced FSM" until 2025-06-27 softened this with better prompts, but kept the fixed steps.
- **No secret API key.** The frontend sends the key from the browser ([`Chat.jsx`](https://github.com/attentionmatters-dev/dogbot-web/blob/v2-final/src/components/Chat.jsx)), so it was effectively public. It is worthless since the backend is shut down.
- **No real users.** V2 was live, but only tested by its developer; there was no feedback from dog owners.
- **No measured quality.** There was no test set; improvements were judged case by case. Unit tests covered the code, not the quality of the answers, and some frontend tests are outdated (attentionmatters-dev/dogbot-web#6).

#### The first V3 attempt

From June to August 2025 a hand-built agent architecture with beliefs, goals and a flow tuner replaced the state machine ([`src/v3/` on `feature/agentic-v0.3`](https://github.com/attentionmatters-dev/dogbot-api/tree/feature/agentic-v0.3/src/v3)). It never completed the happy path: the agent extracted the dog's name, breed and concern correctly, but the goals were not marked as done, so it kept asking for the same information. Several rounds of fixes in the goal and belief logic did not solve this. That was one reason the attempt was abandoned, and the frontend was reset to the V2 API on 2025-08-22.

#### Lessons for V3

1. Fixed rules in code for conversation logic made the bot rigid; in V3 the model leads the conversation and code only enforces hard limits.
2. Rebuilding an agent framework by hand (beliefs, goals, planners) added complexity without better answers; this ended the first V3 attempt.
3. Quality needs a yardstick: V3 starts with a test set and a score per run.
4. Keys belong on the server: any key in V3 lives only in environment variables (story 5.4).
5. Keep work leftovers out of the repository from the start: logs, coverage files and debug scripts had to be removed afterwards (V.3).

## License

See [LICENSE](LICENSE).
