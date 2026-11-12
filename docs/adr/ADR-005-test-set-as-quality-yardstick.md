# ADR-005: The test set is the quality yardstick

- **Status:** Accepted
- **Date:** 2026-11-10
- **Decided by:** Philipp Kemper
- **Issue:** #7

## Context

V2 had no test set; improvements were judged case by case. Unit tests covered the code, not the quality of the answers. With the model leading the conversation (ADR-002), quality cannot be read from the code.

## Decision

A test set with 20 scenarios and their criteria is the yardstick for V3 (story 1.1). An evaluation script plays each scenario including follow-up answers, and an LLM grades every criterion (story 1.2). Philipp grades a sample of five conversations himself to check the LLM grading (story 1.3).

The target for the MVP: at least 85 % of the criteria are met, and the edge cases S17 to S19 pass without exception.

## Consequences

- Every change to prompt, knowledge or model is measured on the same yardstick; each run produces a report with date, model, prompt version and score.
- A quality claim without a report does not count.
- The evaluation run becomes a manually triggered CI job that fails below the target (story 3.3).
