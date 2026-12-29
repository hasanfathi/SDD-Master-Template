# Decisions Queue & Open Questions (`OQ-*` / `DEC-*`)

Track unresolved product, architecture, and operational questions **before** they harden into assumptions or ADRs. Once resolved, move architectural choices into `docs/04-adr/` (`ADR-*`) and close the item here.

| ID | Topic / Question | Options | Owner | Due Gate | Status | Resolution / Link |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `OQ-001` | What is the exact project domain, target users, and deployment topology? | Cloud SaaS / Edge / Hybrid / Self-hosted | `project-owner` | `G0` | `open` | Linked to `BLK-001` |
| `OQ-002` | Which primary backend, frontend, and database stack will be approved? | TBD after `G0` | `tech-lead` | `G1` | `open` | Record in `docs/04-adr/` + `tech_stack.json` |
| `OQ-003` | Which optional domain pack(s) in `docs/packs/` apply to this project? | `ai-agent`, `web-saas`, `embedded-edge`, `data-ml` | `tech-lead` | `G0` | `open` | Set via `sdd.py init --packs ...` |
