# WF-07: Release, Go-Live & Rollback (`G6 → G7`)

- **Trigger:** Release candidate ready for staging verification and production deployment.
- **Owner:** `qa-lead` + `devops-lead` + `sre-lead`

## Stage A — Staging Verification (`PH-08` / `G6`)
1. Confirm all release `TASK-*` items are `done` and `make verify` passes on `main`.
2. Deploy the **exact** immutable artifact (SHA/tag) to `staging` with forward migrations.
3. Run full integration, E2E, load/performance (vs. SLO budgets), and security scans (SAST/SCA/DAST/secrets).
4. Verify every MVP `AC-*` is `pass` (or validly `waived` with reason/approver).
5. Audit:
   ```bash
   python3 scripts/sdd.py dod phase PH-08
   ```

## Stage B — Production Go-Live (`PH-09` / `G7`)
1. Verify all `RB-*` runbooks exist (`python3 scripts/sdd.py new-runbook "<Alert Name>"`) and are linked to actionable paging alerts.
2. Execute/confirm backup **restore drill** against target RPO/RTO.
3. Complete sign-off table in `docs/10-operations-sre/PRODUCTION_READINESS_CHECKLIST.md`.
4. Audit release DoD:
   ```bash
   python3 scripts/sdd.py dod release
   ```
5. Roll out progressively (canary `1% → 10% → 50% → 100%` or behind feature flags), watching RED/USE metrics, error budget burn, and synthetic probes.
6. Tag release (`SemVer`), publish changelog, and schedule post-launch review.

## Rollback Procedure (Trigger Immediately on Breach)
- **Triggers:** Error-budget fast burn, sustained 5xx spike, p99 SLO breach, failed health check, data corruption risk.
- **Actions:** Disable feature flag / kill switch → redeploy previous known-good artifact SHA → confirm backward-compatible DB state → verify synthetic checks green → open `SEV-1`/`SEV-2` postmortem (`WF-05`).

## Exit Gate / DoD
- [ ] `PRODUCTION_READINESS_CHECKLIST.md` 100% signed off.
- [ ] Telemetry, alerts, and runbooks verified live in production.
- [ ] Rollback procedure tested and documented.
