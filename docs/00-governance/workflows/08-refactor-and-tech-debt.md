# WF-08: Safe Refactor & Tech-Debt / Dependency Upgrade

- **Trigger:** Structural cleanup, performance optimization, CVE patch, or upgrading/replacing a dependency.
- **Owner:** `tech-lead` / `engineering`

## Track A — Behavior-Preserving Refactor
1. Create a scoped `TASK-*` explaining the measurable reason (coupling, perf, clarity, duplication).
2. **Safety Net First:** Confirm existing automated tests lock down current behavior; add characterization tests if coverage is weak.
3. **Incremental Slices:** Keep refactor PRs strictly separate from new feature behavior (Strangler Fig / small commits).
4. **Verify Parity:** Confirm all tests pass unchanged (and benchmark before/after if performance-motivated).

## Track B — Dependency Upgrade / Replacement
1. Check `docs/05-tech-stack/DEPENDENCY_POLICY.md` (CVE SLAs: Critical ≤48h, High ≤7d).
2. Minor/patch upgrade: bump lockfile, run full CI + contract/integration tests, verify changelog for breaking notices.
3. Major version or library replacement: create an ADR (`WF-06`), update `docs/05-tech-stack/tech_stack.json` (mark old entry `hold` or `deprecated`), migrate incrementally, then remove old dependency.
4. Run `make verify`.

## Exit Gate / DoD
- [ ] Zero unintended behavioral change; full test suite passes.
- [ ] Refactor PR does not mix unrelated feature changes.
- [ ] `tech_stack.json` & lockfile updated cleanly; no Critical/High CVEs introduced.
