# Summary
<!-- What changed and why? -->

## Traceability
- **Phase / Gate:** `PH-__` / `G__`
- **Epic / Story:** `EPIC-___` / `US-___`
- **Acceptance Criteria:** `AC-___-__`
- **Task:** `TASK-___`
- **Spec / ADR:** `SPEC-____` / `ADR-____`

## Checklist (DoD — `python3 scripts/sdd.py dod pr`)
- [ ] Workflow followed: `WF-__` (from `docs/00-governance/workflows/README.md`)
- [ ] Matches linked `SPEC-*`, accepted `ADR-*`, and `docs/03-patterns-principles/`
- [ ] No unapproved dependencies outside `docs/05-tech-stack/tech_stack.json`
- [ ] Tests added/updated covering happy path, edge cases, and failure paths
- [ ] Security impact reviewed (AuthN/AuthZ, input validation, no secrets/PII in logs)
- [ ] Observability & rollback/migration safety considered
- [ ] Task DoD audited (`dod_verified: true` in `work/tasks.json`, waivers documented with reason + approver)
- [ ] Handoff state checkpointed (`python3 scripts/sdd.py checkpoint ...`) and `make verify` passes
