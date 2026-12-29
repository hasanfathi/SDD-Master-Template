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

## Session End / Switching Agents
1. Update `AC-*` statuses in `work/stories.json` truthfully (`pass` or `waived` with reason/approver).
2. Update `TASK-*` status in `work/tasks.json` (`dod_verified: true` **only** if `dod task <ID>` passes).
3. Update `state/HANDOFF.md` with exact stopping point, touched files, open risks, and next 3 concrete actions.
4. Run atomic checkpoint & full verification:
   ```bash
   python3 scripts/sdd.py checkpoint --agent "<agent-name>" --summary "<concise summary>"
   make verify
   ```

## Exit Gate / DoD
- [ ] `state/HANDOFF.md`, `state/project_state.json`, and `state/SESSION_LOG.md` agree.
- [ ] `make verify` (`sync`, `validate`, `sync --check`, `test`) exits `0`.
- [ ] Changes committed (or noted clearly for user commit) before closing tool/session.
