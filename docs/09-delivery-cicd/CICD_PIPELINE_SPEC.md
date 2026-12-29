# CI/CD Pipeline Specification

## Stage 1 — Pull Request (Fast Feedback)
1. **SDD Governance Gate (live today in `.github/workflows/sdd-gates.yml`):**
   - `python3 scripts/sdd.py validate`
   - `python3 scripts/sdd.py sync --check`
   - `python3 -m unittest discover -s tests -q`
2. **Code Quality Gates (add when runtime stack is approved):**
   - Formatter, linter, strict type checker
   - Unit & contract tests + coverage report
   - Secret scan + SAST + dependency CVE scan

## Stage 2 — Build & Artifact Provenance (`main` / Release Tag)
- Build reproducible artifact **once** (promote same artifact across dev → staging → prod).
- Tag with Git SHA + SemVer; generate SBOM and sign artifact where required.

## Stage 3 — Deploy Staging & Gate `G6`
- Apply IaC diff + forward migrations.
- Run integration, E2E, smoke, and optional load checks.

## Stage 4 — Production Release (`G7`)
- Manual approval or automated canary with automated health checks & rollback hook.
- Verify dashboards/synthetic probes post-deploy before closing release.
