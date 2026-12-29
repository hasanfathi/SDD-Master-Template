# US-NNN: Detailed User Story Title

- **ID:** `US-NNN`
- **Status:** `draft` <!-- draft | ready | in_progress | done | deprecated -->
- **Owner:** `<role/name>`
- **Last Updated:** `YYYY-MM-DD`
- **Epic / Plan / Req:** `EPIC-___`, `PLAN-NNNN`, `REQ-*`
- **Linked Scenarios:** `SCN-*`
- **Linked Specs / ADRs:** `SPEC-*`, `ADR-*`

## 1. Story Statement & Context
> As a **<persona>**, I want **<capability>**, so that **<measurable outcome>**.

- **Why Now / Business Value:**
- **Trigger:** What starts this user journey?
- **Frequency & Scale:** Expected usage pattern.

## 2. Preconditions & Postconditions
- **Preconditions:** Required user state, permissions, configuration, or existing data.
- **Postconditions (Success):** Guaranteed system/data state after completion.
- **Postconditions (Failure):** What must remain unchanged (atomicity / rollback)?

## 3. Detailed User Journey / Flow
```mermaid
flowchart TD
  Start["User Trigger"] --> Step1["Step 1: Action / Input"]
  Step1 --> Check{"Valid & Authorized?"}
  Check -->|"Yes"| Step2["Step 2: Execute & Persist"]
  Check -->|"No"| Err["Clear Error Response + Log"]
  Step2 --> Done["Success State + Feedback"]
```

1. Step 1 — ...
2. Step 2 — ...
3. Step 3 — ...

## 4. Interaction / UX / API States
| State | Expected Behavior / Output |
| :--- | :--- |
| **Empty / Initial** | TBD |
| **Loading / Pending** | TBD |
| **Success** | TBD |
| **Partial / Degraded** | TBD |
| **Validation Error** | TBD |
| **Unauthorized / Forbidden** | TBD |
| **System / Timeout Error** | Safe message + `trace_id`, retry guidance |

## 5. Business Rules & Invariants
- **`BR-01`:** ...
- **`BR-02`:** ...

## 6. Acceptance Criteria (`AC-*`) ↔ Scenarios (`SCN-*`)
| AC ID | Summary (`Given / When / Then`) | Linked Scenarios | Verification Target |
| :--- | :--- | :--- | :--- |
| `AC-___-01` | Given ..., when ..., then ... | `SCN-____` | `unit` / `integration` / `e2e` |

## 7. Edge Cases, Concurrency & Failure Considerations
- Duplicate / retried submissions (idempotency)
- Concurrent updates / race conditions
- Max payload / boundary values / empty or unicode inputs
- External dependency timeout or rate limit

## 8. Security, Privacy & Audit Notes
- Required role/permission (`AuthZ` object-level check)
- Sensitive / PII fields involved (masking, encryption, retention)
- Audit events emitted

## 9. Out of Scope & Open Questions
- **Out of Scope:** ...
- **Open Questions:** ...

## 10. Planned Vertical Slices (`TASK-*`)
- `TASK-___`: ...

## 11. Definition of Ready (Before Coding)
- [ ] Preconditions, business rules, and all interaction states defined.
- [ ] Critical `SCN-*` scenarios written (happy path + key edge/failure cases).
- [ ] Security/permission and data constraints reviewed.
- [ ] Linked to `work/stories.json` (`detail_doc` and `scenario_refs`).
