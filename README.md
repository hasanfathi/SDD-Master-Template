# Spec-Driven Development (SDD v1.0) Master Template

A **production-grade, agent-portable, 0 → 100 Spec-Driven Development (SDD)** repository template built for **senior engineers and any AI coding agent** (Claude Code, Antigravity, GitHub Copilot, Cursor, Codex, OpenCode, and more).

> **Core Promise:** Clone this repo into **any** AI agent or IDE, run one command, and immediately continue **exactly where the previous session stopped** — with full memory of phases, epics, user stories, acceptance criteria, plans, scenarios, specs, architecture decisions, patterns, principles, approved tech stack, workflows, and Definition of Done (DoD).

```bash
python3 scripts/sdd.py resume
```

---

## Table of Contents
1. [Why This Template Exists](#why-this-template-exists)
2. [Quick Start (New Project vs. Existing Project)](#quick-start)
3. [Repository Structure](#repository-structure)
4. [End-to-End Traceability & Lifecycle](#end-to-end-traceability--lifecycle)
5. [Cross-Agent Continuity (Claude, Antigravity, Copilot, Cursor)](#cross-agent-continuity)
6. [Complete CLI Reference (`scripts/sdd.py`)](#complete-cli-reference)
7. [Workflows Playbooks (`WF-01`–`WF-09`)](#workflows-playbooks)
8. [Definition of Ready (DoR) & Definition of Done (DoD)](#definition-of-ready--definition-of-done)
9. [Optional Domain Packs (`docs/packs/`)](#optional-domain-packs)
10. [Find Anything Fast](#find-anything-fast)
11. [Canonical vs. Auto-Generated Files](#canonical-vs-auto-generated-files)
12. [CI/CD & Quality Gates](#cicd--quality-gates)
13. [Requirements](#requirements)

---

## Why This Template Exists

Most AI-assisted projects fail as they grow because context lives inside scattered chat histories: specs drift from code, patterns break across sessions, architectural decisions get forgotten, dependencies sneak in unvetted, and production readiness gets bolted on at the end.

This environment fixes all of that using **zero-dependency, Git-tracked files**:

- **Zero agent lock-in:** One canonical [`AGENTS.md`](AGENTS.md) with thin adapters for Claude (`CLAUDE.md`), Copilot (`.github/copilot-instructions.md`), and Cursor (`.cursor/rules/sdd.mdc`).
- **Zero external tooling required:** `scripts/sdd.py` runs on pure **Python 3.9+ standard library**.
- **Strict spec-first engineering:** Every line of code traces back through `REQ → EPIC → US → SCN/AC → SPEC/ADR → TASK → TEST → RB`.
- **Hard automated gates:** Enforces unique IDs, no circular task deps, no `done` tasks with open blockers or missing `dod_verified`, explicit waiver rationale/approvers, valid `spec_refs`/`detail_doc`/`scenario_refs`, generated-doc freshness, anti-rot placeholder warnings, and basic secret-pattern scanning.
- **Ready for real projects:** `src/backend/` and `src/frontend/` start **clean and empty**, ready for whatever runtime/framework you approve in Gate `G1`.

---

## Quick Start

### A. Launch a Brand-New Project From This Template
```bash
# 1. Verify the template is healthy
python3 scripts/sdd.py doctor

# 2. (Optional) Save the clean master template baseline in Git
git init && git add . && git commit -m "chore: SDD v1.0 master template"

# 3. Initialize your project (optionally activate domain packs & reset backlog)
python3 scripts/sdd.py init \
  --name "MyProject" \
  --slug "my-project" \
  --summary "Short description of what we are building" \
  --packs ai-agent,web-saas \
  --clean-backlog --yes

# 4. Follow the lifecycle workflows
python3 scripts/sdd.py workflow 03   # Discovery -> PRD -> C4 -> ADRs -> Tech Stack (G0->G1)
python3 scripts/sdd.py workflow 09   # Pre-Dev Plans, Detailed US Dossiers & Scenarios
python3 scripts/sdd.py workflow 04   # Specs -> Contracts -> Vertical Slices -> Tests (G2->G5)
```

### B. Resume an Existing Project (Any Agent / Any Machine)
```bash
python3 scripts/sdd.py resume              # Exact stopping point, progress, blockers, next steps
python3 scripts/sdd.py next                # Highest-priority unblocked task
python3 scripts/sdd.py context TASK-006    # Minimal, focused AI context bundle for that task
```

### C. Every Prompt That Makes Any Change (Mandatory Sync Loop)
```bash
python3 scripts/sdd.py impact              # Lists every related .json/.md file to update
python3 scripts/sdd.py checkpoint --agent "Claude Code" --summary "Completed auth spec & contract"
make verify                                # Runs sync + validate + sync --check + unit tests
```
See [`AGENTS.md`](AGENTS.md) §4 for the full Change-Type → Related-Files Impact Matrix enforced across every AI agent.

---

## Repository Structure

```text
.
├── AGENTS.md                        # Canonical operating contract for ALL AI agents
├── CLAUDE.md                        # Thin adapter → AGENTS.md (Claude Code)
├── STATUS.md                        # [AUTO] Rollup dashboard (Phase → Epic → Story → AC → Task)
├── TRACEABILITY.md                  # [AUTO] Bidirectional coverage & orphan report
├── Makefile                         # One-word shortcuts (resume, status, next, trace, doctor, verify)
├── CODEOWNERS                       # Ownership mapping for reviews & gates
├── CHANGELOG.md                     # Release history (Keep a Changelog / SemVer)
├── .editorconfig                    # Consistent formatting across editors
├── .gitattributes                   # LF line endings & generated-file markers
├── .env.example                     # Safe config placeholder template (never commit real secrets)
├── .github/
│   ├── copilot-instructions.md      # Thin adapter → AGENTS.md (GitHub Copilot)
│   ├── PULL_REQUEST_TEMPLATE.md     # Traceability + DoD enforcement checklist
│   ├── ISSUE_TEMPLATE/              # User Story & ADR Proposal templates
│   └── workflows/sdd-gates.yml      # CI: validate, sync --check, doctor, unit tests
├── .cursor/rules/sdd.mdc            # Thin adapter → AGENTS.md (Cursor)
├── state/                           # Live cross-agent session memory
│   ├── project_state.json           # Active phase/gate/epic/story/task, blockers, packs, last session
│   ├── HANDOFF.md                   # Compact 30-second resume briefing
│   └── SESSION_LOG.md               # Append-only cross-agent history
├── work/                            # Canonical hierarchical backlog (JSON)
│   ├── phases.json                  # PH-* (Gates BOOT, G0–G7) + exit criteria
│   ├── epics.json                   # EPIC-* linked to phases & REQ-*
│   ├── stories.json                 # US-* with AC-* (Given/When/Then), detail_doc & scenario_refs
│   └── tasks.json                   # TASK-* atomic vertical slices, deps, blockers, claimed_by, dod_verified
├── docs/                            # Complete 0 → 100 documentation hub (start at docs/README.md)
│   ├── README.md                    # Master navigation hub & "I Want To..." index
│   ├── 00-governance/               # Gates, strict DoR/DoD (+ dod_checklist.json), Agent Protocol, 9 workflows
│   ├── 01-product/                  # PRD, REQ-*, Risk Register, Decisions Queue, planning/ (PLAN-*, US-*, SCN-*)
│   ├── 02-architecture/             # C4 diagrams (Mermaid), data/control flows, failure modes (FMEA)
│   ├── 03-patterns-principles/      # Engineering principles, design patterns catalog, coding & API standards
│   ├── 04-adr/                      # Architecture Decision Records (MADR) + auto-generated index
│   ├── 05-tech-stack/               # tech_stack.json registry + auto-generated TECH_STACK.md + policy
│   ├── 06-specs-contracts/          # specs/ (backend, frontend, shared, api, db), contracts/, error taxonomy, INDEX.md
│   ├── 07-security-compliance/      # STRIDE threat model, AuthN/Z, secrets, privacy & supply chain
│   ├── 08-testing-quality/          # Test pyramid strategy & TEST-* traceability matrix
│   ├── 09-delivery-cicd/            # Branching, commits, SemVer, CI/CD spec, IaC & environments
│   ├── 10-operations-sre/           # SLOs, OTel, runbooks (RB-*), DR/incidents, FinOps, Go-Live checklist
│   ├── packs/                       # Opt-in packs: ai-agent, web-saas, embedded-edge, data-ml
│   └── schemas/                     # JSON Schemas for work/ and tech_stack.json
├── src/                             # Production source code (see src/README.md)
│   ├── backend/                     # Empty — ready to scaffold after G1 tech approval
│   ├── frontend/                    # Empty — ready to scaffold after G1 tech approval
│   └── shared/                      # Cross-boundary DTOs, schemas, error codes (no business logic)
├── scripts/sdd.py                   # Zero-dependency CLI engine
└── tests/test_sdd.py                # Automated test suite verifying SDD tooling & invariants
```

> Note on Git: `src/backend/` and `src/frontend/` are intentionally empty on disk. Git tracks directories once they contain a file (or `.gitkeep`).

---

## End-to-End Traceability & Lifecycle

```mermaid
flowchart LR
  REQ["REQ-* (Requirements)"] --> PLAN["PLAN-* (Delivery Plans)"]
  REQ --> EPIC["EPIC-*"]
  EPIC --> US["US-* (Detailed Dossier + AC-*)"]
  US --> SCN["SCN-* (Behavioral Scenarios)"]
  SCN --> SPEC["SPEC-* & Contracts"]
  SPEC --> ADR["ADR-* & Tech Stack"]
  US --> TASK["TASK-* (Vertical Slices)"]
  TASK --> CODE["src/backend & src/frontend"]
  AC["AC-*"] --> TEST["TEST-* (Verification)"]
  SPEC --> RB["RB-* (SRE Runbooks)"]
```

### Lifecycle Gates (`BOOT`, `G0`–`G7`)
| Gate | Phase | Hard Exit Outcome |
| :--- | :--- | :--- |
| **`BOOT`** | `PH-01` SDD Foundation | Portable SDD environment healthy, validated, and tested |
| **`G0`** | `PH-02` Discovery & Framing | PRD, explicit non-goals, KPIs, `REQ-*`, risks, and open questions captured |
| **`G1`** | `PH-03` Architecture & Decisions | C4 diagrams, flows, FMEA, accepted `ADR-*`, and approved `tech_stack.json` |
| **`G2`** | `PH-04` Specs & Contracts | Approved `SPEC-*` and validated OpenAPI/AsyncAPI/Proto/DB contracts |
| **`G3`** | `PH-05` Security & NFR Design | STRIDE mitigations, AuthN/Z, secrets/PII controls, SLO & FinOps budgets |
| **`G4`** | `PH-06` Planning & Delivery | Atomic `TASK-*` slices, `TEST-*` matrix, CI/CD, IaC & rollback plan |
| **`G5`** | `PH-07` Implementation | MVP code matches specs/ADRs/patterns with passing unit & contract tests |
| **`G6`** | `PH-08` Verification | 100% MVP `AC-*` passed/waived; E2E, load & security gates green |
| **`G7`** | `PH-09` Production & SRE | Signed-off Go-Live checklist, live OTel/alerts, tested runbooks & DR drill |

See [`docs/00-governance/LIFECYCLE_GATES.md`](docs/00-governance/LIFECYCLE_GATES.md).

---

## Cross-Agent Continuity

All agent-specific files stay minimal pointers to [`AGENTS.md`](AGENTS.md) so rules **never diverge**:

| Tool | Entry File | Behavior |
| :--- | :--- | :--- |
| **Antigravity / Codex / OpenCode** | [`AGENTS.md`](AGENTS.md) | Direct canonical source of truth |
| **Claude Code** | [`CLAUDE.md`](CLAUDE.md) | Routes straight to `AGENTS.md` + `sdd.py resume` |
| **GitHub Copilot** | [`.github/copilot-instructions.md`](.github/copilot-instructions.md) | Routes straight to `AGENTS.md` |
| **Cursor** | [`.cursor/rules/sdd.mdc`](.cursor/rules/sdd.mdc) | Always-applied rule routing to `AGENTS.md` |

Persistent state lives in `state/` (`project_state.json`, `HANDOFF.md`, `SESSION_LOG.md`) and `work/*.json` — **never** solely in chat history.

---

## Complete CLI Reference (`scripts/sdd.py`)

Every command works via `python3 scripts/sdd.py <cmd>` (most also have `Makefile` shortcuts):

### Orient, Search & Context
| Command | Make | Description |
| :--- | :--- | :--- |
| `resume` | `make resume` | Compact session resume briefing (phase, gate, task, progress, blockers, next actions) |
| `status` | `make status` | Progress bars across Phases, Epics, Stories, ACs, and Tasks |
| `next` | `make next` | Recommends next unblocked task (or explains dependencies/blockers) |
| `trace` | `make trace` | Bidirectional coverage & orphan check (`REQ → EPIC`, `AC → TASK`, `AC → TEST`) |
| `find "<query>"` | — | Instant repo-wide search across filenames, docs, specs, ADRs, state & work items |
| `context <TASK-ID>` | — | Minimal, focused AI context pack for a single task |
| `impact [paths...]` | `make impact` | Audits changed files and prints every related `.json`/`.md` file to sync |

### Work Lifecycle & Handoff
| Command | Description |
| :--- | :--- |
| `start <TASK-ID> --agent "<name>" [--branch "<branch>"]` | Verifies DoR, claims task, updates `project_state.json`, syncs views |
| `complete <TASK-ID>` | Verifies dependencies, blockers & `spec_refs`; marks `done` (`dod_verified=true`); syncs |
| `block <TASK-ID> --id BLK-XXX --reason "..." --owner "..." [--severity ...]` | Marks task blocked and logs blocker in `project_state.json` |
| `checkpoint --agent "<name>" --summary "..." [--focus "..."] [--next "..."]` | Updates `last_session`, prepends `SESSION_LOG.md`, validates & syncs |
| `init --name "..." --slug "..." --summary "..." [--packs a,b] [--clean-backlog --yes]` | Initializes this template for a brand-new project |

### Governance, Scaffolding & Quality Gates
| Command | Make | Description |
| :--- | :--- | :--- |
| `workflow [name]` | `make workflow` | Lists all 9 playbooks or prints a specific workflow |
| `dod <level> [ID]` | — | Displays DoD checklist & audits live status (`task`, `story`, `epic`, `phase`, etc.) |
| `new-plan "<title>"` | — | Scaffolds `PLAN-NNNN` under `docs/01-product/planning/plans/` |
| `new-story-doc <US-ID> "<title>"` | — | Scaffolds detailed `US-*` dossier under `docs/01-product/planning/stories/` |
| `new-scenario "<title>" --story <US-ID>` | — | Scaffolds `SCN-NNNN` under `docs/01-product/planning/scenarios/` |
| `new-spec "<title>" --area backend\|frontend\|shared\|api\|db` | — | Scaffolds `SPEC-NNNN` under `docs/06-specs-contracts/specs/<area>/` |
| `new-adr "<title>"` | — | Scaffolds `ADR-NNNN` under `docs/04-adr/` and updates index |
| `new-runbook "<title>"` | — | Scaffolds `RB-NNNN` under `docs/10-operations-sre/` |
| `doctor` | `make doctor` | Full environment health check (files, dirs, workflows, errors, warnings, drift) |
| `validate [--strict]` | `make validate` / `make strict` | Validates IDs, refs, cycles, waivers, `dod_verified` (`--strict` fails on warnings) |
| `sync [--check]` | `make sync` / `make check` | Regenerates or drift-checks all 6 auto-generated Markdown files |
| `python3 -m unittest discover -s tests -q` | `make test` | Runs SDD tooling unit tests (`16` tests) |
| — | `make verify` | Full local verification: `sync` + `validate` + `sync --check` + `test` |

---

## Workflows Playbooks

Master flowchart & routing table: [`docs/00-governance/workflows/README.md`](docs/00-governance/workflows/README.md)

| ID | Workflow | When to Use |
| :--- | :--- | :--- |
| **`WF-01`** | [New Project Bootstrap](docs/00-governance/workflows/01-new-project-bootstrap.md) | Starting a fresh project from this template |
| **`WF-02`** | [Session Resume & Handoff](docs/00-governance/workflows/02-session-resume-and-handoff.md) | Opening/closing any session across agents |
| **`WF-03`** | [Discovery → Architecture](docs/00-governance/workflows/03-discovery-to-architecture.md) | Moving `G0 → G1` (PRD, `REQ-*`, C4, FMEA, ADRs, tech stack) |
| **`WF-04`** | [End-to-End Feature Delivery](docs/00-governance/workflows/04-feature-delivery.md) | Building any feature slice `G2 → G5` |
| **`WF-05`** | [Bugfix & Production Hotfix](docs/00-governance/workflows/05-bugfix-and-hotfix.md) | Fixing defects or mitigating `SEV-1`/`SEV-2` incidents |
| **`WF-06`** | [ADR & Spec-Drift Change](docs/00-governance/workflows/06-architecture-change-and-adr.md) | Handling architectural forks or spec mismatches |
| **`WF-07`** | [Release, Go-Live & Rollback](docs/00-governance/workflows/07-release-and-rollback.md) | Staging soak, canary rollout, Go-Live (`G7`) & rollback |
| **`WF-08`** | [Safe Refactor & Tech Debt](docs/00-governance/workflows/08-refactor-and-tech-debt.md) | Behavior-preserving refactors & dependency upgrades |
| **`WF-09`** | [Pre-Dev Planning & Scenarios](docs/00-governance/workflows/09-pre-dev-planning-and-scenarios.md) | Creating `PLAN-*`, detailed `US-*` dossiers & `SCN-*` before coding |

---

## Definition of Ready & Definition of Done

Full specification: [`docs/00-governance/DEFINITION_OF_READY_DONE.md`](docs/00-governance/DEFINITION_OF_READY_DONE.md)  
Machine-readable registry: [`docs/00-governance/dod_checklist.json`](docs/00-governance/dod_checklist.json)

Covers **12 artifact levels**: `phase`, `epic`, `story`, `ac`, `task`, `spec`, `adr`, `bugfix`, `pr`, `release`, `plan`, and `scenario`.

Key auto-enforced invariants:
- `TASK-*` cannot be `done` without `dod_verified: true`, zero open blockers, and all `depends_on` tasks `done`.
- `AC-*` cannot be `waived` without non-empty `waiver_reason` and `waived_by` (expired `waiver_expires` triggers warnings).
- `US-*` cannot be `done` while any `AC-*` is unfinished or any child `TASK-*` is open.
- `EPIC-*` cannot be `done` while any child `US-*` is open; `PH-*` cannot be `done` while any child `EPIC-*` is open.
- Referenced `spec_refs`, `detail_doc`, `scenario_refs`, and `adr_refs` must resolve cleanly on disk.

---

## Optional Domain Packs

Keep core SDD lean and activate **only** the pack(s) your project needs via `sdd.py init --packs ...`:

| Pack | Guide | Focus Areas |
| :--- | :--- | :--- |
| **`ai-agent`** | [docs/packs/ai-agent/README.md](docs/packs/ai-agent/README.md) | Golden evals (`EVAL-*`), prompt versioning, tool sandboxing, HITL, prompt-injection defense, token/cost caps |
| **`web-saas`** | [docs/packs/web-saas/README.md](docs/packs/web-saas/README.md) | Multi-tenancy isolation, rate limits, webhooks, WCAG/CWV/a11y, billing/entitlements |
| **`embedded-edge`** | [docs/packs/embedded-edge/README.md](docs/packs/embedded-edge/README.md) | RAM/Flash/power budgets, offline store-and-forward, signed OTA rollback, watchdogs, device keys |
| **`data-ml`** | [docs/packs/data-ml/README.md](docs/packs/data-ml/README.md) | Data contracts, idempotent backfills, lineage, split hygiene, model cards, drift alerts |

---

## Find Anything Fast

- **Browse by need:** Open [`docs/README.md`](docs/README.md) for the complete *"I Want To..."* lookup table.
- **Search by keyword or ID:** `python3 scripts/sdd.py find "rollback"` · `find "STRIDE"` · `find "TASK-006"`.
- **Inspect patterns & principles:** [`docs/03-patterns-principles/README.md`](docs/03-patterns-principles/README.md).
- **Inspect approved tech stack:** [`docs/05-tech-stack/TECH_STACK.md`](docs/05-tech-stack/TECH_STACK.md).

---

## Canonical vs. Auto-Generated Files

**Edit directly (canonical sources):**
- `work/*.json`, `state/*`, `docs/05-tech-stack/tech_stack.json`, and all authored Markdown docs/contracts.

**Never hand-edit (regenerated deterministically by `python3 scripts/sdd.py sync`):**
- `STATUS.md`
- `TRACEABILITY.md`
- `docs/04-adr/README.md`
- `docs/05-tech-stack/TECH_STACK.md`
- `docs/01-product/planning/INDEX.md`
- `docs/06-specs-contracts/INDEX.md`

If two branches conflict on an auto-generated file during merge, resolve `work/*.json` or the source doc first, then run `python3 scripts/sdd.py sync`.

---

## CI/CD & Quality Gates

[`.github/workflows/sdd-gates.yml`](.github/workflows/sdd-gates.yml) runs on every PR and push to `main`:
1. `python3 scripts/sdd.py validate`
2. `python3 scripts/sdd.py sync --check`
3. `python3 scripts/sdd.py doctor`
4. `python3 -m unittest discover -s tests -v`

Extend the workflow with language-specific build, lint, type-check, SAST, SCA/CVE, secret-scan, and test jobs once your runtime stack is approved in Gate `G1` (see [`docs/09-delivery-cicd/CICD_PIPELINE_SPEC.md`](docs/09-delivery-cicd/CICD_PIPELINE_SPEC.md)).

---

## Requirements
- **Python 3.9+** (standard library only — zero `pip install` required)
- **Git** (recommended for cross-agent history, branching, and PR gates)
- **`make`** (optional — every target maps directly to a `python3 scripts/sdd.py` command)
