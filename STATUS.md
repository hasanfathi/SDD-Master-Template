# Project Status Dashboard

> **AUTO-GENERATED** by `python3 scripts/sdd.py sync`. Do **not** edit manually — update `work/*.json` and `state/project_state.json`, then re-run `sync`.

- **Project:** `SampleEmbededAIAgent`
- **Stage:** `bootstrap`
- **Active Packs:** _none_
- **Active Focus:** `PH-02` (Gate `G0`) → `EPIC-002` → `US-004` → `TASK-006`
- **Focus Note:** SDD v1.0 template complete (PH-01 DONE) with mandatory per-change sync & 'sdd.py impact'.
- **Last Updated By:** Antigravity (Gemini Helium High) (`2026-12-30T10:41:15+03:30`)

## Overall Progress
| Level | Progress |
| :--- | :--- |
| **Phases** | `[##--------------] 11% (1/9)` |
| **Epics** | `[##--------------] 11% (1/9)` |
| **User Stories** | `[#######---------] 44% (7/16)` |
| **Acceptance Criteria** | `[#########-------] 54% (21/39)` |
| **Tasks** | `[#########-------] 58% (14/24)` |

## Open Blockers
| ID | Severity | Owner | Title | Unblock Action |
| :--- | :--- | :--- | :--- | :--- |
| `BLK-001` | `medium` | `project-owner` | Project domain, target users, and final tech stack not yet defined | Share product goals, constraints, target platform, and preferred technologies to populate docs/01-product/ and docs/05-tech-stack/tech_stack.json. |

## Phase Summary
| Phase | Gate | Name | Status | Owner | Epics |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `PH-01` | `BOOT` | SDD Foundation & Environment | `DONE` | `platform-lead` | 1/1 |
| `PH-02` | `G0` | Discovery & Product Framing | `IN PROGRESS` | `project-owner` | 0/1 |
| `PH-03` | `G1` | System Architecture & Decisions | `NOT STARTED` | `tech-lead` | 0/1 |
| `PH-04` | `G2` | Technical Specs & Contracts | `NOT STARTED` | `tech-lead` | 0/1 |
| `PH-05` | `G3` | Security, Privacy & NFR Design | `NOT STARTED` | `security-lead` | 0/1 |
| `PH-06` | `G4` | Implementation Planning & Delivery Setup | `NOT STARTED` | `tech-lead` | 0/1 |
| `PH-07` | `G5` | Engineering Implementation | `NOT STARTED` | `engineering` | 0/1 |
| `PH-08` | `G6` | Verification & Quality Gates | `NOT STARTED` | `qa-lead` | 0/1 |
| `PH-09` | `G7` | Production Launch & SRE Operations | `NOT STARTED` | `sre-lead` | 0/1 |

## Detailed Hierarchy (Phase → Epic → Story → AC → Task)

### PH-01 (BOOT) — SDD Foundation & Environment [`DONE`]

#### EPIC-001 — Agent-Portable SDD Environment Setup (`DONE`, `P0`)
- **`US-001`** Portable Agent Onboarding & Handoff Protocol — `DONE` · ACs `3/3` · Est `3`
  - AC `AC-001-01` [`PASS`]: Given A fresh clone opened in Claude, Antigravity, Copilot, or Cursor; when The agent loads its native instruction file; then It is routed directly to AGENTS.md as the single canonical source of truth without duplicated rules.
  - AC `AC-001-02` [`PASS`]: Given A repository containing state/project_state.json and state/HANDOFF.md; when An agent runs python3 scripts/sdd.py resume; then It prints current phase, gate, active epic/story/task, blockers, and exact next actions.
  - AC `AC-001-03` [`PASS`]: Given An agent finishes a work session; when It follows the Session End protocol; then Session log, handoff briefing, and project_state.json remain synchronized with validated work items.
  - Task `TASK-001` [`DONE`] (P0, `platform-lead`): Create AGENTS.md, tool adapters, and persistent session handoff state · DoD✓
