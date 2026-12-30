# WF-02: Cross-Agent Session Resume & Handoff

- **Trigger:** Starting or ending **any** engineering session in Claude Code, Antigravity, Copilot, Cursor, Codex, or locally.
- **Owner:** Active AI agent or engineer
- **Core Rule:** Zero critical context may live only inside a chat window.

## Session Start (First 30 Seconds)
1. Run:
   ```bash
   python3 scripts/sdd.py resume
   python3 scripts/sdd.py next
   ```
2. Read `state/HANDOFF.md` and `state/project_state.json`.
3. Read **only** the docs linked to the claimed `TASK-*` (`SPEC-*`, `ADR-*`, `US-*`, `AC-*`).
4. Mark the claimed task `"in_progress"` in `work/tasks.json` and update `state/project_state.json` `current`.

## During the Session
- Follow `docs/03-patterns-principles/`, accepted ADRs, and approved `tech_stack.json`.
- If you hit an ambiguity, conflict, or missing decision, switch to [WF-06](06-architecture-change-and-adr.md) or record a blocker in `state/project_state.json`.

## After Every Prompt That Makes Changes (Mandatory — `AGENTS.md` §4)
1. Run `python3 scripts/sdd.py impact` to identify every related `.json` and `.md` file impacted by your edits.
2. Add/update affected `work/*.json` items (`US-*`, `AC-*`, `TASK-*`) honestly (`dod_verified: true` **only** if `dod task <ID>` passes).
3. Update related planning docs (`PLAN-*`, `US-*`, `SCN-*`), specs, ADRs, `TEST_MATRIX.md`, `CHANGELOG.md`, `README.md`, and `state/HANDOFF.md`.
4. Run atomic checkpoint & full verification:
   ```bash
   python3 scripts/sdd.py checkpoint --agent "<agent-name>" --summary "<concise summary>"
   make verify
   ```

## Exit Gate / DoD
- [ ] `python3 scripts/sdd.py impact` shows zero unaddressed sync reminders.
- [ ] `state/HANDOFF.md`, `state/project_state.json`, `state/SESSION_LOG.md`, and all 6 auto-generated `.md` files agree.
- [ ] `make verify` (`sync`, `validate`, `sync --check`, `test`) exits `0`.
- [ ] Changes committed (or noted clearly for user commit) before closing tool/session.
