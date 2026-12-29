# Coding, Layering & API Standards

> Stack-specific linters/formatters are locked once runtime languages are approved in `docs/05-tech-stack/tech_stack.json`.

## 1. Layering Direction (Strict Dependency Rule)
```text
transport / presentation  ──▶  application (use cases)  ──▶  domain (models, rules, ports)
                                                                      ▲
infrastructure / adapters (DB, HTTP, Queue, LLM, Hardware) ──────────┘
```
- Domain layer has **zero** imports from HTTP frameworks, ORMs, cloud SDKs, or UI packages.
- Infrastructure implements domain ports and maps vendor errors into standard domain/taxonomy errors.

## 2. Naming & Structure
- Modules and files follow the target language's idiomatic convention consistently across the whole repo.
- Functions should do one coherent job with clear inputs/outputs; avoid boolean flag soup (prefer typed options or separate functions).
- Name timestamps with timezone semantics (UTC ISO-8601 `2026-12-29T16:25:00Z` on the wire) and suffix units explicitly (`timeout_ms`, `size_bytes`, `ttl_seconds`).

## 3. Error Handling
- Never swallow errors silently (`except: pass`, empty `catch {}`).
- Never return raw internal stack traces, SQL errors, or secret values to external callers.
- Map errors to the canonical taxonomy in [`docs/06-specs-contracts/ERROR_TAXONOMY.md`](../06-specs-contracts/ERROR_TAXONOMY.md).
- Include actionable context + `correlation_id` / `trace_id` in structured logs.

## 4. API & Contract Conventions
- Validate all external inputs strictly at the boundary (reject unknown fields where appropriate; bound lengths, sizes, and pagination limits).
- Paginate every list endpoint (cursor-based preferred for large/mutable datasets; always enforce `max_limit`).
- Support `Idempotency-Key` on retriable mutating operations.
- Version breaking API changes explicitly (`/v1/...` or versioned event schema envelope); additive optional fields remain backward-compatible.

## 5. Logging & Privacy Rules
- Structured JSON logs in production with consistent fields: `timestamp`, `level`, `service`, `env`, `trace_id`, `span_id`, `event`, `duration_ms`, `error_code`.
- **Never** log passwords, API keys, bearer tokens, session cookies, payment data, or unmasked PII.
