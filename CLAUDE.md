# CLAUDE.md

This repository uses an agent-agnostic Spec-Driven Development (SDD) environment.

**Read and strictly follow [AGENTS.md](AGENTS.md) as the single source of truth.**

Quick resume on session start:
```bash
python3 scripts/sdd.py resume
```

Read `state/HANDOFF.md` and `state/project_state.json` before acting, and update `state/` + run `python3 scripts/sdd.py sync && python3 scripts/sdd.py validate` before handing off.
