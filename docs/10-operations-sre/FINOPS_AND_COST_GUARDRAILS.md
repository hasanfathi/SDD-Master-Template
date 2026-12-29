# FinOps & Cost Guardrails

Production readiness includes predictable **cost ceilings and runaway protection**, especially for cloud compute, storage, egress, third-party APIs, and LLM token usage.

## Budget Envelope (Lock in `G3` / Verify in `G7`)
| Resource / Cost Driver | Expected Baseline | Monthly Hard Alert | Hard Kill-Switch / Cap | Owner |
| :--- | :--- | :--- | :--- | :--- |
| Compute / Hosting | TBD | 80% of budget | Autoscale max replicas | `devops-lead` |
| Database / Storage | TBD | 80% of budget | Retention/TTL policy | `devops-lead` |
| Third-Party / LLM APIs | TBD | 80% of budget | Per-user/tenant quota + circuit breaker | `tech-lead` |
| Observability (Logs/Traces) | TBD | 80% of budget | Trace sampling & log-level policy | `sre-lead` |

## Mandatory Engineering Controls
- Set max retry budgets, request timeouts, and pagination caps on every endpoint and worker.
- Track cost-per-request / cost-per-active-user on the production dashboard once live.
- Add billing anomaly alerts before Gate `G7` launch sign-off.
