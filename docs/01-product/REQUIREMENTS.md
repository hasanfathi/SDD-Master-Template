# Requirements Catalog (`REQ-*`)

Assign immutable, unique IDs (`REQ-F-001` for functional, `REQ-NF-001` for non-functional). Never reuse retired IDs.

## Functional Requirements
| ID | Title | Priority (MoSCoW) | User Value / Statement | Linked Epic / Spec | Verification Target | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `REQ-F-001` | TBD — Core workflow capability | Must | Define during Phase 2 (`G0`) | `EPIC-002` | `AC-*` / `TEST-*` | `draft` |

## Non-Functional Requirements (NFRs)
| ID | Category | Requirement & Measurable Target | Priority | Linked Spec / Gate | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `REQ-NF-001` | Availability | Target uptime SLO (e.g., `99.9%` monthly) | Must | `docs/10-operations-sre/SLOS_AND_OBSERVABILITY.md` | `draft` |
| `REQ-NF-002` | Performance | Target p95/p99 latency and throughput under peak load | Must | `docs/08-testing-quality/TEST_STRATEGY.md` | `draft` |
| `REQ-NF-003` | Security | AuthN/AuthZ, encryption in transit/at rest, zero secrets in repo | Must | `docs/07-security-compliance/` | `draft` |
| `REQ-NF-004` | Reliability | RPO / RTO backup & recovery targets | Must | `docs/10-operations-sre/DR_AND_INCIDENT_RESPONSE.md` | `draft` |
| `REQ-NF-005` | Observability | Structured logs, correlation IDs, metrics, and traces on critical paths | Must | `docs/10-operations-sre/SLOS_AND_OBSERVABILITY.md` | `draft` |
| `REQ-NF-006` | Portability | Reproducible build & local dev across machines/agents | Should | `docs/09-delivery-cicd/ENVIRONMENTS_AND_IAC.md` | `draft` |
