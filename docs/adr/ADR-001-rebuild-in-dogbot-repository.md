# ADR-001: Rebuild in the existing dogbot repository instead of repairing V2

- **Status:** Accepted
- **Date:** 2026-11-10
- **Decided by:** Philipp Kemper
- **Issue:** #7

## Context

V2 has two parallel conversation logics, the state machine and the "enhanced FSM", in about 12,000 lines of Python in `dogbot-api` alone (`src/` at `v2-final`) (see the README, section "State and lessons learned"). The first V3 attempt added a third, agentic one on a branch.

## Decision

V3 is built from scratch in the existing `dogbot` repository. The V2 repositories stay as they are (ADR-000), so the development from V1 via V2 to V3 remains visible in one place.

## Consequences

- A lean new start is faster to build and easier to explain than untangling V2.
- V2 code is reference only and is not copied by default; the knowledge base is the exception (story 0.4).
- `dogbot` changes role from meta repository to the home of V3.
