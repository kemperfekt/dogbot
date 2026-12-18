# Outcome KPIs

What WuffChat achieves, measured daily and shown on the project page on attentionmatters.dev. The platform (fruehlux ADR-0034) stores and publishes the figures; this repository defines them and computes them.

## Rules

- Counts, durations and cost only. No message text, no IP address, no cookie value, also not as a label.
- Continuous figures are exposed by the API at `/metrics` (Prometheus format) and scraped by the platform; the test-set score is read from the evaluation reports.
- Metric names start with `outcome_wuffchat_` or follow the usual HTTP metric names.

## KPIs

| KPI | Definition | Source |
| --- | --- | --- |
| Answer quality (headline) | Share of test-set criteria met per version, over time, with the target line of 85 % (Q1) | `evaluation/reports/` |
| Usage | Conversations per day and week, messages per conversation | API `/metrics` (to be built) |
| Latency | Time to the full answer, median and fastest | API `/metrics` (to be built) |
| Cost | Model cost per conversation in cents, from the usage OpenAI reports | API `/metrics` (to be built) |

Each page shows tiles (since start, current average, best value) and the quality trend.
