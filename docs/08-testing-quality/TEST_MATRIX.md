# Test Traceability Matrix (`TEST-*` → `AC-*`)

Keep this matrix updated as tests are added in `PH-06`–`PH-08`.

| Test ID | Story / AC | Spec Ref | Layer | Verification Target | Path / Suite | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `TEST-001` | `US-001` / `AC-001-01..03` | `AGENT_PROTOCOL.md` | Unit | `sdd.py resume` output & adapter presence | `tests/test_sdd.py` | `pass` |
| `TEST-002` | `US-002` / `AC-002-01..03` | `LIFECYCLE_GATES.md` | Unit | `sdd.py validate`, `sync`, and `--check` drift detection | `tests/test_sdd.py` | `pass` |
| `TEST-003` | `US-003` / `AC-003-02..03` | `DEPENDENCY_POLICY.md` | Unit | ADR index & `TECH_STACK.md` generation | `tests/test_sdd.py` | `pass` |
| `TEST-004` | `US-013` / `AC-013-01..03` | `DEFINITION_OF_READY_DONE.md`, `workflows/README.md` | Unit | DoD checklist audit, waivers, `dod_verified`, `spec_refs`, `workflow`, `doctor`, `checkpoint` | `tests/test_sdd.py` | `pass` |
| `TEST-005` | `US-014` / `AC-014-01..03` | `planning/README.md`, `09-pre-dev-planning-and-scenarios.md` | Unit | `new-plan`, `new-story-doc`, `new-scenario`, `planning/INDEX.md` sync & drift, `detail_doc`/`scenario_refs` validation | `tests/test_sdd.py` | `pass` |
| `TEST-006` | `US-015` / `AC-015-01..03` | `src/README.md`, `docs/06-specs-contracts/README.md`, `docs/packs/README.md` | Unit | `new-spec --area`, specs `INDEX.md`, `TRACEABILITY.md`/`trace`, `context`, `start`/`complete`/`block`, `init`, anti-rot/secret warnings | `tests/test_sdd.py` | `pass` |
| `TEST-007` | `US-016` / `AC-016-01..03` | `AGENTS.md`, `AGENT_PROTOCOL.md` | Unit | Mandatory per-change sync rules, `sdd.py impact` mapping & sync checklist, `DOD-TK-10`/`DOD-PR-06` | `tests/test_sdd.py` | `pass` |
| `TEST-008` | `US-004`..`US-012` | Product `SPEC-*` | TBD | Populate during Phase 6 (`G4`) | `tests/` | `planned` |
