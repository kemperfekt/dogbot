# ADR-003: No external vector database in the MVP

- **Status:** Accepted
- **Date:** 2026-11-10
- **Decided by:** Philipp Kemper
- **Issue:** #7

## Context

V2 stored the knowledge base in Weaviate and retrieved matching symptom and instinct texts per turn. The whole knowledge base (20 symptoms, 11 exercises, 17 breed groups) amounts to about 50,000 to 60,000 tokens.

## Decision

The MVP uses no external vector database. The knowledge base fits into the model's context. Spike 2.1 checks this against a solution where the model retrieves knowledge through a tool, and records token count and cost per conversation in its own ADR.

## Consequences

- One service less to run, pay for and keep in sync.
- The knowledge base becomes a versioned text file in the repository (story 0.4) instead of a database load.
- If spike 2.1 shows the context approach is too expensive, a tool-based retrieval replaces it; a vector database is only reconsidered beyond the MVP.
