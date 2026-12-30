# Cross-Agent Operating Protocol

This protocol makes the repository **100% portable across AI agents** (Claude Code, Antigravity, GitHub Copilot, Cursor, Codex, etc.) and human engineers. Memory lives in Git, **never** inside a single agent's chat history.

## 1. Boot (First 30 Seconds of Any Session)
1. Run:
   ```bash
   python3 scripts/sdd.py resume
   ```
2. Read `state/HANDOFF.md` and `state/project_state.json`.
3. If selecting new work, run:
   ```bash
   python3 scripts/sdd.py next
   ```
4. Load **only** the task's linked context (`SPEC-*`, `ADR-*`, `US-*`, `AC-*`, relevant files in `docs/03-patterns-principles/`). Avoid reading the whole repo blindly.

## 2. Plan & Claim
1. Set the active task status to `"in_progress"` in `work/tasks.json` and update `updated_at`.
2. Update `state/project_state.json` `current.task_id` and `current.focus`.
3. Confirm all `depends_on` tasks are `"done"` and no active `blockers` remain unresolved.

## 3. Execute
1. Follow accepted ADRs, approved design patterns, and `docs/05-tech-stack/tech_stack.json`.
2. Keep changes strictly scoped to the task's `AC-*` items.
3. If you hit an architectural fork or ambiguous spec, stop and record an ADR proposal or blocker instead of guessing silently.

## 4. Verify
1. Run the project's automated test/lint/type checks (and for SDD changes, `python3 -m unittest discover -s tests -q`).
2. Update `AC-*` statuses in `work/stories.json` truthfully (`pass`, `fail`, `in_progress`, or `waived` with reason).
3. Update `TASK-*` status in `work/tasks.json` (`done` only if verified; otherwise `in_progress` or `blocked`).

## 5. Mandatory Per-Change Sync & Handoff (After EVERY Prompt That Makes Changes)
Do **not** wait until the end of the day or week — execute this loop on **every** prompt that modifies the repository (code, plans, tasks, specs, ADRs, or docs):

1. Run `python3 scripts/sdd.py impact` to list every related `.json` and `.md` file impacted by your changes.
2. Update `work/*.json` (add/update `US-*`, `AC-*`, `TASK-*` honestly; `dod_verified: true` only when verified).
3. Update every impacted canonical `.md` file (plans, dossiers, scenarios, specs, ADRs, tech registry, `TEST_MATRIX.md`, `CHANGELOG.md`, `README.md`, etc. per `AGENTS.md` §4 matrix).
4. Rewrite `state/HANDOFF.md` with:
   - What was just completed (with key file paths)
   - Current exact stopping point & failing/skipped checks (if any)
   - Open blockers & decisions needed
   - Next 3 exact concrete actions
5. Run atomic checkpoint & full verification:
   ```bash
   python3 scripts/sdd.py checkpoint --agent "<agent-name>" --summary "<concise summary>"
   make verify
   ```
   This updates `state/project_state.json`, prepends `state/SESSION_LOG.md`, regenerates all 6 auto-generated `.md` files (`STATUS.md`, `TRACEABILITY.md`, `docs/04-adr/README.md`, `docs/05-tech-stack/TECH_STACK.md`, `docs/01-product/planning/INDEX.md`, `docs/06-specs-contracts/INDEX.md`), validates, checks drift, and runs unit tests.
6. Commit (or remind the user to commit) so the next agent cloning the repo starts cleanly from the latest state.
