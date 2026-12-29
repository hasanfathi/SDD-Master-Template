# SCN-NNNN: Behavioral Scenario Title

- **ID:** `SCN-NNNN`
- **Status:** `draft` <!-- draft | approved | automated | verified | deprecated -->
- **Story:** `US-NNN`
- **Type:** `happy_path` <!-- happy_path | alternate_path | edge_case | failure_recovery | security_abuse | concurrency | performance -->
- **Priority:** `P0` <!-- P0 | P1 | P2 | P3 -->
- **Last Updated:** `YYYY-MM-DD`
- **Traces To:** `AC-*`, `REQ-*`, `SPEC-*`, `TEST-*`

## 1. Scenario Goal
One clear sentence stating what behavior, invariant, or failure mode this scenario proves.

## 2. Actors & Initial System State (Fixtures)
- **Actor / Role:** ...
- **Initial Data / State:** ...
- **Feature Flags / Config:** ...
- **External Dependencies / Mocks:** ...

## 3. Gherkin Flow Specification
```gherkin
Feature: <Feature Name>

  Scenario: <Scenario Title>
    Given <initial system state>
    And <additional precondition>
    When <actor performs action>
    And <optional follow-up event>
    Then <observable outcome>
    And <invariant / side effect check>
```

## 4. Input & Example Variations (Data Table)
| Case | Input / Trigger | Expected Result | Notes |
| :--- | :--- | :--- | :--- |
| Valid baseline | TBD | Succeeds as specified | Happy path |
| Boundary value | TBD | Handled cleanly within limits | Min/max/empty |
| Invalid input | TBD | Rejected with `INVALID_ARGUMENT` | No partial write |
| Unauthorized / Abuse | TBD | Rejected with `FORBIDDEN` / `UNAUTHENTICATED` | Audited |

## 5. Expected Side Effects & Observability
- **Data / State Changes:** ...
- **Events / Messages Emitted:** ...
- **Logs / Metrics / Audit Trail:** ...
- **External Calls Made (and NOT made):** ...

## 6. Failure, Retry & Recovery Behavior
- What happens if this step times out, runs twice (idempotency), or fails mid-way?
- Expected cleanup / compensating action / postcondition.

## 7. Automation Plan
- **Target Layer:** `unit | contract | integration | e2e | load | security`
- **Planned Test Path:** `tests/...`
- **Deterministic / Seed Notes:** Clock, IDs, fake providers, teardown.
