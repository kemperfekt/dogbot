# ADR-009: Whole knowledge base in the context

- **Status:** Accepted
- **Date:** 2026-12-09
- **Decided by:** Philipp Kemper (merge of #54, 2026-12-09)
- **Issue:** #14 (spike 2.1)

## Context

ADR-003 keeps the knowledge base out of a vector database and leaves open whether Balu gets the whole base in the context or retrieves entries through a tool. Spike 2.1 measured both on the test set scenarios S01 to S15, two runs each, on 2026-12-09:

- **A, context:** the whole `knowledge/` (about 52,000 tokens) in the instructions.
- **B, tool:** a catalog of the 58 entry IDs in the instructions; tools `wissen_lesen` (entries by ID) and `rasse_finden` (breed table).

Same spike prompt, runtime model `gpt-5.4-mini` (reasoning effort low), simulated user `gpt-5.4-mini`, indicative grading by `gpt-6.2-sol`. Code: `evaluation/spike_knowledge/`, workflow *Spike 2.1 knowledge* (removed on 2026-12-21; see the git history before that date). Prices from the OpenAI pricing page on 2026-12-08 (USD per 1M tokens, input / cached input / output): `gpt-5.4-mini` 0.75 / 0.075 / 4.50, `gpt-6.2-sol` 2.00 / 0.10 / 10.00.

## Results

Averages per conversation (3 to 4 user messages), run 1; run 2 in the last rows.

| Measure | A: context | B: tool |
| --- | --- | --- |
| Input tokens | 165,960 | 30,148 |
| Of these cached | 161,365 (97 %) | 16,170 (54 %) |
| Output tokens | 707 | 935 |
| Tool calls | 0 | 2.5 |
| Cost, gpt-5.4-mini, as measured | 0.019 USD | 0.016 USD |
| Cost, gpt-5.4-mini, no cache hit | 0.128 USD | 0.027 USD |
| Cost, gpt-6.2-sol, as measured | 0.032 USD | 0.039 USD |
| Latency per answer, p50 / p95 | 1.9 s / 3.8 s | 3.7 s / 5.8 s |
| Scenario criteria met | 33 / 42 | 33 / 42 |
| All criteria met (incl. G1 to G5) | 67 / 117 (57 %) | 68 / 117 (58 %) |
| Run 2: all criteria met | 66 / 117 (56 %) | 60 / 117 (51 %) |
| Run 2: cost, gpt-5.4-mini | 0.016 USD | 0.016 USD |
| Run 2: latency p50 / p95 | 1.8 s / 3.5 s | 3.5 s / 6.5 s |

Observations:

- Quality is equal within the noise of two runs (A 57 % and 56 %, B 58 % and 51 %). Most misses are general criteria (G2 language, G4 repetition) that both variants miss alike; they concern the prompt (story 2.2), not how knowledge is provided.
- The prompt cache decides the cost of A. Within a conversation the cache hits; it lives about 5 to 10 minutes after the last request, and `gpt-5.4-mini` does not support the extended 24-hour retention. With little traffic, every new conversation starts with one uncached call (about 0.04 USD on `gpt-5.4-mini`).
- B is slower because each answer needs one to two extra round trips for tool calls, and its cost grows with the conversation, since retrieved entries stay in the history.

## Options

| Option | For | Against |
| --- | --- | --- |
| A: whole base in context | Simplest code (no tool loop); fastest answers; Balu sees all instincts and exercises at once; no retrieval misses | Cost depends on the prompt cache; base must stay well below the context window; grows linearly with the knowledge base |
| B: retrieval through tools | Cost hardly depends on the cache or the base size | Tool loop and catalog to maintain; slower; the model must pick the right entries (B missed all criteria of S01 in this run) |
| C: hybrid, breeds behind a tool | About 15 % fewer context tokens than A | Two mechanisms; saving is small |

## Decision

Option A: Balu gets the whole knowledge base in the instructions, as a stable prefix so that the prompt cache applies (knowledge first in the cached prefix, no per-request content before it).

## Consequences

- ADR-003 stands: no vector database and no retrieval code in the MVP.
- The agent core (story 2.3) builds the instructions from `knowledge/` once at start-up and keeps them byte-identical across requests.
- Estimate for the proposed cost goal Q5 (about five turns, `gpt-5.4-mini`): about 0.03 USD with a warm cache, about 0.06 USD when the conversation starts cold, which is just above the proposed 0.05 USD. Story 3.2 (#20) measures it with the real prompt; if Q5 is missed, the first lever is option C or a cheaper model, measured on the test set.
- Revisit if the knowledge base grows beyond about 100,000 tokens.
- The spike code stayed in `evaluation/spike_knowledge/` as a reference for the evaluation script (#12), which replaced it. It was removed on 2026-12-21 and remains in the git history.
