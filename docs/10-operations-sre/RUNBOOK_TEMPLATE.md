# RB-NNNN: Operational Runbook Title

- **ID:** `RB-NNNN`
- **Service / Alert:** `<alert name or component>`
- **Severity:** `SEV-1 | SEV-2 | SEV-3`
- **Owner:** `<team/role>`
- **Last Tested:** `YYYY-MM-DD`

## 1. Symptoms & User Impact
What triggers this runbook and what are users experiencing?

## 2. Immediate Triage (First 5 Minutes)
- Dashboard link(s):
- Log / trace query:
- Key health checks / status commands:

## 3. Mitigation Steps (Ordered Safest → Most Aggressive)
1. Step 1 (e.g., toggle kill switch / disable feature flag)
2. Step 2 (e.g., rollback release / scale workers)
3. Step 3 (e.g., failover / rate-limit abusive traffic)

## 4. Verification of Recovery
Exact metric/log/synthetic check confirming user impact is resolved.

## 5. Escalation Path
- Primary on-call → Tech Lead / SRE Lead → Security Lead (if compromise suspected).

## 6. Follow-Up
Open postmortem (for SEV-1/SEV-2) and create preventive `TASK-*` items.
