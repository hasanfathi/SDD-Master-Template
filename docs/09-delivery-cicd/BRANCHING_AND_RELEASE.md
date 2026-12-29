# Branching, Commits, Release & Rollback Strategy

## Branching
- **Trunk-based development** on protected `main` branch.
- Short-lived branches named `<type>/<task-id>-<short-slug>` (e.g., `feat/TASK-013-core-flow`).
- Require green CI + review + up-to-date checks before merge; squash-merge preferred for clean linear history.

## Commit Format (Conventional Commits + Traceability)
```text
<type>(<scope>): <imperative summary> [TASK-XXX]

Refs: US-XXX, AC-XXX-YY, SPEC-XXXX, ADR-XXXX
```
Types: `feat`, `fix`, `docs`, `spec`, `refactor`, `test`, `chore`, `ci`, `perf`, `security`.

## Versioning & Releases
- Semantic Versioning (`MAJOR.MINOR.PATCH`) for packages/APIs; immutable build SHA/tags for deployed services.
- Maintain a release changelog tied to merged PRs and migration notes.

## Progressive Delivery & Rollback
- Deploy risky features behind **feature flags** (canary 1% → 10% → 50% → 100%).
- Rollback triggers: SLO burn alert, error rate spike, latency breach, failing synthetic smoke check.
- Always retain the last known-good artifact and verify backward-compatible DB migrations so rollback never requires destructive data loss.
