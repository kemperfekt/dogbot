# ADR-010: Lean new chat UI, served by the API

- **Status:** Accepted
- **Date:** 2026-12-10
- **Decided by:** Philipp Kemper (choice of option on 2026-12-10: "new UI, as lean as possible"; the merge of this ADR records it)
- **Issue:** #22 (spike 4.1)

## Context

V3 needs a chat UI in the browser (story 4.2, #23). Two options were open:

- **Reuse the V2 React frontend** (`dogbot-web`): built for V2's state machine and endpoints, with an npm toolchain, a build step and its own dependencies to keep current. CLAUDE.md guardrail 9 makes V2 reference only.
- **Build a lean new UI:** one page for one endpoint (`POST /chat`), written for V3.

Since 2026-12-10, `https://wuffchat.de` routes to DogBot on fruehlux behind a GitHub login (fruehlux PR 59, ADR on the platform login). The owner checks production through the application's own UI (dogbot Q7).

## Decision

A new, lean chat UI:

- **One static page** (HTML, CSS and plain JavaScript in `app/dogbot/static/`), no framework, no npm, no build step.
- **Served by the chat API itself** at `GET /`, from the same container and origin as `POST /chat`. No CORS, no second deployment; the platform login cookie covers both.
- It keeps only the `session_id` in the browser tab; the history stays on the server (ADR-002, `app/README.md`). No keys in the page (guardrail 6).

## Consequences

- No new runtime dependency: Starlette serves the file; the import rule (ADR-002) is unchanged.
- No frontend toolchain to maintain, scan or update; the page is checked by a test (keys, endpoints) and by hand on wuffchat.de.
- Plain JavaScript limits the UI to simple features (message list, input, error and limit messages). A richer UI would need a new ADR.
- `docs/deployment/requirements.md`, row *Network*: the frontend is served by the same container.
