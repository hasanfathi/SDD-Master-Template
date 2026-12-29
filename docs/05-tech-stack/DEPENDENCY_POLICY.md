# Technology Dependency & Governance Policy

All languages, runtimes, frameworks, databases, queues, cloud services, and major libraries used in this project **must** be registered in [`tech_stack.json`](tech_stack.json) (rendered to [`TECH_STACK.md`](TECH_STACK.md) by `python3 scripts/sdd.py sync`).

## Lifecycle Statuses
| Status | Meaning | Rule |
| :--- | :--- | :--- |
| **`approved`** | Default choice vetted for production | Use freely within documented purpose |
| **`trial`** | Under evaluation / placeholder awaiting ADR | Requires explicit approval before production use |
| **`hold`** | Do not adopt for new code | Existing usages remain until planned migration |
| **`deprecated`** | Scheduled for removal | Actively migrate away; block new imports in review |

## Introducing a New Technology (Required Checklist)
1. Confirm no existing `approved` technology already solves the problem well enough.
2. Evaluate: maintenance health, community adoption, license compatibility (permissive preferred; flag GPL/AGPL for review), CVE history, operational cost, and exit/lock-in risk.
3. Document rejected alternatives and tradeoffs in an ADR (`python3 scripts/sdd.py new-adr "Adopt <Tech>"`).
4. Add an entry to `docs/05-tech-stack/tech_stack.json` with pinned version range, owner, upgrade policy, and `adr_refs`.
5. Run `python3 scripts/sdd.py sync && python3 scripts/sdd.py validate`.

## Security & Upgrade Policy
- Commit lockfiles for every runtime dependency ecosystem.
- Patch **Critical** CVEs within 48 hours and **High** CVEs within 7 days.
- Review minor/major upgrades on a scheduled cadence (monthly/quarterly) with CI verification.
- Zero unpinned `latest` tags in Dockerfiles, CI workflows, or IaC modules.
