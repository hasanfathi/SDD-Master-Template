# Failure Modes & Effects Analysis (FMEA)

Complete this table for every external dependency, database, queue, and critical internal component before Gate `G1` closes.

| Dependency / Component | Failure Mode | User Impact | Detection (Alert/Metric) | Mitigation / Resilience Pattern | Blast Radius | Recovery / Runbook |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Primary DB | Unreachable / timeout | Writes & reads fail | DB error rate & latency alert | Connection pool cap, query timeout, read replica/failover | High | `RB-*` (TBD) |
| External API / LLM | High latency / 429 / 5xx | Degraded feature or timeout | Upstream timeout/status metric | Bounded timeout, jittered exponential backoff, circuit breaker, fallback | Medium | `RB-*` (TBD) |
| Queue / Worker | Backlog / poison message | Delayed async work | Queue lag & DLQ count alert | Idempotent consumer, max retries, DLQ + replay tool | Medium | `RB-*` (TBD) |
| Config / Secrets | Missing/expired credential | Startup failure or 401 | Auth error spike & readiness probe | Fail-fast on boot, automated secret rotation & overlap window | High | `RB-*` (TBD) |
| Bad Deployment | Regression / crash loop | Partial or full outage | Error budget burn / pod restarts | Canary rollout, automated health check rollback | High | `RB-*` (TBD) |
