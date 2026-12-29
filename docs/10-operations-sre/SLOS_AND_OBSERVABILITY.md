# SLOs, Error Budgets & Observability

## Service Level Indicators & Objectives (Define Final Targets in `G3`)
| SLI | Measurement | Target SLO (Placeholder) | Window | Alert Burn Trigger |
| :--- | :--- | :--- | :--- | :--- |
| Availability | Successful requests / total valid requests | `99.9%` (TBD) | 30 days | Fast burn (14.4x / 1h) pages on-call |
| Latency | p95 / p99 request duration | TBD ms | 30 days | Sustained breach >15 min |
| Error Rate | 5xx / unexpected failure ratio | `<0.1%` (TBD) | 30 days | Fast burn alert |
| Freshness / Backlog | Async job age / queue lag | TBD s | 24 hours | Lag exceeds threshold >10 min |

## Error Budget Policy
- Healthy budget (>50%): normal feature velocity.
- Low budget (<25%): prioritize reliability/debt tasks before risky launches.
- Exhausted (0%): freeze non-critical feature releases until root causes are fixed.

## Three Pillars (OpenTelemetry Standard)
- **Logs:** Structured JSON, correlated with `trace_id` / `span_id`, zero PII/secrets.
- **Metrics:** RED (Rate, Errors, Duration) per endpoint/handler; USE (Utilization, Saturation, Errors) per resource; domain/business KPIs.
- **Traces:** Propagate W3C trace context across HTTP, gRPC, queues, workers, and DB calls; configure tail/ratio sampling for cost control.

## Alerting Rules
- Every paging alert **must** be actionable, symptom-based (user impact), and link directly to an `RB-*` runbook.
- Route non-urgent warnings to ticket/Slack — never wake engineers for informational noise.
