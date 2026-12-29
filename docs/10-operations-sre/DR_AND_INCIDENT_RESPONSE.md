# Disaster Recovery & Incident Response

## Recovery Objectives (Finalize in `G3` / `G7`)
| Metric | Target | Verification Method |
| :--- | :--- | :--- |
| **RPO** (Max acceptable data loss) | TBD (e.g., ≤ 15 min) | Automated backup + PITR check |
| **RTO** (Max acceptable downtime) | TBD (e.g., ≤ 30 min) | Scheduled restore drill in staging |

## Backup & Restore Rules
- Automated encrypted backups stored separately from primary failure domain.
- Unverified backups do **not** count — run a restore drill before `G7` and periodically thereafter.

## Incident Severity Matrix
| Severity | Definition | Response Target | Communication |
| :--- | :--- | :--- | :--- |
| **SEV-1** | Total outage, data loss, or active security breach | Immediate (<15 min) | Continuous updates + executive/user notice |
| **SEV-2** | Major feature degraded, high error rate, no workaround | <30 min | Regular status updates |
| **SEV-3** | Minor bug/degradation with workaround | Next business day | Ticket / channel update |

## Blameless Postmortem Template (SEV-1 / SEV-2)
1. **Summary & Impact** (duration, affected users/SLOs)
2. **Timeline** (UTC timestamps: detection → triage → mitigation → recovery)
3. **Root Cause & Contributing Factors**
4. **What Went Well / What Went Poorly / Where We Got Lucky**
5. **Action Items** (concrete `TASK-*` with owner and due date — fix systems, not people)
