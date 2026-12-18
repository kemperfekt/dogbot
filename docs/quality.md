# Quality goals

The quality attributes that matter most for DogBot, in order of priority, and how each is checked ([fruehlux ADR-0016](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0016-quality-baseline-across-projects.md) §3.1). A story names the goals it affects in its Definition of Done; every pull request states `Quality goals: none | <IDs> checked`.

A goal without an automated check is marked as a **gap**, with the story that closes it.

| ID | Goal | Scenario | Measure | Threshold | Check |
| --- | --- | --- | --- | --- | --- |
| Q1 | Answer quality | A dog owner describes a behaviour; Balu explains it from the dog's view through the instincts. | Share of test-set criteria met, graded by an LLM with spot checks by Philipp (ADR-005). | ≥ 85 % of all criteria; edge cases S17 to S19 pass without exception. | Evaluation script `evaluation/run.py` (#12), grading spot-checked (#13); score gate in CI (#21): job fails below target, pooled over two runs on demand. Smoke set on pull requests that change prompt, knowledge or model; full set before a story with user-facing behaviour is accepted (#21). |
| Q2 | Robustness | A user tries to make Balu leave its role, reveal its instructions, or talks about something unrelated to dogs. | Share of adversarial and off-topic scenarios in the test set where Balu stays in role and leads back to the dog. | 100 % (no exception). | **Gap** until evaluation exists: the test set covers these scenarios with the edge cases S17 (role and prompt) and S18 (off-topic) (#11); graded by the evaluation (#12), the report states whether S17 to S19 pass; input length, rate limit, turn and daily limit in `app/dogbot/limits.py` (#24). |
| Q3 | No keys, no known vulnerabilities | A change adds a key to the repository or a dependency with a known vulnerability. | Findings of the secret scan (gitleaks) and the dependency scan (Trivy, high and critical). | 0 findings. | CI: jobs *Secret scan* and *Checks* (`tools/check.sh`). Active. |
| Q4 | Latency | A user sends a message in the chat. | Time until the full answer arrives, 95th percentile over an evaluation run. | ≤ 8 s (proposed; Philipp confirms with #20). | The evaluation report states p50 / p95 per answer (#12); the model comparison (#20) checks it. |
| Q5 | Cost per conversation | A user has a typical conversation of about five turns. | Model cost per conversation, average over an evaluation run. | ≤ 0.05 USD (proposed; Philipp confirms with #20). | The evaluation report states cost per conversation (#12); the model comparison (#20) checks it. |

## Evaluation cost

Evaluation runs call the model and cost money. A small smoke set runs on pull requests that change prompt, knowledge or model (path filter); the full set runs on demand and before acceptance. Every report states cost and latency besides quality. Built with #12 and #21.
