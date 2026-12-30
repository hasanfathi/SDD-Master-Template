# GitHub Copilot Instructions

This repository uses an agent-agnostic Spec-Driven Development (SDD) environment.

Follow **[AGENTS.md](../AGENTS.md)** as the canonical source of truth for all rules, architecture conventions, patterns, approved technologies, and synchronization protocols.

- **Start:** Run `python3 scripts/sdd.py resume` and read `state/HANDOFF.md` + `state/project_state.json`.
- **Every prompt that makes ANY change:** Follow `AGENTS.md` §4 (Mandatory Per-Change Synchronization Loop) — update `work/*.json`, related `.md` docs/plans/specs (run `python3 scripts/sdd.py impact`), `state/HANDOFF.md`, then run `python3 scripts/sdd.py checkpoint --agent "GitHub Copilot" --summary "..."` and `make verify`.
