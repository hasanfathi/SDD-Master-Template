# Technology Stack Registry

> **AUTO-GENERATED** by `python3 scripts/sdd.py sync` from [`tech_stack.json`](tech_stack.json). Follow [DEPENDENCY_POLICY.md](DEPENDENCY_POLICY.md) before adding or changing any technology.

| ID | Technology | Category | Version | Status | Purpose | ADRs | Owner |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `TECH-001` | **Python (stdlib only for SDD tooling)** | `tooling` | `>=3.9` | `APPROVED` | Zero-dependency scripts/sdd.py CLI for status, validation, syncing generated Markdown, and agent resume. | `ADR-0002` | `platform-lead` |
| `TECH-002` | **JSON (Canonical Machine State)** | `data` | `RFC 8259` | `APPROVED` | Canonical structured storage for project state, work hierarchy (Phase/Epic/Story/AC/Task), and tech registry. | `ADR-0002` | `platform-lead` |
| `TECH-003` | **Markdown + Mermaid** | `tooling` | `GFM` | `APPROVED` | Human-readable specs, ADRs, C4 diagrams, sequence flows, runbooks, and auto-generated dashboards. | `ADR-0001` | `platform-lead` |
| `TECH-004` | **GitHub Actions** | `cicd` | `v4 actions` | `APPROVED` | Automated SDD gate validation, STATUS.md freshness checks, and future build/test/security CI pipelines. | `ADR-0001` | `devops-lead` |
| `TECH-005` | **AGENTS.md + Thin Tool Adapters** | `ai-agent` | `1.0` | `APPROVED` | Vendor-neutral AI agent onboarding contract shared by Antigravity, Claude Code, Copilot, Cursor, and Codex. | `ADR-0001` | `platform-lead` |
| `TECH-006` | **TBD — Primary Application Runtime & Framework** | `framework` | `TBD` | `TRIAL` | Placeholder to be replaced during Phase 3 (Gate G1) once product requirements and deployment target are confirmed. | — | `tech-lead` |
| `TECH-007` | **TBD — Primary Database / Storage Engine** | `data` | `TBD` | `TRIAL` | Placeholder to be replaced during Phase 3 (Gate G1) based on consistency, query, and scale requirements. | — | `tech-lead` |
| `TECH-008` | **OpenTelemetry (Target Observability Standard)** | `observability` | `TBD` | `TRIAL` | Vendor-neutral metrics, structured logs, and distributed tracing standard for production services. | — | `sre-lead` |
