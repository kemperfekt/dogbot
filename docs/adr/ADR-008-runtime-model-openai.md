# ADR-008: Runtime model from OpenAI

- **Status:** Accepted
- **Date:** 2026-12-08
- **Decided by:** Philipp Kemper
- **Supersedes:** ADR-006

## Context

ADR-006 chose a Claude model from Anthropic for V3, with Haiku and Sonnet to be compared on the test set (story 3.2). No application code, API account or key exists yet (stories 0.5 and 2.3 are open), so the provider can still change without rework. Philipp decided on 2026-12-08 that DogBot uses the OpenAI API instead.

ADR-007 mentions the Anthropic API in its context; with this ADR, that sentence reads as "the OpenAI API".

## Decision

V3 calls a model through the OpenAI API at runtime. Which models are compared is open; story 3.2 compares two to three OpenAI models on the test set and chooses by measurement (ADR-005).

The LLM that grades the evaluation (story 1.2) also runs on the OpenAI API, so one account, one key and one spending limit cover runtime and evaluation.

## Consequences

- Story 0.5 (#10) sets up an OpenAI API account with a spending limit; the key is `OPENAI_API_KEY`, locally in `.env`, as a GitHub secret and as a Kubernetes secret on fruehlux.
- The import rule of story 2.3 (#16) allows the OpenAI Python SDK instead of the Anthropic SDK; ADR-002 is unchanged (no agent or state-machine libraries).
- fruehlux needs outbound HTTPS to `api.openai.com` instead of `api.anthropic.com` (`docs/deployment/requirements.md`).
- Development (Claude Code) and runtime now use two providers with separate accounts and bills.
- Open choices, decided when the code exists: the models for story 3.2, the grading model for story 1.2, and which OpenAI interface the agent core uses (Responses or Chat Completions API, story 2.3).
