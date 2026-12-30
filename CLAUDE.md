# CLAUDE.md

This repository uses an agent-agnostic Spec-Driven Development (SDD) environment.

**Read and strictly follow [AGENTS.md](AGENTS.md) as the single source of truth.**

- **Start:** Run `python3 scripts/sdd.py resume` and read `state/HANDOFF.md` + `state/project_state.json`.
- **Every prompt that makes ANY change:** Follow `AGENTS.md` §4 (Mandatory Per-Change Synchronization Loop) — update `work/*.json`, related `.md` docs/plans/specs (run `python3 scripts/sdd.py impact`), `state/HANDOFF.md`, then run `python3 scripts/sdd.py checkpoint --agent "Claude Code" --summary "..."` and `make verify`.
