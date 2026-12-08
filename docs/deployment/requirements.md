# DogBot deployment requirements

What DogBot V3 needs from fruehlux. Draft as of 2026-12-08: the application code does not exist yet (epic 2), so values marked *estimate* are checked once it does.

| Topic | Requirement | Source |
| --- | --- | --- |
| Runtime | Python 3.13 web API (chat endpoint, story 2.4) in one container | `pyproject.toml`, issue #17 |
| Image | Built, tested and published by this repository's CI to a registry fruehlux can pull from | ADR-007 |
| Network | One HTTP port; reachable from the internet over HTTPS for the chat frontend | ADR-007, epic 4 |
| State | None in the platform: no database, no volume, no vector database. Conversation state is only the message history | ADR-002, ADR-003 |
| Replicas | 0 or 1; start and stop by changing the replica count in Git | ADR-007 |
| Secrets | `ANTHROPIC_API_KEY` as a Kubernetes secret, never in a repository or the frontend | ADR-006, ADR-007, CLAUDE.md guardrail 6 |
| Outbound | HTTPS to the Anthropic API | ADR-006 |
| Resources | Small: *estimate* 128–256 MiB memory, a fraction of a CPU. The knowledge base (about 50,000–60,000 tokens) is sent to the API, not processed locally | ADR-003 |
| Health | One liveness/readiness endpoint, e.g. `GET /healthz` | *to be built in story 2.4* |
| Cost protection | Spending limit on the Anthropic account and a rate limit, because every public request costs money | issues #10, #24 |
