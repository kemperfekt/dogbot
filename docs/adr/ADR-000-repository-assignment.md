# ADR-000: Repository assignment for closing V2 and building V3

- **Status:** Accepted
- **Date:** 2026-11-10
- **Decided by:** Philipp Kemper
- **Issue:** #1

## Context

DogBot was built from 2025 onwards across several repositories. Version 2 (V2) went live with a state machine (FSM). A first attempt at V3 in summer 2025 tried an agentic architecture and was abandoned; on 2025-08-22 the frontend was reset to the V2 API.

In August 2025, cleaned-up public snapshots (`wuff-*`) were created for external demos. They contain only `main`, without branches or tags.

V3 is now being built again. The development from V1 via V2 to V3 should be fully transparent, back to the beginning.

## Decision

| Repository | Role | Final state (set with V.5) |
| --- | --- | --- |
| dogbot | Meta repository of V2; home of V3 | public, active |
| dogbot-api | V2 backend incl. all branches and tags, first V3 attempt on `feature/agentic-v0.3` | public, active |
| dogbot-web | V2 frontend; first V3 attempt on `v3-attempt-1/frontend` | public, active |
| dogbot-data | V2 data pipeline and knowledge base | public, active |
| dogbot-www | Landing page wuffchat.de | public, active |
| wuffchat, wuff-api, wuff-web, wuff-data, wuff-www | Snapshots for external demos | public, README note pointing to the dogbot repositories, archived |
| nasenblick-ai, openai-vectorstore-assistant | Not part of DogBot | out of scope |

Further rules:

1. **Naming:** The new build is V3. The agentic approach of 2025 is documented as "first V3 attempt, abandoned". A version number stands for a release; V3 was never released.
2. **Full history:** All branches and tags remain, including dead ends. Branches without a ref are restored (done: `v3-attempt-1/frontend` in dogbot-web).
3. **Language:** Everything is in English except the content (prompts, knowledge base texts): code, file and folder names, branches, commits, issues, ADRs, documentation. German names in V2 (e.g. the data model in dogbot-data) are documented in V.2, not changed.
4. **Before going public:** The entire git history of every dogbot repository is checked for keys and sensitive files.

## Consequences

- V.3 grows: removing leftovers from the current state is not enough, the full history needs a secret scan; findings may require rewriting history.
- wuff-* stays reachable for old demo links but no longer competes with the originals.
- Visitors can follow the whole development, including the failed attempts. This is intended: the lessons from V2 and the first V3 attempt are the reason for the V3 approach (ADR-002).
