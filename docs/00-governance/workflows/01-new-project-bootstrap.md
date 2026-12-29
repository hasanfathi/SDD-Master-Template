# WF-01: New Project Bootstrap

- **Trigger:** Cloning or copying this SDD template to start a new real software project.
- **Owner:** `project-owner` / `tech-lead`
- **Inputs:** Project name, short mission statement, target runtime/platform (if known).

## Steps
1. **Verify the template is healthy:**
   ```bash
   python3 scripts/sdd.py doctor
   ```
2. **Initialize Git & baseline commit** (if not yet a repo):
   ```bash
   git init && git add . && git commit -m "chore: bootstrap SDD environment [TASK-001]"
   ```
3. **Initialize project identity & optional domain packs** with one command:
   ```bash
   python3 scripts/sdd.py init --name "MyProject" --slug "my-project" --summary "Short description" --packs ai-agent,web-saas
   # Add --clean-backlog --yes to reset template meta-tasks to a spotless Day-1 backlog
   ```
4. **Update `README.md`** title/summary to match the new project.
5. **Confirm `PH-01` (`BOOT`) is `done`** and move active focus to `PH-02` (`G0`), `TASK-006`.
6. **Checkpoint & sync:**
   ```bash
   python3 scripts/sdd.py checkpoint --agent "<agent-or-name>" --summary "Initialized project from SDD template"
   ```

## Exit Gate / DoD
- [ ] `python3 scripts/sdd.py doctor` reports **0 errors**.
- [ ] `state/project_state.json` reflects the real project name and `discovery` stage.
- [ ] Clean baseline commit exists so future diffs stay auditable.
- [ ] Next step routed to [WF-03: Discovery → Architecture](03-discovery-to-architecture.md).
