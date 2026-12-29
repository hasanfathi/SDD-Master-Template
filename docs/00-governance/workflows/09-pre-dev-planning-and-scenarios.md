# WF-09: Pre-Development Planning, Detailed User Stories & Scenarios

- **Trigger:** After `WF-03` (`G0` / `G1`) requirements & architecture exist — **before** breaking into implementation code (`WF-04`).
- **Owner:** `project-owner` + `tech-lead`
- **Directory:** `docs/01-product/planning/`

## Steps
1. **Create the Delivery / Feature Plan (`PLAN-*`):**
   ```bash
   python3 scripts/sdd.py new-plan "<Milestone or Feature Area>"
   ```
   Define objective, included vs. deferred scope, milestone sequence (Mermaid), dependencies, risks, rollback, and open questions. Review against `python3 scripts/sdd.py dod plan`.
2. **Create Detailed User Story Dossiers (`US-*`):**
   For each non-trivial `US-*` in `work/stories.json`:
   ```bash
   python3 scripts/sdd.py new-story-doc US-004 "<Story Title>"
   ```
   Fill preconditions/postconditions, step-by-step journey, UX/API states (empty/loading/success/error/unauthorized), business rules (`BR-*`), edge cases, security/PII notes, and DoR sign-off.
3. **Write End-to-End Behavioral Scenarios (`SCN-*`):**
   Cover at minimum **1 happy path**, plus critical **alternate**, **edge_case**, **failure_recovery**, and **security_abuse** scenarios:
   ```bash
   python3 scripts/sdd.py new-scenario "<Scenario Title>" --story US-004
   ```
   Fill Gherkin steps, input variations table, side effects (DB/events/logs/metrics), recovery/idempotency rules, and automation layer. Review against `python3 scripts/sdd.py dod scenario`.
4. **Link Back to `work/stories.json`:**
   Set `"detail_doc"` (relative path to `docs/01-product/planning/stories/US-*.md`) and `"scenario_refs"` (e.g., `["SCN-0001", "SCN-0002"]`) on the matching story entry.
5. **Sync & Validate Planning Index:**
   ```bash
   python3 scripts/sdd.py sync && python3 scripts/sdd.py validate
   ```
   This automatically refreshes `docs/01-product/planning/INDEX.md` and verifies every reference resolves.
6. **Hand Off to `WF-04` (Feature Delivery):** Translate finalized plans, story dossiers, and scenarios into `SPEC-*` contracts and atomic `TASK-*` slices.

## Exit Gate / DoD
- [ ] `PLAN-*` passes `python3 scripts/sdd.py dod plan`.
- [ ] Every non-trivial MVP `US-*` has a `detail_doc` and covers happy + key edge/failure `SCN-*` scenarios.
- [ ] `docs/01-product/planning/INDEX.md` is synced and `make verify` passes.
