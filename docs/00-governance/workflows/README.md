# SDD Workflows Library

Step-by-step, agent-agnostic playbooks covering the **entire software lifecycle (0 → 100)**.  
Run `python3 scripts/sdd.py workflow` anytime to list these workflows from the terminal, or `python3 scripts/sdd.py workflow <name>` to jump straight to the right playbook.

## End-to-End Lifecycle Map
```mermaid
flowchart LR
  WF1["WF-01 Bootstrap New Project"] --> WF3["WF-03 Discovery to Arch (G0→G1)"]
  WF3 --> WF9["WF-09 Pre-Dev Plans, US & Scenarios"]
  WF9 --> WF4["WF-04 Feature Delivery (G2→G5)"]
  WF4 --> WF7["WF-07 Release & Rollback (G6→G7)"]
  WF2["WF-02 Session Resume & Handoff"] -.-> WF1
  WF2 -.-> WF3
  WF2 -.-> WF9
  WF2 -.-> WF4
  WF2 -.-> WF7
  WF4 -.-> WF6["WF-06 ADR & Spec-Drift"]
  WF7 -.-> WF5["WF-05 Bugfix & Hotfix"]
  WF7 -.-> WF8["WF-08 Refactor & Tech Debt"]
```

## Quick Routing Table ("What do I want to do right now?")
| Situation | Workflow Playbook | Gate / DoD Command |
| :--- | :--- | :--- |
| Starting a brand-new project from this template | [WF-01: New Project Bootstrap](01-new-project-bootstrap.md) | `python3 scripts/sdd.py doctor` |
| Opening repo in Claude, Antigravity, Copilot, or Cursor | [WF-02: Session Resume & Handoff](02-session-resume-and-handoff.md) | `python3 scripts/sdd.py resume` |
| Turning a product idea into PRD, `REQ-*`, C4, Tech & ADRs | [WF-03: Discovery → Architecture](03-discovery-to-architecture.md) | `python3 scripts/sdd.py dod phase PH-02` |
| Creating detailed plans, story dossiers & scenarios pre-dev | [WF-09: Pre-Dev Plans, US & Scenarios](09-pre-dev-planning-and-scenarios.md) | `python3 scripts/sdd.py dod plan` / `dod scenario` |
| Building a new feature or user story cleanly | [WF-04: Feature Delivery](04-feature-delivery.md) | `python3 scripts/sdd.py dod task <ID>` |
| Fixing a bug or handling a production incident/hotfix | [WF-05: Bugfix & Hotfix](05-bugfix-and-hotfix.md) | `python3 scripts/sdd.py dod bugfix` |
| Encountering an architectural fork or spec drift | [WF-06: ADR & Spec-Drift Change](06-architecture-change-and-adr.md) | `python3 scripts/sdd.py dod adr` |
| Preparing staging verification, go-live, or rollback | [WF-07: Release & Rollback](07-release-and-rollback.md) | `python3 scripts/sdd.py dod release` |
| Refactoring code or upgrading/replacing dependencies | [WF-08: Refactor & Tech Debt](08-refactor-and-tech-debt.md) | `python3 scripts/sdd.py dod pr` |
