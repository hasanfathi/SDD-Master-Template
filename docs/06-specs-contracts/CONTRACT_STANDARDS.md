# API, Event & Data Contract Standards

## 1. Preferred Contract Formats
| Boundary | Canonical Format | Validation Gate |
| :--- | :--- | :--- |
| REST / HTTP API | OpenAPI 3.1 (`*.openapi.yaml`) | Schema lint + breaking-change diff in CI |
| Async Events / Queues | AsyncAPI / JSON Schema (`*.schema.json`) | Producer & consumer contract tests |
| Internal RPC | Protobuf (`*.proto`) | `buf lint` / `buf breaking` (once adopted) |
| Database Schema | Versioned forward-only SQL/tool migrations | Fresh migrate + rollback/forward test in CI |

## 2. Backward Compatibility Rules
- **Safe (Non-breaking):** Adding optional request fields with defaults, adding optional response/event fields, adding new endpoints/event types.
- **Breaking (Requires version bump + migration window):** Removing/renaming fields, tightening validation on existing inputs, changing types/units/enums, altering semantics of status codes.
- Deprecation policy: Announce via `Deprecation` / `Sunset` headers or changelog with concrete removal date and migration guide.

## 3. Standard Event Envelope (Async)
Every asynchronous event carries:
- `event_id` (UUID, unique for deduplication)
- `event_type` (e.g. `domain.entity.action.v1`)
- `occurred_at` (UTC ISO-8601)
- `trace_id` (W3C traceparent / correlation ID)
- `producer` (service name)
- `schema_version`
- `data` (typed payload)

## 4. Database Migration Rules
- Never edit a migration that has already run in shared environments.
- Zero-downtime changes use **expand-and-contract** across separate deployments.
- Always index foreign keys and hot query predicates; estimate lock duration on large tables before running in production.
