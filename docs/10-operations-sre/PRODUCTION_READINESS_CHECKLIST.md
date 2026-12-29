# Production Readiness Checklist (0 → 100 Go-Live Gate `G7`)

Every item must be checked (or formally waived with owner + expiry date) before production launch.

## Product & Traceability
- [ ] All MVP `REQ-*`, `US-*`, and `AC-*` items verified (`pass` or signed waiver).
- [ ] `STATUS.md` synced cleanly (`python3 scripts/sdd.py validate && python3 scripts/sdd.py sync --check`).
- [ ] Release notes & user/operator documentation updated.

## Architecture & Decisions
- [ ] C4 diagrams, data flows, and FMEA match the actual deployed system.
- [ ] All architectural decisions recorded as `accepted` ADRs in `docs/04-adr/`.
- [ ] `docs/05-tech-stack/tech_stack.json` has zero unapproved or undocumented production dependencies.

## Security & Compliance
- [ ] STRIDE High/Critical threats mitigated and verified.
- [ ] AuthN/AuthZ deny-by-default verified; no over-privileged IAM roles.
- [ ] Zero secrets in repo/logs/images; rotation documented.
- [ ] SAST, SCA/CVE, and secret scans green; zero open Critical/High CVEs.

## Testing & Reliability
- [ ] Unit, contract, integration, and E2E suites green in CI.
- [ ] Load/performance tests confirm latency, throughput, and resource headroom vs. SLOs.
- [ ] Timeouts, retries, circuit breakers, rate limits, and graceful shutdown verified.

## Delivery & Recovery
- [ ] Reproducible IaC & CI/CD pipeline tested end-to-end.
- [ ] Feature flags / canary rollout and rollback steps rehearsed.
- [ ] Automated backups enabled and **restore drill succeeded** within target RTO/RPO.

## Operations & SRE
- [ ] Structured JSON logs, RED/USE metrics, and distributed traces flowing to production backend.
- [ ] Dashboards created; actionable symptom-based alerts tested and routed to on-call.
- [ ] `RB-*` runbooks linked to every paging alert.
- [ ] On-call rotation, escalation contacts, and post-launch review date scheduled.

## Sign-Off
| Role | Name | Date | Approved? |
| :--- | :--- | :--- | :--- |
| Product Owner | TBD | — | `[ ]` |
| Tech Lead | TBD | — | `[ ]` |
| Security Lead | TBD | — | `[ ]` |
| SRE / Ops Lead | TBD | — | `[ ]` |
