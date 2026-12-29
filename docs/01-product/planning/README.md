# Pre-Development Planning, Detailed User Stories & Scenarios

This directory bridges **product requirements (`PRD` / `REQ-*`)** and **engineering implementation (`SPEC-*` / `TASK-*` / Code)** so every plan, user journey, business rule, edge case, and scenario is crystal clear **before writing production code**.

## Planning Flow
```mermaid
flowchart LR
  PRD["PRD & REQ-*"] --> PLAN["PLAN-* (Release / Delivery Plan)"]
  PLAN --> USJSON["work/stories.json (Lean Tracker + AC-*)"]
  USJSON --> USDOC["stories/US-*.md (Detailed Dossier)"]
  USDOC --> SCN["scenarios/SCN-*.md (End-to-End Scenarios)"]
  SCN --> SPEC["SPEC-* (Contracts & Tech Design)"]
  SPEC --> TASK["TASK-* (Vertical Slices)"]
  TASK --> TEST["TEST-* (Automated Verification)"]
```

## Folders & Templates
| Artifact | Folder | Template | CLI Scaffold Command |
| :--- | :--- | :--- | :--- |
| **Delivery / Feature Plans (`PLAN-*`)** | `plans/` | [PLAN_TEMPLATE.md](PLAN_TEMPLATE.md) | `python3 scripts/sdd.py new-plan "<title>"` |
| **Detailed User Stories (`US-*`)** | `stories/` | [USER_STORY_DETAIL_TEMPLATE.md](USER_STORY_DETAIL_TEMPLATE.md) | `python3 scripts/sdd.py new-story-doc <US-ID> "<title>"` |
| **Behavioral Scenarios (`SCN-*`)** | `scenarios/` | [SCENARIO_TEMPLATE.md](SCENARIO_TEMPLATE.md) | `python3 scripts/sdd.py new-scenario "<title>" --story <US-ID>` |

- **Auto-generated Index:** [INDEX.md](INDEX.md) *(never hand-edit — updated by `python3 scripts/sdd.py sync`)*
- **Workflow Playbook:** [WF-09: Pre-Dev Planning & Scenarios](../../00-governance/workflows/09-pre-dev-planning-and-scenarios.md)
- **DoD Audit Commands:** `python3 scripts/sdd.py dod plan` · `python3 scripts/sdd.py dod scenario`

## Linking Back to `work/stories.json`
Keep `work/stories.json` compact for tracking, and optionally attach deep planning files using:
```json
{
  "id": "US-004",
  "detail_doc": "docs/01-product/planning/stories/US-004-product-vision.md",
  "scenario_refs": ["SCN-0001", "SCN-0002"]
}
```
`python3 scripts/sdd.py validate` verifies that every referenced `detail_doc` path and `SCN-*` ID actually exists.
