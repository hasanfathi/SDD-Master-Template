# WF-05: Bugfix & Production Hotfix

- **Trigger:** Failing test, reported user defect, or active production incident (`SEV-1` / `SEV-2` / `SEV-3`).
- **Owner:** On-call / assigned engineer

## Track A — Standard Bugfix (`SEV-3` / Non-Urgent)
1. **Triage & Track:** Create or claim a `TASK-*` under the relevant `US-*` (or dedicated bugfix story) with severity and affected `AC-*` / `SPEC-*`.
2. **Reproduce First:** Write a minimal failing regression test demonstrating the bug.
3. **Root-Cause & Fix:** Fix the cause (not just symptoms) with the smallest clean diff respecting `docs/03-patterns-principles/`.
4. **Verify:** Confirm the regression test passes + full relevant test suite passes.
5. **Update Spec/Docs:** If expected behavior was previously ambiguous, clarify the `SPEC-*` and `AC-*`.
6. **Close:** Audit `python3 scripts/sdd.py dod bugfix`, update `work/tasks.json`, and run `make verify`.

## Track B — Production Hotfix (`SEV-1` / `SEV-2`)
1. **Mitigate User Impact First:** Follow the matching `RB-*` runbook (toggle feature flag, rollback last deploy, or rate-limit). Stability beats perfect root cause during an outage.
2. **Cut Hotfix Branch:** `fix/TASK-XXX-hotfix-<slug>` from the deployed release tag or `main`.
3. **Targeted Fix + Regression Test:** Keep diff strictly minimal; still run CI lint/test/security checks (no blind cowboy pushes).
4. **Deploy & Verify Recovery:** Watch error rate, latency, and synthetic smoke checks until green.
5. **Forward-Port:** Ensure hotfix commit is merged back into `main`.
6. **Blameless Postmortem:** Record timeline, root cause, and preventive `TASK-*` items per `docs/10-operations-sre/DR_AND_INCIDENT_RESPONSE.md`.

## Exit Gate / DoD
- [ ] Root cause documented and reproducing regression test passes.
- [ ] Minimal diff merged and `make verify` passes.
- [ ] Postmortem + preventive `TASK-*` filed for every `SEV-1`/`SEV-2`.
