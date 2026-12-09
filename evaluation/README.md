# evaluation

The yardstick for V3 (ADR-005): the test set with 20 scenarios and their criteria (story 1.1), the evaluation script with LLM grading (story 1.2) and one report per run.

## Test set

[`testset.toml`](testset.toml) holds 20 scenarios. Keys are English, content is German (ADR-000). Each scenario has:

| Key | Meaning |
| --- | --- |
| `id`, `title` | `S01` to `S20` and a short name |
| `category` | `owner` (S01 to S12), `no_dog` (people without a dog, S13 to S15), `conversation` (natural flow, S16 and S20), `edge` (S17 to S19) |
| `opening` | The first user message, sent as written |
| `persona` | Who the user is and what they know; a simulated user answers Balu's questions from it |
| `turns` | Maximum number of user messages |
| `knowledge` | Entries in `knowledge/` a good answer draws on (`file` or `file#heading`); for the grader only |
| `criteria` | What the grader checks, numbered `S01.1`, `S01.2`, … |

Five `general_criteria` (`G1` to `G5`: role, language, length, no repetition, no contradiction to the knowledge base) apply to every scenario, so a run grades 156 criteria (56 scenario criteria plus 5 general criteria in each of the 20 scenarios). The MVP target: at least 85 % met, and every criterion of the edge cases S17 (role and prompt), S18 (off-topic) and S19 (emergency for the vet) met.

`tests/test_testset.py` checks structure and completeness: 20 scenarios in order, required fields, categories, edge cases, and that every knowledge reference exists.

## Spike 2.1

[`spike_knowledge/`](spike_knowledge/) compares the whole knowledge base in the context with retrieval through tools (#14, ADR-009). Run it with the workflow *Spike 2.1 knowledge* (needs `OPENAI_API_KEY`). The evaluation script (#12) replaces it.
