# Authentication, Authorization & Secrets Management

## Authentication (AuthN)
- Use established, standard protocols/libraries (OAuth 2.1 / OIDC / mTLS / signed short-lived tokens) — never roll custom cryptography.
- Enforce TLS 1.2+ (prefer 1.3) for all external and sensitive internal traffic.

## Authorization (AuthZ)
- **Deny by default:** Every endpoint, command, tool invocation, and background job must authorize explicitly.
- Enforce object-level and tenant-level checks inside the application/domain layer, never solely in UI/frontend routing.
- Maintain a role/permission matrix here once user roles are defined in `PH-02` / `PH-05`.

## Secrets & Credentials Lifecycle
- **Zero secrets in Git** (including tests, examples, and commit history). Commit only `.env.example` with safe placeholder names.
- Load runtime secrets from a dedicated secret manager / platform secret injection (not baked into container images).
- Document rotation cadence (e.g., 90 days or automated) and emergency revocation procedure (linked to `RB-*`).
- Enforce secret scanning in CI on every PR.
