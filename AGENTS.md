# AGENTS.md — Canonical AI Agent Operating Contract

This file is the **single source of truth** for every AI coding agent working in this repository (Claude Code, Antigravity, GitHub Copilot, Cursor, Codex, OpenCode, or any human contributor).

Tool-specific files (`CLAUDE.md`, `.github/copilot-instructions.md`, `.cursor/rules/sdd.mdc`) are thin pointers back here. Never duplicate rules into tool-specific files.

---

## 1. Mandatory Session Start Protocol (ALWAYS RUN FIRST)

Before reading random files or making edits, execute:

```bash
python3 scripts/sdd.py resume
```

Then read:
1. `state/HANDOFF.md` — exact stopping point from the previous session.
2. `state/project_state.json` — active phase, gate, task, blockers, next actions.
3. Only the linked docs for your active task (`SPEC-*`, `ADR-*`, `US-*`, `AC-*`, `TEST-*`).

Do **not** ask the user to re-explain repository status if it is already captured in `state/`.

## 2. Core Rules (Non-Negotiable)

1. **Spec-First:** No production code changes without an approved or active `SPEC-*` and linked `TASK-*` covering concrete `AC-*` items.
2. **Traceability:** Every commit, PR, and task must reference its IDs (`PH-*`, `EPIC-*`, `US-*`, `AC-*`, `TASK-*`, `SPEC-*`, `ADR-*`, `TEST-*`).
3. **Architecture & Pattern Fidelity:** Follow `docs/03-patterns-principles/` and accepted ADRs in `docs/04-adr/`. To deviate, propose a new ADR first.
4. **Approved Tech Stack Only:** Do not introduce any dependency, framework, database, or cloud service not listed as `approved` (or explicitly approved `trial`) in `docs/05-tech-stack/tech_stack.json`. See `docs/05-tech-stack/DEPENDENCY_POLICY.md`.
5. **Single Source of Truth:** Edit canonical JSON files (`work/*.json`, `state/project_state.json`, `docs/05-tech-stack/tech_stack.json`), **never** hand-edit auto-generated files (`STATUS.md`, `TRACEABILITY.md`, `docs/05-tech-stack/TECH_STACK.md`, `docs/04-adr/README.md`, `docs/01-product/planning/INDEX.md`, `docs/06-specs-contracts/INDEX.md`). Run `python3 scripts/sdd.py sync` instead.
6. **Honest Status Transitions:**
   - Do not mark a `TASK-*` as `done` until its verification checks pass.
   - Do not mark a `US-*` (User Story) as `done` while any of its `AC-*` is not `pass` or `waived`.
   - Do not mark a `PH-*` (Phase) as `done` until all its exit criteria and linked epics are satisfied.
7. **Minimal, Focused Diffs:** Keep edits scoped to the active task. Never silently refactor unrelated modules or overwrite user intent.
8. **Security & Secrets:** Never commit secrets, tokens, keys, or PII. Apply controls in `docs/07-security-compliance/`.

## 3. Canonical Repository Map

| Area | Path | Purpose |
| :--- | :--- | :--- |
| Live Resume State | `state/` | `project_state.json`, `HANDOFF.md`, `SESSION_LOG.md` |
| Work Tracking | `work/` | `phases.json`, `epics.json`, `stories.json`, `tasks.json` |
| Rollup Dashboard | `STATUS.md` | Auto-generated progress for every Phase → Epic → Story → AC → Task |
| Governance | `docs/00-governance/` | SDD lifecycle, Gates G0–G7, strict DoR/DoD (`dod_checklist.json`), Agent Protocol, Workflows (`workflows/`) |
| Product | `docs/01-product/` | PRD, Requirements (`REQ-*`), Risk Register, Pre-Dev Planning (`planning/`: `PLAN-*`, detailed `US-*`, `SCN-*`) |
| Architecture | `docs/02-architecture/` | C4 diagrams, data/control flows, failure modes (FMEA) |
| Patterns & Principles | `docs/03-patterns-principles/` | Principles, patterns catalog, coding & API standards |
| Decisions | `docs/04-adr/` | Immutable Architecture Decision Records (MADR) |
| Tech Stack | `docs/05-tech-stack/` | `tech_stack.json`, auto-generated `TECH_STACK.md`, dependency policy |
| Specs & Contracts | `docs/06-specs-contracts/` | `specs/` (`backend`, `frontend`, `shared`, `api`, `db`), `contracts/`, error taxonomy, auto-generated `INDEX.md` |
| Source Code | `src/` | `backend/` (Clean/Hexagonal), `frontend/` (feature-sliced), `shared/` (contracts/DTOs) |
| Domain Packs | `docs/packs/` | Opt-in add-ons: `ai-agent`, `web-saas`, `embedded-edge`, `data-ml` |
| Traceability | `TRACEABILITY.md` | Auto-generated bidirectional coverage & orphan report |
| Security & Compliance | `docs/07-security-compliance/` | STRIDE threat model, AuthN/Z, secrets, privacy |
| Testing & Quality | `docs/08-testing-quality/` | Test strategy, `TEST-*` matrix |
| Delivery & CI/CD | `docs/09-delivery-cicd/` | Branching, release, CI/CD, IaC, environments |
| Operations & SRE | `docs/10-operations-sre/` | SLOs, OTel observability, runbooks (`RB-*`), DR, Go-Live checklist |
| Tooling | `scripts/sdd.py` | Zero-dependency CLI (`resume`, `status`, `next`, `context`, `trace`, `start`, `complete`, `block`, `init`, `dod`, `workflow`, `doctor`, `checkpoint`, `validate`, `sync`, `new-*`) |

## 3.5. Workflows & Definition of Done (DoD)
- Always route work through the matching playbook in [`docs/00-governance/workflows/README.md`](docs/00-governance/workflows/README.md) (`python3 scripts/sdd.py workflow`).
- Before marking **any** `TASK-*`, `US-*`, `EPIC-*`, `PH-*`, `SPEC-*`, `ADR-*`, bugfix, PR, or release as done/approved, audit against [`docs/00-governance/DEFINITION_OF_READY_DONE.md`](docs/00-governance/DEFINITION_OF_READY_DONE.md) (`python3 scripts/sdd.py dod <level> [ID]`).
- For `TASK-*` items, `"status": "done"` requires `"dod_verified": true`, zero open blockers, all `depends_on` tasks done, and valid `spec_refs` / `adr_refs`.
- Waived `AC-*` items require explicit `"waiver_reason"` and `"waived_by"`.

## 4. Mandatory Session End / Handoff Protocol

Before ending your turn when meaningful work was performed (or switching agents/machines):

1. Audit DoD (`python3 scripts/sdd.py dod task <ID>`) and update task/AC/story statuses in `work/*.json` honestly.
2. Update `state/HANDOFF.md` so the next agent can resume in under 30 seconds with zero guesswork.
3. Run atomic checkpoint & full verification:
   ```bash
   python3 scripts/sdd.py checkpoint --agent "<agent-name>" --summary "<concise summary>"
   make verify
   ```

Detailed protocol: [docs/00-governance/AGENT_PROTOCOL.md](docs/00-governance/AGENT_PROTOCOL.md).
