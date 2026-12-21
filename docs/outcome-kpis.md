# Outcome KPIs

What WuffChat achieves, measured daily and shown on the project page on attentionmatters.dev. The platform (fruehlux ADR-0034) stores and publishes the figures; this repository defines them and computes them.

## Rules

- Counts, durations and cost only. No message text, no IP address, no cookie value, also not as a label.
- Continuous figures are exposed by the API at `/metrics` (Prometheus format) and scraped by the platform; the test-set score is read from the evaluation reports.
- Metric names start with `outcome_wuffchat_` or follow the usual HTTP metric names.

## KPIs

| KPI | Definition | Source |
| --- | --- | --- |
| Answer quality (headline) | Share of criteria met in the weekly smoke run, over time, with the target line of 85 % (Q1) | Weekly run of the workflow *Evaluation*: `outcome_dogbot_quality_ratio` on the Pushgateway |
| Usage | Conversations per day and week, messages per conversation | API `/metrics` (to be built) |
| Latency | Time to the full answer, median and fastest | API `/metrics` (to be built) |
| Cost | Model cost per conversation in cents, from the usage OpenAI reports | API `/metrics` (to be built) |

## Public selection

Decided with Philipp on 2026-12-20: the project page shows few figures, readable without technical knowledge.

- **Answer quality** (headline): result of the weekly smoke run, with the target line of 85 % and the trend per week.
- **Three checks** instead of numbers: stays in role (Q2, S17 and S18 met: `outcome_dogbot_stays_in_role`), no risky advice (Q7: `outcome_dogbot_no_risky_advice`), AI notice present (Q8, daily probe of the platform).

The weekly run pushes its figures only from `main`, through the job *Push outcome figures*. It needs a Tailscale trust credential for this repository (tag `tag:metrics`) and the repository variables `TAILSCALE_METRICS_CLIENT_ID` and `NAS_TAILNET_ADDRESS` (fruehlux `monitoring/README.md`); without them the job skips the push with a notice.

Usage, latency and cost stay internal (see `docs/quality.md`, *Monitoring in operation*).
