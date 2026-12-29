# SPEC-NNNN: Feature / Subsystem Specification Title

- **ID:** `SPEC-NNNN`
- **Status:** `draft` <!-- draft | in_review | approved | implemented | deprecated -->
- **Owner:** `<role/name>`
- **Last Updated:** `YYYY-MM-DD`
- **Traces To:** `REQ-*`, `EPIC-*`, `US-*`, `AC-*`, `ADR-*`

## 1. Goal & Non-Goals
- **Goal:** Crisp summary of what this subsystem/feature does.
- **Non-Goals:** What is explicitly excluded from this spec.

## 2. User / System Scenarios & Edge Cases
- **Happy Path:** ...
- **Boundary Cases:** Empty inputs, max payload size, clock skew, duplicate submission, concurrent mutation.
- **Failure Cases:** Upstream timeout, rate limit (429), partial write, invalid state transition, corrupt payload.

## 3. Interfaces & Contracts
- Link machine-readable schema (OpenAPI / AsyncAPI / Proto / JSON Schema / SQL migration).
- Document auth requirements, rate limits, timeouts, and idempotency keys.

## 4. Data Model & State Transitions
- Entities, keys, unique constraints, indexes, retention/TTL.
- State diagram (Mermaid) for any lifecycle-bearing entity.

## 5. Non-Functional Targets
- **Latency (p95 / p99):** ...
- **Throughput / Concurrency:** ...
- **Availability / Degradation:** What happens if a dependency is down?
- **Security & Privacy:** AuthZ rules, input validation, PII handling, audit events.

## 6. Observability
- Metrics, structured log events, trace span names, alerts impacted.

## 7. Rollout, Migration & Rollback
- Feature flag name (and removal criteria), schema migration safety (expand-and-contract), rollback steps.

## 8. Verification Plan
- Map each `AC-*` to specific unit, contract, integration, E2E, or load tests (`TEST-*`).

## 9. Open Questions
- List any unresolved decisions with owner and due gate.
