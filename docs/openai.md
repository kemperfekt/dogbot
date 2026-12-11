# OpenAI account setup

How DogBot uses the OpenAI API (ADR-008) and how the account is set up so that cost stays predictable. Proposal for Philipp to approve; the merge of this document is the approval.

## Structure

| Item | Setting | Why |
| --- | --- | --- |
| Project | One project `dogbot` for everything DogBot | Usage, limits and keys in one place |
| Key `dogbot` | One key for CI and runtime (Philipp, 2026-12-09): GitHub secret `OPENAI_API_KEY` for the workflows *Evaluation*, *OpenAI smoke test* and *Spike knowledge*, and the Kubernetes secret on fruehlux (fruehlux: secret `OPENAI_API_KEY` of the environment `production` in kemperfekt/fruehlux, encrypted into the cluster by its workflow *Encrypt secrets*) | One key is simpler to rotate and hand over; the project limit caps both uses together |
| Key lifetime | 90 days (created 2026-12-09); renew before 2027-03-09 in both places | Expiring keys limit the damage of a leak |
| Key permissions | Restricted: model requests (Responses) and model list only | Smallest rights a key needs |
| Monthly budget | 20 USD in total | Philipp's frame (2026-12-09) |
| Limit per key | none; the project limit applies | A key limit below the month's usage blocks at once (happened on 2026-12-09) |
| Project limit | 20 USD per month, enforced | Hard stop for the whole project |
| Budget alert | E-mail at 50 % and 80 % of the project limit | Philipp sees the spend before it stops the work |
| Credits | Prepaid balance of at least the monthly budget; auto-recharge off | No surprise charges |

All limits count the spend of the whole calendar month. A limit set below what was already spent this month blocks at once, so a new limit is set relative to the current usage ([Usage](https://platform.openai.com/usage)).

## What costs what

Prices are in `evaluation/cost.py`. Measured on 2026-12-09 with Balu `gpt-5.4-mini`, simulated user `gpt-5.4-mini`, grader `gpt-6.2-sol`:

| Run | Cost |
| --- | --- |
| Smoke set (7 to 8 scenarios), 1 run | about 0.16 to 0.18 USD |
| Full set (20 to 21 scenarios), 1 run | about 0.60 to 0.63 USD |
| Score gate on demand (full set, 2 runs) | about 1.25 USD |
| OpenAI smoke test | well below 0.01 USD |
| Chat at runtime, one message (estimate: about 60,000 input and 500 output tokens) | about 0.045 USD with a cold prompt cache, about 0.007 USD with a warm one |
| Chat at runtime, a trial conversation of 5 messages | about 0.07 USD |
| Chat at runtime, daily budget of the app (`dogbot/limits.py`) | at most 0.50 USD a day, about 15 USD a month |

About two thirds of a run is Balu's answers: every answer sends the system prompt and the whole knowledge base (about 60,000 tokens, ADR-009); the prompt cache makes repeated input about ten times cheaper. Within the 20 USD project limit, that is about ten score gates a month plus smoke runs, minus what the app uses at runtime.

## Trade-off of one key

CI and runtime share one key and one budget: a runaway runtime can use up the budget for evaluations, and a leaked key from the cluster also works for CI. The project limit caps the damage at 20 USD a month; rotating the key means updating both the GitHub secret and the Kubernetes secret.

## Rules for spending

- Iterate with smoke runs; run the full score gate once before a pull request is ready.
- Do not start two evaluation runs at the same time (rate limit).
- Every pull request that runs an evaluation states its cost.

## When a run stops with HTTP 429

| Message | Cause | Fix |
| --- | --- | --- |
| "You have no credits remaining" | Prepaid balance is empty | Add credits (Billing) |
| "Your project has reached its configured enforced spend limit" | Project limit reached | Raise the project limit above this month's usage |
| "Your API key has reached its configured spend limit" | Key limit reached | Raise the key limit above this month's usage of that key |
| "Rate limit reached" | Too many requests at once | Wait; do not run two evaluations in parallel |

For the budget codes (`credit_balance_exhausted`, `project_spend_limit_exceeded`, `api_key_spend_limit_exceeded`, `insufficient_quota`, see [spend limits](https://developers.openai.com/api/docs/guides/spend-limits)) the client stops at once instead of retrying, names the code, and the evaluation adds an error annotation "OpenAI budget exhausted"; such a run costs nothing. Rate limits are still retried.
