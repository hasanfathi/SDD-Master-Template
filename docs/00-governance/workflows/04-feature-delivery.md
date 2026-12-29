# WF-04: End-to-End Feature Delivery (`G2 → G5`)

- **Trigger:** Building any planned product feature, API, UI workflow, or subsystem slice.
- **Owner:** `tech-lead` / `engineering`

## Steps
1. **Confirm Story DoR:** Ensure `US-*` is linked to `EPIC-*` + `REQ-*`, has `Given/When/Then` `AC-*` items, and is sized for 1–5 vertical-slice tasks.
2. **Author & Approve Spec (`G2`):**
   ```bash
   python3 scripts/sdd.py new-spec "<Feature Title>"
   ```
   Fill contracts (OpenAPI/AsyncAPI/Proto/DB migrations), edge cases, failure modes, error taxonomy codes, NFRs, observability, rollout/rollback, and test map. Review against `python3 scripts/sdd.py dod spec`.
3. **Security Quick-Check (`G3`):** Update `docs/07-security-compliance/THREAT_MODEL_STRIDE.md` if the feature adds a new endpoint, role, external call, or sensitive data flow.
4. **Slice into Atomic Tasks (`G4`):** Create/update `TASK-*` items in `work/tasks.json` covering every `AC-*`, with explicit `depends_on`, `spec_refs`, and `adr_refs`.
5. **Create Feature Branch:** `feat/TASK-XXX-<short-slug>` (per `BRANCHING_AND_RELEASE.md`).
6. **Implement Slice Vertically:**
   - Follow layering rules in `docs/03-patterns-principles/CODING_AND_API_STANDARDS.md`.
   - Use only `approved` technologies from `tech_stack.json`.
   - Write automated tests (unit + contract + integration as applicable) covering happy, boundary, and error paths.
   - If you hit a spec mismatch → **stop** and run [WF-06](06-architecture-change-and-adr.md).
7. **Verify & Audit Task DoD (`G5`):**
   - Run test/lint/type/security suite.
   - Update `AC-*` statuses in `work/stories.json` and `TEST_MATRIX.md`.
   - Set `TASK-*` `status: "done"` and `dod_verified: true`.
   - Audit:
     ```bash
     python3 scripts/sdd.py dod task TASK-XXX
     make verify
     ```
8. **Open PR & Hand Off:** Use `.github/PULL_REQUEST_TEMPLATE.md` and run `checkpoint`.

## Exit Gate / DoD
- [ ] Every task passes `python3 scripts/sdd.py dod task <ID>`.
- [ ] Parent story passes `python3 scripts/sdd.py dod story <ID>` once all ACs are `pass`/`waived`.
- [ ] Zero unresolved spec drift or unapproved dependencies.
