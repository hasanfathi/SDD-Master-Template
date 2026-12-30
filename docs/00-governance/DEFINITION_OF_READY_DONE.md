# Definition of Ready (DoR) & Definition of Done (DoD)

Nothing moves to **`in_progress`** without passing its **Definition of Ready (DoR)**.  
Nothing moves to **`done`** / **`approved`** / **`released`** without passing its **Definition of Done (DoD)** with concrete evidence.

Canonical machine-readable checklists live in [`dod_checklist.json`](dod_checklist.json) and can be audited anytime with:

```bash
python3 scripts/sdd.py dod <level> [ID]
# levels: phase | epic | story | ac | task | spec | adr | bugfix | pr | release | plan | scenario
```

---

## 1. Phase / Gate (`PH-*` / `BOOT`, `G0`–`G7`)
### DoR (Before entering a phase)
- [ ] Preceding gate is `done` (or explicit parallel-work exception logged with owner + risk).
- [ ] Phase owner assigned and required inputs exist in repo.

### DoD (Before marking phase `done`)
- [ ] Every child `EPIC-*` is `done` or `cancelled`. *(Auto-enforced by `sdd.py validate`)*
- [ ] Every exit criterion in `work/phases.json` has verifiable repo evidence.
- [ ] Open blockers belonging to this phase are resolved or moved explicitly with rationale.
- [ ] `state/HANDOFF.md`, `state/project_state.json`, and `STATUS.md` are synced and green.

---

## 2. Epic (`EPIC-*`)
### DoR
- [ ] Linked to a valid `PH-*` with clear priority (`P0`–`P3`) and owner.
- [ ] Business/engineering outcome and scope boundary summarized.
- [ ] Linked to `REQ-*` IDs (for product phases `PH-02`+).

### DoD
- [ ] Every child `US-*` is `done` or `cancelled`. *(Auto-enforced by `sdd.py validate`)*
- [ ] Linked `REQ-*` statuses updated accurately in `docs/01-product/REQUIREMENTS.md`.
- [ ] Cross-cutting docs (architecture, ADRs, runbooks) reflect the completed capability.

---

## 3. User Story (`US-*`)
### DoR
- [ ] Linked to a valid `EPIC-*` and traceable to `REQ-*` (for product stories).
- [ ] Written as **As a / I want / So that**.
- [ ] Contains ≥1 testable `AC-*` in `Given / When / Then` format. *(Auto-enforced)*
- [ ] Linked to relevant `SPEC-*` and accepted `ADR-*` documents.
- [ ] Dependencies and blockers explicitly identified; sized for 1–5 vertical-slice tasks.

### DoD
- [ ] 100% of `AC-*` are `pass` or validly `waived`. *(Auto-enforced by `sdd.py validate`)*
- [ ] Every child `TASK-*` is `done` or `cancelled`.
- [ ] Test references recorded in `TEST_MATRIX.md` / `test_ref` where automated tests apply.
- [ ] Behavior verified against linked `SPEC-*` with zero undocumented drift.

---

## 4. Acceptance Criterion (`AC-*`)
### DoD
- **`pass`**: Verified by an automated test (preferred) or documented reproducible manual verification.
- **`waived`**: Permitted **only** with non-empty `waiver_reason` and `waived_by` recorded on the AC JSON object. *(Auto-enforced by `sdd.py validate`)*
- **`fail` / `pending` / `in_progress`**: Blocks closing the parent `US-*`.

---

## 5. Task (`TASK-*`)
### DoR
- [ ] Linked to a valid `US-*` and specific `AC-*` subset.
- [ ] All `depends_on` tasks are `done` and `blockers` is empty.
- [ ] Linked `SPEC-*` / `ADR-*` paths exist on disk. *(Auto-enforced)*
- [ ] Owner assigned; scope small enough for one focused PR/session.

### DoD (Hard Gate)
- [ ] Implementation follows linked `SPEC-*`, accepted `ADR-*`, and `docs/03-patterns-principles/`.
- [ ] Uses **only** `approved` technologies from `docs/05-tech-stack/tech_stack.json` (no stealth dependencies).
- [ ] Automated tests added/updated for happy path, boundary cases, and failure paths.
- [ ] Error handling maps to `ERROR_TAXONOMY.md`; no swallowed errors or leaked internals.
- [ ] Security checked: inputs validated at boundary, AuthZ enforced, zero secrets/PII in code or logs.
- [ ] Structured logs/metrics/traces updated if runtime behavior changed.
- [ ] Relevant `AC-*` statuses updated honestly.
- [ ] `dod_verified: true`, `blockers: []`, all `depends_on` are `done`, and `updated_at` refreshed. *(Auto-enforced by `sdd.py validate`)*
- [ ] Per-change sync loop completed (`sdd.py impact` checked, related `.md`/plans/specs and `state/` updated via `checkpoint`).
- [ ] `python3 scripts/sdd.py sync && python3 scripts/sdd.py validate` and test suite pass.

