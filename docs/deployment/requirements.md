# DogBot deployment requirements

What DogBot V3 needs from fruehlux. Draft as of 2026-12-09: rows marked *open* wait for a DogBot story; values marked *estimate* are checked once the image runs on fruehlux.

| Topic | Requirement | Source |
| --- | --- | --- |
| Runtime | Python 3.13 web API (Starlette, uvicorn) in one container: `uvicorn dogbot.api:app --host 0.0.0.0 --port 8000`. Endpoints `POST /chat` and `GET /healthz` (`app/README.md`) | `pyproject.toml`, issue #17, Q4 |
| Image | Built, tested and published by this repository's CI to `ghcr.io/kemperfekt/dogbot`, with two tags per build: `sha-<commit>` and `main-<YYYYMMDDHHMMSS>-<short sha>`. The timestamp is the commit time of the `main` commit in UTC, not the build time, so a rerun of an older build never sorts as newest; because `main` only receives squash merges, commit time follows merge order. The short sha has 7 characters. Both tags are immutable: CI does not push a tag that already exists. fruehlux selects the newest image by sorting the timestamp, e.g. with the pattern `^main-(?P<ts>[0-9]{14})-[0-9a-f]{7}$`. Private until story V.5, then public. While private, fruehlux pulls with a dedicated personal access token (classic) with scope `read:packages` and an expiry date, because GitHub Packages accepts no other token type from outside GitHub Actions; this token can read all of the owner's private packages. The image never contains keys | ADR-007, Q1, Q3, issue #5, [GitHub docs](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) |
| Delivery | Every merge to `main` with green CI is deployed; no tagged releases. The deployed version is visible and revertable in Git. DogBot's CI gets no write access to the fruehlux repository; the mechanism is fruehlux's decision | ADR-007, Q2 |
| Network | One HTTP port; reachable from the internet over HTTPS for the chat frontend. *Open:* whether the frontend is served by the same container or separately (spike 4.1) | ADR-007, issues #22, #23 |
| Request duration | A chat answer waits for the model and can take tens of seconds; the ingress must not cut requests off before 60 seconds. Answers are not streamed; one answer took 1.7 s (p50) and 2.6 s (p95) in the evaluation | ADR-008, issue #17 |
| Client IP | The rate limit per IP (story 4.3) needs the real client address, passed by the ingress in `X-Forwarded-For` | issue #24 |
| State | None in the platform: no database, no volume, no vector database. Conversation state is only the message history; a restart may lose running conversations | ADR-002, ADR-003, issue #17 |
| Replicas | 0 or 1; start and stop by changing the replica count in Git. Never more than one, because sessions and the rate limit are kept in memory of the single instance | ADR-007, issues #17, #24 |
| Secrets | `OPENAI_API_KEY` as a Kubernetes secret, never in a repository, the image or the frontend | ADR-008, ADR-007, CLAUDE.md guardrail 6 |
| Outbound | HTTPS to the OpenAI API (`api.openai.com`) | ADR-008 |
| Resources | Small: 128 MiB requested, 256 MiB limit; 50m CPU requested, 500m limit. The idle server uses about 30 MiB; sessions are bounded (at most 500, idle ones expire after an hour). The application writes no files; it runs as a non-root user on a read-only root file system. The knowledge base (about 50,000–60,000 tokens) is sent to the API, not processed locally | ADR-003 |
| Health | `GET /healthz` on port 8000 answers 200 `ok` for liveness and readiness; it does not call the model | issue #17, Q4 |
| Logs | To standard output, without keys | CLAUDE.md guardrail 6 |
| Cost protection | Spending limit on the OpenAI account and a rate limit, because every public request costs money | issues #10, #24 |
