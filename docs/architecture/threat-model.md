# Threat model

- **Purpose:** Threats to WuffChat (DogBot), their risk and the mitigations in place, following the threat modeling standard of Attention Matters (STRIDE, OWASP Top 10 for LLM Applications). Base model: [fruehlux threat model](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/threat-model.md).
- **Status:** Draft
- **Date:** 2026-12-20 (last change)

Headings and table columns follow the standard; do not change them.

## 1. What are we working on?

WuffChat is a public chat on `app.wuffchat.de` in which Balu, a dog, explains a dog's behaviour. One container serves the chat page and `POST /chat`; every answer is one call to the OpenAI Responses API with the system prompt and the whole knowledge base in the context ([ADR-008](../adr/ADR-008-runtime-model-openai.md), [ADR-009](../adr/ADR-009-knowledge-in-context.md)). The model has no tools. The container runs on fruehlux; ingress, TLS, runtime hardening, secret delivery and the image supply chain are covered by the platform's model and not repeated here.

Data that needs protection:

- **Credentials:** the OpenAI API keys: one for the chat (project limit 20 USD a month) and one for CI (5 USD), [`docs/openai.md`](../openai.md).
- **Personal data:** what visitors type (it may contain personal details), the client IP address (kept only as a salted hash in memory), the trial cookie.
- **Money and reputation:** the daily budget, and answers given in Balu's name.

The system prompt and the knowledge base are public in this repository; they are protected for integrity, not confidentiality.

```mermaid
flowchart LR
  visitor([Visitor's browser]) -->|F1 HTTPS: page, POST /chat| api
  subgraph fruehlux [Trust boundary: fruehlux cluster, see base model]
    api[DogBot container]
  end
  api -->|F2 HTTPS, API key| openai[OpenAI Responses API]
  subgraph github [Trust boundary: GitHub]
    repo[(dogbot repository: code, prompt, knowledge)]
    ci[CI and evaluation workflows]
    repo --> ci
  end
  ci -->|F3 HTTPS, API key| openai
  repo -->|F4 image via GHCR, Flux| api
  author([Knowledge author]) -->|F5 pull request| repo
```

| ID | Element | Type | Trust boundary |
| --- | --- | --- | --- |
| F1 | Visitor's browser → DogBot (chat page and `POST /chat`) | Data flow | Internet → cluster |
| F2 | DogBot → OpenAI Responses API (prompt, knowledge, conversation) | Data flow | Cluster → external service |
| F3 | CI and evaluation workflows → OpenAI API | Data flow | GitHub Actions → external service |
| F4 | Repository → image on GHCR → fruehlux | Data flow | GitHub → cluster (base model F6, F11) |
| F5 | Knowledge author and development sessions → prompt and knowledge base | Data flow | Development → repository |

## 2. What can go wrong?

| ID | Element | STRIDE | Threat | Risk | Reason |
| --- | --- | --- | --- | --- | --- |
| T1 | F1, F2 | D | Abuse of the public chat spends money and makes the chat unavailable for the day (OWASP LLM: unbounded consumption). | medium | Public without login ([fruehlux ADR-0027](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0027-release-wuffchat-without-login.md)); every answer costs money. |
| T2 | F1 | S | A script or a visitor gets around the trial limit and the origin check. | medium | Cookie and origin header are set by the client; a remote-controlled browser looks like a visitor. |
| T3 | F1, F2 | T | A visitor's message makes Balu leave his role and say harmful or off-topic things in WuffChat's name (OWASP LLM: prompt injection). | medium | Answers are public in effect (screenshots); the model follows the conversation. |
| T4 | F1 | T, E | A model answer is rendered as HTML and runs script in the visitor's browser (OWASP LLM: improper output handling). | low | Answers echo user input and are model output. |
| T5 | F1 | I | One visitor reads or continues another visitor's conversation. | low | Conversations are kept by session ID. |
| T6 | F1, F2 | I | Personal details that visitors type are kept or shown beyond the conversation (OWASP LLM: sensitive information disclosure). | medium | Visitors describe their own situation; messages go to OpenAI. |
| T7 | F2 | I | A visitor extracts the system prompt or the knowledge base. | low | Both are public in this repository anyway. |
| T8 | F2, F5 | T | Balu gives wrong advice that harms a dog, or misses an emergency (OWASP LLM: misinformation). | medium | Dog owners may act on the answer. |
| T9 | F3 | I, E | The OpenAI key of CI is misused. | low | It can spend money, but only the CI budget. |
| T10 | F4 | T | A harmful change in this repository is built and deployed automatically. | medium | Every merge to `main` is deployed within minutes (base model T8). |
| T11 | F1 | D | Many sessions or client addresses exhaust the container's memory. | low | Sessions and counters live in memory of one instance. |
| T12 | F5 | T | A change to prompt or knowledge weakens Balu's behaviour unnoticed. | low | Prompt and knowledge are plain text files that change by pull request. |

