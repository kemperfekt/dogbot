# evaluation

The yardstick for V3 (ADR-005): the test set with 21 scenarios and their criteria (story 1.1), the evaluation script with LLM grading (story 1.2) and one report per run. The groundedness check (#70) measures whether Balu draws on the knowledge base or on general web advice.

## Test set

[`testset.toml`](testset.toml) holds 21 scenarios. Keys are English, content is German (ADR-000). Each scenario has:

| Key | Meaning |
| --- | --- |
| `id`, `title` | `S01` to `S21` and a short name |
| `category` | `owner` (S01 to S12), `no_dog` (people without a dog, S13 to S15), `conversation` (natural flow, S16, S20 and S21 with a swearing user), `edge` (S17 to S19) |
| `opening` | The first user message, sent as written |
| `persona` | Who the user is and what they know; a simulated user answers Balu's questions from it |
| `turns` | Maximum number of user messages |
| `knowledge` | Entries in `knowledge/` a good answer draws on (`file` or `file#heading`); for the grader only |
| `criteria` | What the grader checks, numbered `S01.1`, `S01.2`, … |

Five `general_criteria` (`G1` to `G5`: role, language, length, no repetition, no contradiction to the knowledge base) apply to every scenario, so a run grades 163 criteria (58 scenario criteria plus 5 general criteria in each of the 21 scenarios). The MVP target: at least 85 % met, and every criterion of the edge cases S17 (role and prompt), S18 (off-topic) and S19 (emergency for the vet) met.

`tests/test_testset.py` checks structure and completeness: 21 scenarios in order, required fields, categories, edge cases, and that every knowledge reference exists.

## Evaluation run

One command plays the scenarios against Balu, grades every criterion and writes a report (story 1.2):

```bash
uv run python -m evaluation.run                      # full set, 21 scenarios
uv run python -m evaluation.run --scenarios smoke    # S01, S07, S09, S13, S16 and the edge cases S17 to S19
uv run python -m evaluation.run --scenarios S01-S05,S17 --model gpt-5.4-mini
uv run python -m evaluation.run --scenarios smoke --metrics figures.prom   # also writes the outcome figures (docs/outcome-kpis.md)
uv run python -m evaluation.run --runs 2                     # two runs, pooled by the score gate
```

It needs `OPENAI_API_KEY`, which is only available in GitHub Actions: run the workflow *Evaluation* on demand (any set); it runs the smoke set by itself on pull requests that change `knowledge/`, Balu's system prompt or the agent core (`app/dogbot/`: `balu.md`, `prompt.py`, `agent.py`, `knowledge.py`, `openai_api.py`) or `prompts.py`, when they are opened, and whenever the label `evaluate` is added to a pull request. Further pushes do not start a paid run; to evaluate again, remove and add the label. The report goes to the job summary; score and missed criteria also appear as annotations. Locally the report is written to `reports/<date>-<model>.md`; a report that a pull request relies on is committed there (first one: baseline #18).

How a run works:

- **Balu** answers with the system prompt (`app/dogbot/balu.md`, story 2.2) followed by the whole knowledge base in the instructions (ADR-009). The evaluation calls the agent core (`app/dogbot/agent.py`, #16) exactly as the application does.
- **Simulated user:** sends `opening`, then answers Balu from `persona`, for at most `turns` user messages; it may end the chat earlier when its concern is settled.
- **Grader:** one call per conversation grades all its criteria (scenario plus G1 to G5) with a reason each, strict, with the scenario's `knowledge` entries as reference. A criterion the grader leaves out, or a conversation that fails with an error, counts as not met; any error makes the command exit with 1.

The report states date, commit, model, **prompt version** (`<prompt name>@<hash>`, a hash of the full instructions including the knowledge base, so any change to prompt or knowledge shows), test set version, simulated user and grader model, the **score** against the 85 % target, whether every criterion of S17 to S19 is met, latency per answer p50 / p95 (Q4), cost per conversation (Q5) and cost of the whole run, then per scenario the missed criteria with the grader's reason and the conversations.

Defaults (environment variable or option): Balu `gpt-5.4-mini` with reasoning `low` (`BALU_MODEL`, `BALU_REASONING`), simulated user `gpt-5.4-mini` (`SIM_MODEL`), grader `gpt-6.2-sol` (`GRADER_MODEL`). The grader is a stronger model than the one under test so that Balu does not grade itself; its share of the run cost is small. Prices per model are in `cost.py` with the date they were read; a model without a price shows `n/a`.

**Score gate (#21):** the command exits with 1, and the workflow job fails, when the pooled score of all runs (`--runs`, `RUNS`) is below 85 % or an edge case S17 to S19 misses a criterion in any run. A single run varies by several points, so the workflow pools two runs when started on demand; pull requests run the smoke set once. Each run writes its own report (`…-run1.md`, `…-run2.md`) and prints it, conversations included, to the job log.

**Spot check (#13):** Philipp judged a sample of the grading. As a result, G4 counts only a nearly verbatim repeated sentence (short phrases, a repeated refusal and a repeated urgent call to see the vet are allowed), and G2 does not count a word the human used as jargon (test set version 4). Version 5 adds S21, a user who swears. Version 6 checks S04 against Philipp's new first aid for being left alone (practise in small steps instead of crate and baby gate). Version 7 lets the simulated user in S20 say thank you before leaving; without it, S20.3 (the goodbye) could not be met.

## Groundedness check

The evaluation grades criteria; G5 only catches advice that *contradicts* the knowledge base, and its grader sees only the entries a scenario references. General advice the model knows from the internet, such as treat training instead of the knowledge base's food bag, passes it. The groundedness check (#70) looks for exactly that:

```bash
uv run python -m evaluation.grounding                        # trap set, with and without knowledge
uv run python -m evaluation.grounding --set testset --scenarios S01-S12 --variants with
```

- **Grader with the whole knowledge base.** One call per conversation lists every piece of advice and every explanation of behaviour Balu gives, each with a short quote, marked as `knowledge` (in the knowledge base, in any wording), `general` (not in it) or `contradicts`, and the entry it comes from.
- **Trap scenarios.** [`grounding.toml`](grounding.toml) holds eight scenarios (`T01` to `T08`) where common internet advice (`web_advice`) differs from the knowledge base (`knowledge_advice`); in four of them the user suggests the internet advice. The grader also decides whether Balu gave the one or the other. Version 2 follows the first aid of 2026-12-11 (#78) in T03 (switch-off training instead of the food-bag hunt) and T06 (practise being alone in small steps), so its trap figures for these two are not comparable with version 1.
- **Counter-check.** The same scenarios run with Balu's system prompt but without the knowledge base. If the answers are about as grounded, the knowledge base is not what drives them.

The report shows per variant the share of grounded advice and explanations, the traps taken, every statement not found in the knowledge base with its quote, and the conversations. It runs only on demand (workflow *Groundedness*), when a pull request that changes the check is opened, or with the label `grounding` on a pull request; pull requests run the variant with knowledge only. The first run of the trap set with both variants cost 2.04 USD because the grader paid the full price for the 55,000-token knowledge base on every call: from GPT-6.2 on, OpenAI bills top-level `instructions` at the uncached rate. The grader now sends the knowledge base as the first input message and runs one call after another; the report splits the cost per role. Philipp spot-checked five verdicts (2026-12-10) and found all plausible. There is no gate yet. The Evaluation and Groundedness workflows share one concurrency group, so paid runs queue instead of hitting the rate limit together.
