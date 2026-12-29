# 10 — Production Operations & SRE

> **Gate:** `G7` — Nothing is considered "100% production ready" until monitoring, alerts, runbooks, recovery, and sign-off are verified.

- [SLOS_AND_OBSERVABILITY.md](SLOS_AND_OBSERVABILITY.md) — SLIs, SLOs, error budgets, OTel telemetry & alerting rules.
- [RUNBOOK_TEMPLATE.md](RUNBOOK_TEMPLATE.md) — Standard `RB-*` operational runbook format (create with `scripts/sdd.py new-runbook`).
- [DR_AND_INCIDENT_RESPONSE.md](DR_AND_INCIDENT_RESPONSE.md) — RPO/RTO, backup/restore drills, severity levels & postmortems.
- [FINOPS_AND_COST_GUARDRAILS.md](FINOPS_AND_COST_GUARDRAILS.md) — Cloud/API/LLM budget envelopes, quotas, and runaway-cost kill switches.
- [PRODUCTION_READINESS_CHECKLIST.md](PRODUCTION_READINESS_CHECKLIST.md) — Final 0 → 100 Go-Live sign-off gate.
