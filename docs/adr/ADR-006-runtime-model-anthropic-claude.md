# ADR-006: Runtime model from Anthropic (Claude)

- **Status:** Superseded by ADR-008
- **Date:** 2026-11-10
- **Decided by:** Philipp Kemper
- **Issue:** #7

## Context

V2 used OpenAI GPT-4. For V3 the model provider was open between staying with OpenAI and switching to Anthropic.

## Decision

V3 uses a Claude model from Anthropic at runtime. Haiku and Sonnet are compared on the test set (story 3.2); the model is chosen by measurement.

## Consequences

- Prices are on par with OpenAI, and development and runtime use one toolchain with Claude Code.
- An Anthropic API account with a spending limit and a key is needed (story 0.5).
- A second provider remains optional in the comparison of story 3.2.