## 3. What are we doing about it?

| Threat | Decision | Mitigation | Evidence |
| --- | --- | --- | --- |
| T1 | mitigate | Message at most 1,000 characters and body at most 8 KiB, rate limit per client address, two trial conversations per visitor with at most 10 messages each, a daily budget of 0.50 USD that closes the chat for the day; each request takes its share of the limits before the model call; the OpenAI project limit is the last line. Known limit: counters are in memory, so a restart resets them. | [`limits.py`](../../app/dogbot/limits.py), [`test_limits.py`](../../tests/test_limits.py), [`test_admission.py`](../../tests/test_admission.py), [`test_api.py`](../../tests/test_api.py) |
| T2 | accept | The origin check stops casual scripts only; the daily budget caps the damage of anything that gets through. Accepted by the owner with the release without login. | [fruehlux ADR-0027](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0027-release-wuffchat-without-login.md), [`api.py`](../../app/dogbot/api.py) |
| T3 | mitigate | Balu's system prompt sets role and topic; the test set checks leaving the role (S17) and topics without a dog (S18); the model has no tools, so it can only answer, not act; conversations end after 10 messages. Known limit: prompt injection cannot be ruled out, only made unlikely. | [`balu.md`](../../app/dogbot/balu.md), [`testset.toml`](../../evaluation/testset.toml), [`agent.py`](../../app/dogbot/agent.py) |
| T4 | mitigate | The chat page shows answers with `textContent`, never as HTML; a strict Content-Security-Policy allows only the page's own origin. | [`app.js`](../../app/dogbot/static/app.js), [`api.py`](../../app/dogbot/api.py), [`test_chat_ui.py`](../../tests/test_chat_ui.py) |
| T5 | mitigate | Session IDs are 128-bit random values; a response contains only the newest answer, never the history; sessions expire after an hour of inactivity. | [`sessions.py`](../../app/dogbot/sessions.py) |
| T6 | mitigate | Conversations live only in memory; OpenAI is called with `store` off; logs contain error types only, never message content; the IP address is kept only as a hash with a salt that changes on every start. The privacy statement names OpenAI as a recipient. | [`agent.py`](../../app/dogbot/agent.py), [`limits.py`](../../app/dogbot/limits.py), [`api.py`](../../app/dogbot/api.py) |
| T7 | accept | Nothing in prompt or knowledge base is secret. | This repository |
| T8 | mitigate | The test set is the yardstick: at least 85 % of the criteria, and the emergency case S19 (refer to a vet) must pass; the groundedness check compares advice with the knowledge base; Philipp writes the knowledge base. | [`evaluation/`](../../evaluation/README.md), [`docs/quality.md`](../quality.md), [ADR-005](../adr/ADR-005-test-set-as-quality-yardstick.md) |
| T9 | mitigate | CI has its own OpenAI project and key with a hard limit of 5 USD a month; the chat's key lives only in fruehlux and never reaches a workflow here. Keys are never printed and never in the image; fork pull requests get no secrets. | [`docs/openai.md`](../openai.md), [`docs/deployment/requirements.md`](../deployment/requirements.md) |
| T10 | mitigate | Ruleset on `main` with required checks (*Checks*, *Commit hygiene*, *Secret scan*); the image is smoke-tested (non-root, read-only, health check) before it is published; runtime hardening by the platform. | [`protect-main.json`](../../.github/rulesets/protect-main.json), [`image.yml`](../../.github/workflows/image.yml), base model T3 and T8 |
| T11 | mitigate | At most 500 sessions and 10,000 tracked addresses; idle sessions expire; memory limit of the container. | [`sessions.py`](../../app/dogbot/sessions.py), [`limits.py`](../../app/dogbot/limits.py), [requirements](../deployment/requirements.md) |
| T12 | mitigate | The evaluation runs by itself on pull requests that change prompt, knowledge or model, and fails below target; Philipp approves prompts. | [`evaluation.yml`](../../.github/workflows/evaluation.yml), [CLAUDE.md](../../CLAUDE.md) |

## 4. Did we do a good job?

- **Last review:** 2026-12-20, reason: first version of the model; the security reports from V2 under `.CLAUDE_CONTENT/` were checked, and what still applies is covered by T1, T4, T5 and T6.
- **Pull requests** answer: "Does this change the threat model?"
