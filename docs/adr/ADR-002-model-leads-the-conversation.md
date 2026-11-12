# ADR-002: The model leads the conversation

- **Status:** Accepted
- **Date:** 2026-11-10
- **Decided by:** Philipp Kemper
- **Issue:** #7

## Context

In V2 every turn was bound to a state of a fixed state machine. Answers that did not fit the expected step led to repetitions and dead ends. The first V3 attempt replaced the state machine with a hand-built agent framework (beliefs, goals, a flow tuner); it kept asking for the same information because goals were not marked as done. In both cases fixed rules in code caused the failures.

## Decision

The language model leads the conversation. There is no state machine and no hand-built agent control. Code only enforces hard limits, such as input length, rate limits and the scope of the topic. Apart from the message history there is no conversation state in code.

## Consequences

- The behaviour of Balu is defined by the system prompt (story 2.2) and the knowledge base, not by code paths.
- Because the conversation is no longer predictable from code, quality must be measured (ADR-005).
- The agent core stays small: one model call per message with the history (story 2.3).
