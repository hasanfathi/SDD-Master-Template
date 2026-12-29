# Lifecycle Gates (`BOOT`, `G0`–`G7`)

A phase **cannot** transition to `done` until all exit criteria for its gate are satisfied and verified.

| Gate | Phase | Primary Question | Mandatory Exit Evidence |
| :--- | :--- | :--- | :--- |
| **`BOOT`** | `PH-01` SDD Foundation | Is the repo ready for any agent to work reliably? | `AGENTS.md` + adapters, valid `work/*.json`, green `scripts/sdd.py validate` and tests |
| **`G0`** | `PH-02` Discovery & Framing | Are we solving the right problem with clear scope? | Completed PRD, explicit non-goals, KPIs, prioritized `REQ-*`, `RISK_REGISTER.md` |
| **`G1`** | `PH-03` Architecture & Decisions | Is the system sound, maintainable, and bounded? | C4 Context/Container, data/control flows, FMEA, accepted ADRs, approved `tech_stack.json` |
| **`G2`** | `PH-04` Specs & Contracts | Can teams/agents build without guessing? | Approved `SPEC-*` for every Must-have `REQ-*`, validated API/event/DB contracts, error taxonomy |
| **`G3`** | `PH-05` Security & NFR Design | Are security, privacy, and reliability designed in? | STRIDE threat model with mitigations, AuthN/AuthZ, secrets/PII rules, SLO budgets |
| **`G4`** | `PH-06` Planning & Delivery | Are work slices and pipelines ready for execution? | Atomic `TASK-*` linked to `AC-*`/`TEST-*`, CI gates live, environments & rollback plan ready |
| **`G5`** | `PH-07` Implementation | Does code match specs cleanly? | All MVP `TASK-*` done, unit & contract tests green, zero unresolved spec drift |
| **`G6`** | `PH-08` Verification | Is quality proven with evidence? | 100% MVP `AC-*` passed/waived, integration/E2E/load/security gates green, zero Crit/High bugs |
| **`G7`** | `PH-09` Production & SRE | Can we run, detect, and recover safely? | Signed-off `PRODUCTION_READINESS_CHECKLIST.md`, live telemetry/alerts, tested runbooks & DR |

## Gate Change Control
- Minor clarifications inside a phase: update doc + commit referencing `TASK-*`.
- Breaking contract change after `G2` or architectural shift after `G1`: requires a new `ADR-*`, updated `SPEC-*`, impact check on downstream `TASK-*` / `TEST-*`, and re-validation via `python3 scripts/sdd.py validate`.
