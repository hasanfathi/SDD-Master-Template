# Domain Pack: Web & Backend SaaS (`web-saas`)

Apply these controls alongside core SDD gates when building multi-tenant web applications or public APIs.

- **Multi-Tenancy Isolation:** Every query, cache key, storage path, and background job enforces `tenant_id` scoping in the application/DB layer (consider RLS where supported). Verify cross-tenant access fails in tests.
- **Rate Limiting & Abuse Protection:** Tiered limits (per IP / API key / tenant), `429` + `Retry-After`, bot/CSRF/CORS protections.
- **Webhooks & Outbound Events:** HMAC signature headers, timestamp replay protection, exponential backoff retries, delivery logs, and idempotent receiver docs.
- **Frontend Quality Bars:** WCAG 2.1 AA accessibility (keyboard nav, contrast, ARIA), Core Web Vitals budgets (LCP/INP/CLS), responsive layouts, explicit empty/loading/error states, and documented browser support matrix.
- **Billing / Entitlements (if monetized):** Source of truth ledger, idempotent payment webhooks, plan-limit enforcement server-side.
