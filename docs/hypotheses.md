# Hypotheses

- **Purpose:** The bets behind WuffChat: the effect we expect and the simplest way to check it.
- **Status:** Current
- **Date:** 2026-12-22 (last change)

Hypotheses steer the work; measured figures ([`outcome-kpis.md`](outcome-kpis.md), [`quality.md`](quality.md), the test set) provide the evidence. Each hypothesis describes an effect of the software, not whether it can be built. At its review point, the result is recorded with the date and source of the evidence.

Status: **open** (being tested), **confirmed**, **refuted**, **withdrawn** (could not be tested, or no longer relevant). The same four statuses are used in every project.

## Register

### W1 — Balu explains the problem from the dog's point of view, based on Philipp's knowledge

| | |
| --- | --- |
| **Statement** | Balu explains the behaviour a dog owner describes from the dog's point of view and on the basis of Philipp's knowledge, without a human stepping in. |
| **Evidence and review point** | Test set: at least 85 % of the criteria met and the edge cases S17 to S19 passed ([ADR-005](adr/ADR-005-test-set-as-quality-yardstick.md)); checked with every change to prompt, knowledge or model, and weekly. |
| **Status** | Confirmed |
| **Result** | Confirmed with evidence from 2026-12-10: 88.0 % of the criteria (two runs pooled, prompt `balu-v7`, `gpt-5.4-mini`), edge cases passed in both runs ([reports](../evaluation/reports/)). The hypothesis was held from the start in 2025 and written down on 2026-12-22. |

### W2 — Balu keeps to the knowledge base

| | |
| --- | --- |
| **Statement** | Balu keeps to the knowledge base instead of giving general advice from the web that the knowledge base does not support. |
| **Evidence and review point** | Share of advice taken from the knowledge base, and web advice in the trap scenarios of the groundedness check; reviewed with every evaluation report. A threshold for the share is still to be set. |
| **Status** | Open |
| **Result** | — |
| **Note** | Evidence from 2026-12-10: 76 % of the advice from the knowledge base; web advice in 0 of 8 trap scenarios. |

### W3 — Dog owners gain a new understanding of their dog's behaviour

| | |
| --- | --- |
| **Statement** | Through Balu, dog owners change perspective: they understand their dog's behaviour differently afterwards. This is the effect WuffChat exists for. |
| **Evidence and review point** | One voluntary question at the end of a conversation ("Do you understand your dog better now?", yes, partly or no); only the answer is stored, no text. Review after 30 answers; supported at 60 % yes or more. |
| **Status** | Open |
| **Result** | — |
| **Note** | Not measured yet. The question changes the chat page and possibly the privacy notice; both need Philipp's approval before it is built. |
