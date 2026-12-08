# ADR-004: Hosting on Scalingo instead of AWS

- **Status:** Superseded by ADR-007
- **Date:** 2026-11-10
- **Decided by:** Philipp Kemper
- **Issue:** #7

## Context

V2 ran on Scalingo from 2025-05-30 until it was shut down in late 2025 for cost reasons. The MVP needs deployment by push and a simple way to switch the application off when it is not in use.

## Decision

V3 is hosted on Scalingo. AWS is not used for DogBot; it remains the topic of another project (fruehlux).

## Consequences

- Deployment by push after green tests (story 5.2) and start and stop by command (stories 5.1 and 5.3).
- Keys live only in the Scalingo environment (story 5.4).
- Running costs stay low because the application can be switched off between demos.
