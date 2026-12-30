# Documentation Hub (`docs/`)

Fast navigation hub for every specification, decision, standard, plan, workflow, and operational guide in this repository.

## Find Anything Fast ("I Want To...")
| Need | Go Directly To | CLI Shortcut |
| :--- | :--- | :--- |
| Resume where the last AI agent stopped | [../state/HANDOFF.md](../state/HANDOFF.md) · [../AGENTS.md](../AGENTS.md) | `python3 scripts/sdd.py resume` |
| See live project progress | [../STATUS.md](../STATUS.md) | `python3 scripts/sdd.py status` |
| Check requirement/test coverage gaps | [../TRACEABILITY.md](../TRACEABILITY.md) | `python3 scripts/sdd.py trace` |
| Follow the right process / playbook | [00-governance/workflows/README.md](00-governance/workflows/README.md) | `python3 scripts/sdd.py workflow` |
| Check Definition of Ready / Done | [00-governance/DEFINITION_OF_READY_DONE.md](00-governance/DEFINITION_OF_READY_DONE.md) | `python3 scripts/sdd.py dod <level> [ID]` |
| Read or edit PRD, `REQ-*`, risks, open questions | [01-product/README.md](01-product/README.md) | — |
| Write delivery plans, detailed `US-*`, or `SCN-*` | [01-product/planning/README.md](01-product/planning/README.md) · [INDEX](01-product/planning/INDEX.md) | `sdd.py new-plan \| new-story-doc \| new-scenario` |
| Inspect C4 diagrams, flows, or failure modes | [02-architecture/README.md](02-architecture/README.md) | — |
| Check engineering principles, patterns & code rules | [03-patterns-principles/README.md](03-patterns-principles/README.md) | — |
| Read or propose Architecture Decisions (`ADR-*`) | [04-adr/README.md](04-adr/README.md) | `python3 scripts/sdd.py new-adr "<title>"` |
| Check approved technologies & dependency rules | [05-tech-stack/TECH_STACK.md](05-tech-stack/TECH_STACK.md) · [Policy](05-tech-stack/DEPENDENCY_POLICY.md) | — |
| Find backend/frontend/API/DB specs & contracts | [06-specs-contracts/README.md](06-specs-contracts/README.md) · [INDEX](06-specs-contracts/INDEX.md) | `sdd.py new-spec "<title>" --area <area>` |
| Check STRIDE threats, AuthN/Z, secrets, privacy | [07-security-compliance/README.md](07-security-compliance/README.md) | — |
| Check test strategy & `TEST-*` matrix | [08-testing-quality/README.md](08-testing-quality/README.md) | — |
| Check branching, CI/CD, IaC & environments | [09-delivery-cicd/README.md](09-delivery-cicd/README.md) | — |
| Check SLOs, OTel, runbooks, DR, FinOps, Go-Live | [10-operations-sre/README.md](10-operations-sre/README.md) | `python3 scripts/sdd.py new-runbook "<title>"` |
| Opt into domain rules (AI, SaaS, Edge, Data/ML) | [packs/README.md](packs/README.md) | `sdd.py init --packs ...` |
| Inspect JSON schemas for `work/` & `tech_stack.json` | [schemas/README.md](schemas/README.md) | — |
| Search across **everything** by keyword or ID | — | `python3 scripts/sdd.py find "<query>"` |
| Check which `.md`/`.json` files must update after any edit | [../AGENTS.md](../AGENTS.md) | `python3 scripts/sdd.py impact` |

## Folder Map (Ordered 0 → 100 Production Lifecycle)
| Folder | Gate | Purpose |
| :--- | :--- | :--- |
| [`00-governance/`](00-governance/README.md) | `BOOT` | SDD methodology, gates, DoR/DoD, cross-agent protocol, 9 workflows |
| [`01-product/`](01-product/README.md) | `G0` | PRD, `REQ-*`, risk register, decisions queue, pre-dev `planning/` |
| [`02-architecture/`](02-architecture/README.md) | `G1` | C4 diagrams, data/control flows, failure modes (FMEA) |
| [`03-patterns-principles/`](03-patterns-principles/README.md) | All | Principles, approved design patterns, coding & API standards |
| [`04-adr/`](04-adr/README.md) | `G1`+ | Immutable Architecture Decision Records (MADR) + auto-index |
| [`05-tech-stack/`](05-tech-stack/TECH_STACK.md) | `G1`+ | Canonical `tech_stack.json` registry, rendered table, policy |
| [`06-specs-contracts/`](06-specs-contracts/README.md) | `G2` | Feature specs (`backend/`, `frontend/`, `shared/`, `api/`, `db/`), contracts, error taxonomy |
| [`07-security-compliance/`](07-security-compliance/README.md) | `G3` | STRIDE threat model, AuthN/AuthZ, secrets, privacy & supply chain |
| [`08-testing-quality/`](08-testing-quality/README.md) | `G4`/`G6` | Test pyramid strategy & `TEST-*` traceability matrix |
| [`09-delivery-cicd/`](09-delivery-cicd/README.md) | `G4` | Branching, releases, CI/CD pipeline spec, IaC & environments |
| [`10-operations-sre/`](10-operations-sre/README.md) | `G7` | SLOs, OTel, runbooks, DR/incidents, FinOps, Go-Live checklist |
| [`packs/`](packs/README.md) | Opt-in | Modular domain add-ons: `ai-agent`, `web-saas`, `embedded-edge`, `data-ml` |
| [`schemas/`](schemas/README.md) | Tooling | JSON Schema contracts for machine-readable SDD state |
