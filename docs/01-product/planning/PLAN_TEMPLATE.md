# PLAN-NNNN: Pre-Development Delivery / Feature Plan Title

- **ID:** `PLAN-NNNN`
- **Status:** `draft` <!-- draft | in_review | approved | in_progress | completed | superseded -->
- **Owner:** `<role/name>`
- **Last Updated:** `YYYY-MM-DD`
- **Target Phase / Gate:** `PH-__` / `G__`
- **Traces To:** `REQ-*`, `EPIC-*`, `US-*`, `SCN-*`

## 1. Objective & Outcome
What concrete user or system outcome must this plan achieve, and how will we measure success?

## 2. Scope Boundaries
### Included Scope
- `EPIC-*` / `US-*` / `SCN-*` included in this plan.

### Explicitly Deferred / Out of Scope
- Items consciously pushed to a later milestone (and why).

## 3. Milestone Breakdown & Sequencing
```mermaid
flowchart LR
  M1["M1: Foundation & Contracts"] --> M2["M2: Core Scenarios"]
  M2 --> M3["M3: Edge Cases & Hardening"]
  M3 --> M4["M4: Verification & Rollout"]
```

| Milestone | Goal | Included Stories / Scenarios | Key Dependencies | Target Exit Evidence |
| :--- | :--- | :--- | :--- | :--- |
| `M1` | TBD | `US-*` | None | `SPEC-*` approved, contracts green |
| `M2` | TBD | `US-*`, `SCN-*` | `M1` | Happy-path tests passing |
| `M3` | TBD | `SCN-*` (edge/failure) | `M2` | Edge/failure/security tests passing |
| `M4` | TBD | All | `M3` | Gate DoD signed off |

## 4. Technical Approach & Key Assumptions
- High-level implementation approach (link relevant `SPEC-*` and `ADR-*`).
- Critical assumptions that, if wrong, require replanning.

## 5. Dependencies & External Readiness
| Dependency | Type (Internal / External / Data / Infra) | Owner | Needed By | Status |
| :--- | :--- | :--- | :--- | :--- |
| TBD | TBD | TBD | `M1` | `open` |

## 6. Risks, Contingency & Rollback
| Risk | Likelihood / Impact | Contingency / Mitigation | Rollback Plan |
| :--- | :--- | :--- | :--- |
| TBD | M / M | TBD | Feature flag / revert |

## 7. Open Questions & Decisions Required
| ID | Question | Owner | Due Milestone | Decision |
| :--- | :--- | :--- | :--- | :--- |
| `PQ-001` | TBD | TBD | `M1` | Open |

## 8. Go / No-Go Exit Criteria (Before Starting Development)
- [ ] All included `US-*` have completed dossiers (where non-trivial) and `AC-*` items.
- [ ] All critical `happy_path`, `edge_case`, and `failure_recovery` `SCN-*` scenarios are written.
- [ ] Major architectural forks resolved in `docs/04-adr/` and tech stack locked.
- [ ] Risks, dependencies, and open questions assigned owners.
