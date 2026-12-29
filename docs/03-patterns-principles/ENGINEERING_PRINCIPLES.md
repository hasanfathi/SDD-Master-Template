# Engineering Principles

Concrete, reviewable principles — not slogans.

| Principle | Practical Rule (**DO**) | Anti-Pattern (**DON'T**) | Enforcement |
| :--- | :--- | :--- | :--- |
| **Spec-First** | Define behavior, edges, and `AC-*` before writing code | Ship undocumented behavior and backfill guesses | PR template + `sdd.py validate` |
| **Simplicity (KISS / YAGNI)** | Solve today's confirmed requirements cleanly; design clear extension seams | Build speculative abstractions, plugin engines, or multi-tenant layers "just in case" | Architecture & PR review |
| **Separation of Concerns** | Isolate domain logic from transport (HTTP/CLI/gRPC), persistence, and vendor SDKs | Mix SQL queries, HTTP status codes, and business rules in one handler | Layer boundary rules |
| **SOLID & Cohesion** | High cohesion, low coupling, depend on abstractions at true boundaries | God classes, leaky concrete SDK types across modules, pointless 1-impl interfaces everywhere | Code review + unit testability |
| **Explicit Over Implicit** | Explicit timeouts, error types, validation schemas, types, and config defaults | Silent fallbacks, swallowed exceptions, hidden global mutable state | Linters + type checks |
| **Fail Fast, Recover Safely** | Validate inputs and critical config at boundaries; fail boot on invalid config | Propagate corrupted state deep into business logic | Startup checks + contract tests |
| **Idempotency & Determinism** | Make writes/jobs safe to retry via idempotency keys or natural unique constraints | Duplicate side effects (double charges, duplicate messages) on network retry | Integration/retry tests |
| **Design for Failure** | Assume every network call times out, duplicates, or returns malformed data | Unbounded retries, infinite timeouts, missing circuit breakers | FMEA + fault-injection tests |
| **Security by Design** | Least privilege, validate/sanitize at trust boundaries, deny-by-default AuthZ | Trust client payloads, hardcode secrets, concatenate raw SQL/shell strings | STRIDE + SAST/secret scan |
| **Observability by Design** | Emit structured logs with correlation IDs, RED/USE metrics, and traces on critical paths | Debug only with `print`, log PII/tokens, swallow stack context | SRE review + `G7` checklist |
| **12-Factor Configuration** | Inject environment config externally; keep build artifact identical across environments | Hardcode URLs/flags or rebuild different artifacts for staging vs. prod | IaC & CI checks |
| **Small Reversible Changes** | Atomic vertical slices, feature flags, expand-and-contract DB migrations | Big-bang PRs and destructive in-place schema changes | PR size & rollback check |
