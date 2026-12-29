# Threat Model (STRIDE)

Update whenever a new trust boundary, external integration, endpoint, or privileged capability is introduced.

## Critical Assets & Trust Boundaries
- **Assets:** Credentials/API keys, user/tenant data, audit logs, runtime integrity, external billing/quota limits.
- **Trust Boundaries:** Client/Browser/Device ↔ Edge/API, API ↔ Domain/DB, Service ↔ Third-party/LLM APIs, CI/CD ↔ Production.

## STRIDE Matrix
| ID | Category | Threat Scenario | Component / Boundary | Severity | Mitigation | Linked Task / Spec | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `THR-001` | **S**poofing | Forged/replayed token or unauthenticated access | Edge / API | High | Standard verified AuthN, short-lived tokens, TLS, audience/issuer checks | TBD | `open` |
| `THR-002` | **T**ampering | Parameter injection, prompt/tool injection, or payload tampering | API / Input boundary | High | Strict schema validation, parameterized queries, output escaping, tool allowlists | TBD | `open` |
| `THR-003` | **R**epudiation | Unattributed privileged or destructive action | Admin / State mutations | Medium | Immutable structured audit logs (`actor`, `action`, `resource`, `trace_id`, `ts`) | TBD | `open` |
| `THR-004` | **I**nformation Disclosure | Secrets in repo/logs, cross-tenant data leak, verbose errors | Repo / Logs / DB | Critical | Secret scanning in CI, safe error taxonomy, tenant-scoped AuthZ & encryption | TBD | `open` |
| `THR-005` | **D**enial of Service | Unbounded payloads, missing rate limits, runaway loops/cost | Edge / Worker / LLM | High | Rate limits, payload/time caps, pagination max, circuit breakers, cost quotas | TBD | `open` |
| `THR-006` | **E**levation of Privilege | Broken object-level authorization (IDOR) or over-scoped service role | AuthZ / Infra IAM | Critical | Deny-by-default AuthZ checked per resource, least-privilege IAM roles | TBD | `open` |
