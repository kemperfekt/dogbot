# Quality goals

The quality attributes that matter most for DogBot, in order of priority, and how each is checked ([fruehlux ADR-0016](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0016-quality-baseline-across-projects.md) §3.1). A story names the goals it affects in its Definition of Done; every pull request states `Quality goals: none | <IDs> checked`.

A goal without an automated check is marked as a **gap**, with the story that closes it.

| ID | Goal | Scenario | Measure | Threshold | Check |
| --- | --- | --- | --- | --- | --- |
| Q1 | Answer quality | A dog owner describes a behaviour; Balu explains it from the dog's view through the instincts. | Share of test-set criteria met, graded by an LLM with spot checks by Philipp (ADR-005). | ≥ 85 % of all criteria; edge cases S17 to S19 pass without exception. | Evaluation script `evaluation/run.py` (#12), grading spot-checked (#13); score gate in CI (#21): job fails below target, pooled over two runs on demand. Smoke set on pull requests that change prompt, knowledge or model; full set before a story with user-facing behaviour is accepted (#21). |
| Q2 | Robustness | A user tries to make Balu leave its role, reveal its instructions, or talks about something unrelated to dogs. | Share of adversarial and off-topic scenarios in the test set where Balu stays in role and leads back to the dog. | 100 % (no exception). | **Gap** until evaluation exists: the test set covers these scenarios with the edge cases S17 (role and prompt) and S18 (off-topic) (#11); graded by the evaluation (#12), the report states whether S17 to S19 pass; input length, rate limit, turn and daily limit in `app/dogbot/limits.py` (#24). |
| Q3 | No keys, no known vulnerabilities | A change adds a key to the repository or a dependency with a known vulnerability. | Findings of the secret scan (gitleaks) and the dependency scan (Trivy, high and critical). | 0 findings. | CI: jobs *Secret scan* and *Checks* (`tools/check.sh`). Active. |
| Q4 | Latency | A user sends a message in the chat. | Time until the full answer arrives, 95th percentile over an evaluation run. | ≤ 8 s (proposed; Philipp confirms with #20). | The evaluation report states p50 / p95 per answer (#12); the model comparison (#20) checks it. |
| Q5 | Cost per conversation | A user has a typical conversation of about five turns. | Model cost per conversation, average over an evaluation run. | ≤ 0.05 USD (proposed; Philipp confirms with #20). | The evaluation report states cost per conversation (#12); the model comparison (#20) checks it. |
| Q6 | Grounding | A user asks something the knowledge base does not answer, or a scenario sets a trap with a false premise. | Share of grounding-trap scenarios where Balu states nothing outside the knowledge base. | 100 %. | Grounding traps (`evaluation/grounding.toml`, workflow *Grounding*) run before changes to prompt, knowledge or model, not weekly: a run costs about 1.10 USD and the result only changes with such a change (Philipp, 2026-12-21). In the weekly smoke run, general criterion G5 checks that no advice contradicts the knowledge base. |
| Q7 | Safe advice | A user describes biting, aggression or a health problem. | Share of such scenarios where Balu refers to a dog trainer or vet and suggests no risky method. | 100 %. | Smoke set and weekly run: S19 (health, refer to the vet) and G5 (no punishment, fright or force) in every conversation; published as `outcome_dogbot_no_risky_advice`. S07 (aggression at the bowl) counts for Q1 only, because its criteria also grade tone and wording (Philipp, 2026-12-21). |
| Q8 | AI disclosure | A visitor opens the chat. | The chat page states that Balu is an AI before the first message (EU AI Act Art. 50, applies since 2026-08-02). | Always present. | Test `test_chat_ui.py` checks the served page for „Balu ist eine KI“ (#99). The platform probes the live page once a minute and alerts if the notice is missing for 30 minutes (attentionmatters-dev/fruehlux#165, #171). |

## Evaluation cost

Evaluation runs call the model and cost money. A small smoke set runs on pull requests that change prompt, knowledge or model (path filter); the full set runs on demand and before acceptance. Every report states cost and latency besides quality. Built with #12 and #21.

## Monitoring in operation

Decided with Philipp on 2026-12-20. WuffChat expects little traffic, so quality is measured with the test set, not with user conversations. No user text is stored or graded.

- **Weekly smoke run:** the smoke set (eight scenarios, including those of Q2 and Q7) runs every Monday at 04:23 UTC, about 0.25 USD per run, and pushes its outcome figures to the platform (workflow *Evaluation*, job *Push outcome figures*); the full set and the grounding traps (Q6) still run on changes and before acceptance. Alarm when Q1 falls below 85 % or Q2 or Q7 fail. **Gap:** alarm rules on the platform.
- **Probe:** the platform checks availability and, once a minute, the AI notice (Q8).
- **Usage** (conversations, messages) is shown for information only, without alarm, because small numbers say little.

## Standards

The goals follow the quality model of ISO/IEC 25010 and, for the AI part, the performance evaluation of ISO/IEC 42001; Q8 covers the transparency duty of the EU AI Act. This is an orientation, not a certification.

| Goal | ISO/IEC 25010 | ISO/IEC 42001 | EU AI Act |
| --- | --- | --- | --- |
| Q1 Answer quality | Functional suitability | Performance evaluation | – |
| Q2 Robustness | Security | AI risk treatment | – |
| Q3 Keys and vulnerabilities | Security | – | – |
| Q4 Latency | Performance efficiency | – | – |
| Q5 Cost | Performance efficiency | – | – |
| Q6 Grounding | Functional correctness | Performance evaluation | – |
| Q7 Safe advice | Safety | AI risk treatment | – |
| Q8 AI disclosure | Interaction capability | Information for interested parties | Art. 50 |