---

## 6. Technical Specification (`SPEC-*`)
### DoD (Before setting `Status: approved`)
- [ ] Traces to `REQ-*`, `EPIC-*`, `US-*`, `AC-*`, and relevant `ADR-*`.
- [ ] Goal and explicit Non-Goals written.
- [ ] Happy path, boundary cases, and failure cases specified.
- [ ] Contracts (API/event/DB/schema), error codes, timeouts, and idempotency defined.
- [ ] NFRs (latency, throughput, degradation, security/privacy) and observability specified.
- [ ] Rollout, migration (expand-and-contract), and rollback steps defined.
- [ ] Verification plan maps every `AC-*` to a test layer.

---

## 7. Architecture Decision Record (`ADR-*`)
### DoD (Before setting `Status: accepted`)
- [ ] Follows `ADR_TEMPLATE.md` with unique ID, date, status, and owner.
- [ ] Context and decision drivers clearly explain *why* this decision matters.
- [ ] At least **two realistic options** compared with explicit pros/cons (plus do-nothing when relevant).
- [ ] Decision states the chosen option unambiguously with positive and negative tradeoffs.
- [ ] `docs/05-tech-stack/tech_stack.json` and `docs/04-adr/README.md` synced (if tech changed).
- [ ] Superseded ADRs marked `superseded by ADR-XXXX` rather than deleted.

---

## 8. Bugfix / Hotfix
### DoD
- [ ] Root cause identified and documented (not just symptom patched).
- [ ] Reproducing regression test fails before the fix and passes after.
- [ ] Minimal, surgical diff scoped to the defect.
- [ ] Impacted specs/contracts/runbooks updated if behavior or mitigation changed.
- [ ] SEV-1 / SEV-2 production incidents include a blameless postmortem and preventive `TASK-*`.

---

## 9. Pull Request (PR)
### DoD
- [ ] References `PH-*`, `EPIC-*`, `US-*`, `AC-*`, `TASK-*`, and `SPEC-*` / `ADR-*`.
- [ ] CI green: lint, types, tests, security/secret scans, `sdd.py validate`, `sdd.py sync --check`.
- [ ] Diff reviewed for readability, minimalism, pattern fidelity, and spec drift.
- [ ] Migration/rollback impact documented.
- [ ] Per-change sync loop completed (`sdd.py impact`, related `.md` files, `work/*.json`, `state/HANDOFF.md`, `state/project_state.json`, `state/SESSION_LOG.md`, and `checkpoint`).

---

## 10. Release / Production Go-Live (`G7`)
### DoD
- [ ] Gate `G6` verification matrix green; zero open Critical/High defects or CVEs.
- [ ] Feature flags / canary rollout and **tested rollback** verified.
- [ ] OTel logs, metrics, traces, dashboards, and symptom-based alerts live and routed.
- [ ] `RB-*` runbooks linked to paging alerts; backup **restore drill** succeeded.
- [ ] `docs/10-operations-sre/PRODUCTION_READINESS_CHECKLIST.md` 100% signed off.
- [ ] Post-launch review scheduled and error budget tracking active.

---

## 11. Pre-Development Delivery Plan (`PLAN-*`)
### DoD (Before starting implementation)
- [ ] Objective, included scope (`US-*` / `SCN-*`), and explicitly deferred scope documented.
- [ ] Milestones sequenced with dependencies, target exit evidence, risks, and rollback plan.
- [ ] Open questions and assumptions assigned owners and due milestones.
- [ ] Linked `US-*` dossiers and critical `SCN-*` scenarios drafted; `INDEX.md` synced cleanly.

---

## 12. Behavioral Scenario (`SCN-*`)
### DoD (Before `approved` / test automation)
- [ ] Linked to valid `US-*`, `AC-*`, and explicit scenario type (`happy_path`, `alternate_path`, `edge_case`, `failure_recovery`, `security_abuse`, `concurrency`, `performance`).
- [ ] Actors, fixtures, preconditions, and Gherkin flow unambiguous.
- [ ] Data/examples table covers valid, boundary, invalid, and unauthorized/abuse inputs.
- [ ] Expected side effects (DB, events, logs, metrics), recovery/idempotency, and automation layer specified.

---

## Waiver Policy (No Silent Shortcuts)
If a DoD item cannot be met immediately:
1. Never falsify a status (`pass`/`done`).
2. Record an explicit waiver with **who approved**, **concrete reason**, **risk accepted**, and **follow-up `TASK-*` / expiry date**.
3. For `AC-*` items, set `"status": "waived"`, `"waiver_reason": "..."`, and `"waived_by": "..."` in `work/stories.json` (`scripts/sdd.py validate` enforces these fields).
