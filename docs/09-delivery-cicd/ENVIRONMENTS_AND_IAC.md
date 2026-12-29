# Environments & Infrastructure as Code (IaC)

## Environment Matrix
| Environment | Purpose | Data | Parity Notes |
| :--- | :--- | :--- | :--- |
| **local** | Developer & AI-agent inner loop | Synthetic / seeded | Mirror service dependencies via container/emulator |
| **dev** | Continuous integration preview | Synthetic only | Auto-deploy from `main` or PR preview |
| **staging** | Pre-release verification (`G6`) | Anonymized/synthetic | Production-like topology, smaller scale |
| **production** | Live users (`G7`) | Real data | HA, backups, strict IAM, full SLO alerting |

## IaC & Config Rules
- Manage all cloud/runtime infrastructure declaratively in version control (no manual console drift).
- Separate **environment config** (env vars/config maps) from **secrets** (secret manager).
- Pin provider/module versions and base image digests.
- Enforce automated drift detection and cost budget alerts before `G7`.