- **`US-002`** Hierarchical Project Status Tracking — `DONE` · ACs `3/3` · Est `5`
  - AC `AC-002-01` [`PASS`]: Given Canonical JSON files under work/; when python3 scripts/sdd.py validate runs; then It enforces unique IDs, valid enums, valid parent/child references, and forbids marking a story done with unfinished acceptance criteria.
  - AC `AC-002-02` [`PASS`]: Given Validated work items; when python3 scripts/sdd.py sync runs; then STATUS.md is regenerated with live completion metrics for every Phase, Epic, User Story, AC, and Task.
  - AC `AC-002-03` [`PASS`]: Given A contributor modifies STATUS.md without updating work/*.json; when python3 scripts/sdd.py sync --check runs in CI; then The check fails and instructs the contributor to regenerate via sync.
  - Task `TASK-002` [`DONE`] (P0, `platform-lead`): Create hierarchical work tracking JSON files and JSON schemas · deps: TASK-001 · DoD✓
  - Task `TASK-004` [`DONE`] (P0, `platform-lead`): Author full 0-to-100 specs, security, testing, delivery, and SRE templates · deps: TASK-003 · DoD✓
  - Task `TASK-005` [`DONE`] (P0, `platform-lead`): Implement scripts/sdd.py CLI, Makefile, CI workflow, and unit tests · deps: TASK-002, TASK-003 · DoD✓
- **`US-003`** Architecture Decisions, Patterns, Principles & Tech Stack Registry — `DONE` · ACs `3/3` · Est `3`
  - AC `AC-003-01` [`PASS`]: Given docs/03-patterns-principles/; when An engineer reviews standards; then Core engineering principles, approved design patterns (when to use/avoid), and coding/API conventions are documented.
  - AC `AC-003-02` [`PASS`]: Given docs/04-adr/; when python3 scripts/sdd.py sync runs; then All ADR files are indexed automatically in docs/04-adr/README.md with ID, title, status, and date.
  - AC `AC-003-03` [`PASS`]: Given docs/05-tech-stack/tech_stack.json; when python3 scripts/sdd.py sync runs; then docs/05-tech-stack/TECH_STACK.md is generated showing status (approved/trial/hold/deprecated), pinned version, purpose, and ADR links.
  - Task `TASK-003` [`DONE`] (P0, `platform-lead`): Author governance, architecture, patterns, principles, ADRs, and tech registry · deps: TASK-001 · DoD✓
- **`US-013`** Enforceable Definition of Done (DoD) & Reusable SDD Workflows — `DONE` · ACs `3/3` · Est `5`
  - AC `AC-013-01` [`PASS`]: Given docs/00-governance/DEFINITION_OF_READY_DONE.md and dod_checklist.json; when An engineer checks DoD for any artifact level; then DoR/DoD criteria exist for Phase/Gate, Epic, Story, AC (incl. waivers), Task, Spec, ADR, Bugfix, PR, and Release with evidence rules.
  - AC `AC-013-02` [`PASS`]: Given docs/00-governance/workflows/; when An engineer or AI agent needs to perform any lifecycle task; then Executable step-by-step workflow playbooks cover project bootstrap, cross-agent handoff, discovery-to-architecture, feature delivery, bugfix/hotfix, ADR/spec-drift, release/rollback, and refactor/tech-debt.
  - AC `AC-013-03` [`PASS`]: Given scripts/sdd.py CLI; when dod, workflow, doctor, checkpoint, and validate commands execute; then Live DoD audits, workflow listing, environment health check, atomic handoff checkpoints, and strict completion invariants (dod_verified, waivers, no done-with-blockers, valid spec_refs) work and pass tests.
  - Task `TASK-016` [`DONE`] (P0, `platform-lead`): Upgrade DoR/DoD framework, dod_checklist.json, and complete SDD workflow playbooks · deps: TASK-005 · DoD✓
  - Task `TASK-017` [`DONE`] (P0, `platform-lead`): Extend scripts/sdd.py with dod, workflow, doctor, checkpoint, stricter validation, and tests · deps: TASK-016 · DoD✓
- **`US-014`** Pre-Development Planning, Detailed User Stories & Scenarios Layer — `DONE` · ACs `3/3` · Est `3`
  - AC `AC-014-01` [`PASS`]: Given docs/01-product/planning/; when An engineer starts pre-development planning; then Structured PLAN_TEMPLATE.md, USER_STORY_DETAIL_TEMPLATE.md, SCENARIO_TEMPLATE.md, and dedicated plans/, stories/, scenarios/ folders exist.
  - AC `AC-014-02` [`PASS`]: Given docs/00-governance/workflows/ and dod_checklist.json; when Planning or scenario review runs; then WF-09 playbook and plan/scenario DoD checklist levels exist and are discoverable via scripts/sdd.py.
  - AC `AC-014-03` [`PASS`]: Given scripts/sdd.py CLI; when new-plan, new-story-doc, new-scenario, sync, and validate run; then Planning artifacts scaffold cleanly, docs/01-product/planning/INDEX.md auto-generates with drift detection, and story detail_doc/scenario_refs validate cleanly.
  - Task `TASK-018` [`DONE`] (P0, `platform-lead`): Create pre-dev planning hub, PLAN/US/SCN templates, WF-09 workflow, and plan/scenario DoD · deps: TASK-017 · DoD✓
  - Task `TASK-019` [`DONE`] (P0, `platform-lead`): Add new-plan, new-story-doc, new-scenario, planning INDEX.md sync, ref validation, and tests · deps: TASK-018 · DoD✓
- **`US-015`** Complete SDD v1.0: Source/Spec Layout, Lifecycle CLI, Traceability, Hygiene & Domain Packs — `DONE` · ACs `3/3` · Est `8`
  - AC `AC-015-01` [`PASS`]: Given Repository layout; when Engineers add specs or application code; then Structured folders exist for specs (backend/frontend/shared/contracts) and source (src/backend, src/frontend, src/shared) with layering guides and auto-generated specs INDEX.md.
  - AC `AC-015-02` [`PASS`]: Given Production hygiene, governance, and optional domain packs; when A team prepares a real project; then Starter contracts, DECISIONS_QUEUE.md, FINOPS_AND_COST_GUARDRAILS.md, .editorconfig, .gitattributes, CODEOWNERS, CHANGELOG.md, .env.example, and 4 optional domain packs (ai-agent, web-saas, embedded-edge, data-ml) are ready.
  - AC `AC-015-03` [`PASS`]: Given scripts/sdd.py CLI; when context, trace, start, complete, block, init, validate --strict, and doctor run; then Bidirectional TRACEABILITY.md syncs, AI context packs work, task lifecycle enforces DoR/DoD & claiming, init configures new projects, anti-rot/secret warnings fire accurately, and all tests pass.
  - Task `TASK-020` [`DONE`] (P0, `platform-lead`): Add src/backend, src/frontend, src/shared and docs/06-specs-contracts/specs area folders with guides · deps: TASK-019 · DoD✓
  - Task `TASK-021` [`DONE`] (P0, `platform-lead`): Add hygiene files, DECISIONS_QUEUE, FinOps guide, starter contracts, and 4 optional domain packs · deps: TASK-020 · DoD✓
  - Task `TASK-022` [`DONE`] (P0, `platform-lead`): Extend sdd.py with context, trace, start, complete, block, init, specs INDEX, anti-rot/secret checks, and tests · deps: TASK-021 · DoD✓
- **`US-016`** Mandatory Per-Change Synchronization Loop Across Every Prompt — `DONE` · ACs `3/3` · Est `3`
  - AC `AC-016-01` [`PASS`]: Given AGENTS.md and tool-specific adapters; when Any AI agent receives a prompt that results in repository changes; then It is explicitly instructed to execute the Mandatory Per-Change Synchronization Loop and follow the Change-Type to Related-Files Impact Matrix before replying.
  - AC `AC-016-02` [`PASS`]: Given AGENT_PROTOCOL.md, WF-02, and DoD checklists; when A change is audited for completion; then Per-change synchronization of project info, tasks/plans/specs, handoff state, and auto-generated .md files is enforced as a DoD requirement.
  - AC `AC-016-03` [`PASS`]: Given scripts/sdd.py CLI; when python3 scripts/sdd.py impact runs (with git changes or explicit paths); then It deterministically maps changed files to every related .json and .md file that must be updated or reviewed, checks state/doc sync status, and passes unit tests.
  - Task `TASK-023` [`DONE`] (P0, `platform-lead`): Add Mandatory Per-Change Sync Loop and Impact Matrix to AGENTS.md, adapters, protocol, WF-02, and DoD · deps: TASK-022 · DoD✓
  - Task `TASK-024` [`DONE`] (P0, `platform-lead`): Add sdd.py impact command, Makefile target, README docs, TEST_MATRIX entry, and unit tests · deps: TASK-023 · DoD✓

### PH-02 (G0) — Discovery & Product Framing [`IN PROGRESS`]

#### EPIC-002 — Product Vision, PRD & Requirements Baseline (`IN PROGRESS`, `P0`)
- **`US-004`** Define Product Vision, Scope, Personas & Measurable KPIs — `IN PROGRESS` · ACs `0/2` · Est `3`
  - AC `AC-004-01` [`PENDING`]: Given Product discovery input from the project owner; when The PRD is completed; then Problem, target personas, MVP scope, explicit non-goals, and measurable KPIs are documented.
  - AC `AC-004-02` [`PENDING`]: Given Completed PRD draft; when Gate G0 review executes; then All major assumptions and open questions are either resolved or logged in RISK_REGISTER.md.
  - Task `TASK-006` [`TODO`] (P0, `project-owner`): Complete Product Discovery workshop and fill PRD (vision, personas, scope, KPIs) · deps: TASK-005 · blockers: BLK-001
- **`US-005`** Establish Functional & Non-Functional Requirements Baseline — `TODO` · ACs `0/2` · Est `3`
  - AC `AC-005-01` [`PENDING`]: Given Approved PRD scope; when Requirements are cataloged; then Every functional and non-functional requirement has a unique REQ-* ID, priority, rationale, and measurable verification target.
  - AC `AC-005-02` [`PENDING`]: Given Initial requirements catalog; when Discovery concludes; then Epics in work/epics.json link back to the relevant REQ-* IDs.
  - Task `TASK-007` [`TODO`] (P0, `tech-lead`): Catalog prioritized functional and non-functional REQ-* items · deps: TASK-006

### PH-03 (G1) — System Architecture & Decisions [`NOT STARTED`]

#### EPIC-003 — System Architecture, Patterns & ADRs (`NOT STARTED`, `P0`)
- **`US-006`** Finalize C4 Architecture, Failure Modes & Product ADRs — `TODO` · ACs `0/2` · Est `5`
  - AC `AC-006-01` [`PENDING`]: Given Approved REQ-* baseline; when Architecture docs are completed; then C4 context/container diagrams, sequence flows, and FMEA cover every core component and external dependency.
  - AC `AC-006-02` [`PENDING`]: Given Candidate stack options; when Gate G1 completes; then All chosen runtime/framework/DB/infra technologies are approved in tech_stack.json and backed by accepted ADRs.
  - Task `TASK-008` [`TODO`] (P0, `tech-lead`): Design C4 diagrams, data/control flows, and FMEA failure matrix · deps: TASK-007
  - Task `TASK-009` [`TODO`] (P0, `tech-lead`): Lock target tech stack in tech_stack.json and record product ADRs · deps: TASK-008

### PH-04 (G2) — Technical Specs & Contracts [`NOT STARTED`]

#### EPIC-004 — Feature Specs & Machine-Readable Contracts (`NOT STARTED`, `P0`)
- **`US-007`** Author Feature Specs, Data Models & API/Event Contracts — `TODO` · ACs `0/2` · Est `8`
  - AC `AC-007-01` [`PENDING`]: Given Must-have REQ-* entries; when Spec phase finishes; then Every Must-have requirement is covered by an approved SPEC-* defining edge cases, state transitions, and error handling.
  - AC `AC-007-02` [`PENDING`]: Given API, event, and DB contracts; when Automated contract linters run; then All schemas parse cleanly and define versioning and backward-compatibility guarantees.
  - Task `TASK-010` [`TODO`] (P0, `tech-lead`): Author MVP feature SPEC-* docs and machine-readable API/event/DB contracts · deps: TASK-009

### PH-05 (G3) — Security, Privacy & NFR Design [`NOT STARTED`]

#### EPIC-005 — Threat Model, Security & Compliance (`NOT STARTED`, `P0`)
- **`US-008`** Complete STRIDE Threat Model, AuthN/AuthZ & Privacy Controls — `TODO` · ACs `0/2` · Est `5`
  - AC `AC-008-01` [`PENDING`]: Given Finalized C4 trust boundaries; when STRIDE threat model is reviewed; then Every High/Critical threat has a concrete mitigation linked to a spec or task.
  - AC `AC-008-02` [`PENDING`]: Given Identified sensitive data flows; when Gate G3 completes; then Classification, encryption, retention, audit logging, and secret rotation rules are documented.
  - Task `TASK-011` [`TODO`] (P0, `security-lead`): Complete STRIDE threat model, AuthN/AuthZ matrix, and privacy review · deps: TASK-010

### PH-06 (G4) — Implementation Planning & Delivery Setup [`NOT STARTED`]

#### EPIC-006 — CI/CD, IaC & Delivery Pipeline (`NOT STARTED`, `P1`)
- **`US-009`** Set Up Reproducible CI/CD, IaC & Rollback Strategy — `TODO` · ACs `0/2` · Est `5`
  - AC `AC-009-01` [`PENDING`]: Given A pull request touching code or specs; when CI runs; then Lint, type checks, tests, dependency/security scans, and sdd.py validate execute automatically.
  - AC `AC-009-02` [`PENDING`]: Given A faulty release candidate; when Rollback procedure is invoked; then Service restores cleanly to the previous version using documented steps within target RTO.
  - Task `TASK-012` [`TODO`] (P1, `devops-lead`): Configure production CI/CD pipeline, IaC environments, and rollback workflow · deps: TASK-011

### PH-07 (G5) — Engineering Implementation [`NOT STARTED`]

#### EPIC-007 — Core System Implementation (`NOT STARTED`, `P0`)
- **`US-010`** Deliver MVP Vertical Slices Against Approved Specs — `TODO` · ACs `0/2` · Est `13`
  - AC `AC-010-01` [`PENDING`]: Given Approved MVP TASK-* backlog; when Implementation reaches Gate G5; then All MVP tasks are complete with passing unit and contract tests.
  - AC `AC-010-02` [`PENDING`]: Given Codebase diffs against baseline specs; when Spec-drift review runs; then Every behavioral deviation is either reverted or captured in updated specs and ADRs.
  - Task `TASK-013` [`TODO`] (P0, `engineering`): Decompose and implement MVP vertical slices with unit and contract tests · deps: TASK-010, TASK-011

### PH-08 (G6) — Verification & Quality Gates [`NOT STARTED`]

#### EPIC-008 — End-to-End Verification & Quality Gates (`NOT STARTED`, `P0`)
- **`US-011`** Pass End-to-End, Performance & Security Verification — `TODO` · ACs `0/2` · Est `8`
  - AC `AC-011-01` [`PENDING`]: Given MVP feature set deployed in staging; when Test matrix executes; then 100% of MVP AC-* checks pass or hold documented owner waivers.
  - AC `AC-011-02` [`PENDING`]: Given Release candidate build; when Performance and security gates run; then Latency/throughput meets SLO targets and zero Critical/High vulnerabilities remain open.
  - Task `TASK-014` [`TODO`] (P0, `qa-lead`): Execute integration, E2E, load, and security verification suites · deps: TASK-012, TASK-013

### PH-09 (G7) — Production Launch & SRE Operations [`NOT STARTED`]

#### EPIC-009 — Observability, Runbooks & Production Go-Live (`NOT STARTED`, `P0`)
- **`US-012`** Operationalize SLOs, Telemetry, Runbooks, DR & Launch — `TODO` · ACs `0/2` · Est `5`
  - AC `AC-012-01` [`PENDING`]: Given Production environment; when Synthetic smoke traffic runs; then Logs, metrics, traces, dashboards, and SLO alerts fire and route correctly.
  - AC `AC-012-02` [`PENDING`]: Given Pre-launch readiness review; when Gate G7 executes; then Runbooks and backup/restore drill succeed and PRODUCTION_READINESS_CHECKLIST.md is signed off.
  - Task `TASK-015` [`TODO`] (P0, `sre-lead`): Verify SLO telemetry, runbooks, DR restore drill, and complete Go-Live checklist · deps: TASK-014
