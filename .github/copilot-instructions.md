# GitHub Copilot Instructions

This repository uses an agent-agnostic Spec-Driven Development (SDD) environment.

Follow **[AGENTS.md](../AGENTS.md)** as the canonical source of truth for all rules, architecture conventions, patterns, approved technologies, and session handoff protocols.

Always check `state/HANDOFF.md` and `state/project_state.json` (or run `python3 scripts/sdd.py resume`) before starting work, and run `python3 scripts/sdd.py sync && python3 scripts/sdd.py validate` before finishing.
