#!/usr/bin/env python3
"""Zero-dependency Spec-Driven Development (SDD) CLI (v1.0).

Compatible with Python 3.9+ stdlib only so any developer, CI runner,
or AI agent (Claude, Antigravity, Copilot, Cursor, Codex) can use it immediately.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

ROOT = Path(__file__).resolve().parent.parent

PHASE_STATUSES = {"not_started", "in_progress", "blocked", "done"}
EPIC_STATUSES = {"not_started", "in_progress", "blocked", "done", "cancelled"}
STORY_STATUSES = {"todo", "in_progress", "blocked", "in_review", "done", "cancelled"}
AC_STATUSES = {"pending", "in_progress", "pass", "fail", "waived"}
TASK_STATUSES = {"todo", "in_progress", "blocked", "in_review", "done", "cancelled"}
PRIORITIES = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
TECH_STATUSES = {"approved", "trial", "hold", "deprecated"}
TECH_CATEGORIES = {
    "language",
    "framework",
    "data",
    "messaging",
    "infra",
    "cicd",
    "observability",
    "security",
    "testing",
    "tooling",
    "ai-agent",
}
DOD_LEVELS = (
    "phase",
    "epic",
    "story",
    "ac",
    "task",
    "spec",
    "adr",
    "bugfix",
    "pr",
    "release",
    "plan",
    "scenario",
)
SPEC_AREAS = ("backend", "frontend", "shared", "api", "db")
VALID_PACKS = ("ai-agent", "web-saas", "embedded-edge", "data-ml")

SECRET_PATTERNS = (
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Private Key Block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("GitHub Token", re.compile(r"ghp_[A-Za-z0-9]{20,}")),
    ("API Secret Key", re.compile(r"\bsk-[A-Za-z0-9]{24,}\b")),
)

STATUS_BADGE = {
    "done": "DONE",
    "pass": "PASS",
    "waived": "WAIVED",
    "in_progress": "IN PROGRESS",
    "in_review": "IN REVIEW",
    "blocked": "BLOCKED",
    "fail": "FAIL",
    "todo": "TODO",
    "pending": "PENDING",
    "not_started": "NOT STARTED",
    "cancelled": "CANCELLED",
}


def now_iso() -> str:
    return dt.datetime.now().astimezone().replace(microsecond=0).isoformat()


def load_json(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError(f"{path}: root JSON value must be an object")
    return data


def save_json(path: Path, data: Dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled"


def progress_bar(done: int, total: int, width: int = 16) -> str:
    if total == 0:
        return "[" + ("-" * width) + "] 0%"
    ratio = done / total
    filled = int(round(ratio * width))
    pct = int(round(ratio * 100))
    return "[" + ("#" * filled) + ("-" * (width - filled)) + f"] {pct}% ({done}/{total})"


def scan_adrs(root: Path) -> List[Dict[str, str]]:
    adr_dir = root / "docs" / "04-adr"
    adrs: List[Dict[str, str]] = []
    if not adr_dir.is_dir():
        return adrs
    for path in sorted(adr_dir.glob("ADR-[0-9]*.md")):
        content = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(ADR-\d+):\s*(.+)$", content, flags=re.MULTILINE)
        status_match = re.search(r"\*\*Status:\*\*\s*`([^`]+)`", content)
        date_match = re.search(r"\*\*Date:\*\*\s*`([^`]+)`", content)
        owner_match = re.search(r"\*\*Owner:\*\*\s*`([^`]+)`", content)
        adr_id = (
            title_match.group(1)
            if title_match
            else path.stem.split("-")[0] + "-" + path.stem.split("-")[1]
        )
        title = title_match.group(2).strip() if title_match else path.stem
        adrs.append(
            {
                "id": adr_id,
                "title": title,
                "status": status_match.group(1).strip() if status_match else "unknown",
                "date": date_match.group(1).strip() if date_match else "unknown",
                "owner": owner_match.group(1).strip() if owner_match else "unknown",
                "filename": path.name,
                "full_path": str(path),
            }
        )
    return adrs


def scan_workflows(root: Path) -> List[Dict[str, str]]:
    wf_dir = root / "docs" / "00-governance" / "workflows"
    workflows: List[Dict[str, str]] = []
    if not wf_dir.is_dir():
        return workflows
    for path in sorted(wf_dir.glob("[0-9][0-9]-*.md")):
        content = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(.+)$", content, flags=re.MULTILINE)
        workflows.append(
            {
                "slug": path.stem,
                "title": title_match.group(1).strip() if title_match else path.stem,
                "path": str(path.relative_to(root)),
                "full_path": str(path),
            }
        )
    return workflows


def scan_planning_docs(root: Path) -> Dict[str, List[Dict[str, str]]]:
    base = root / "docs" / "01-product" / "planning"
    result: Dict[str, List[Dict[str, str]]] = {"plans": [], "stories": [], "scenarios": []}
    specs = [
        ("plans", base / "plans", "PLAN-[0-9]*.md", r"^#\s+(PLAN-\d+):\s*(.+)$"),
        ("stories", base / "stories", "US-[0-9]*.md", r"^#\s+(US-\d+):\s*(.+)$"),
        ("scenarios", base / "scenarios", "SCN-[0-9]*.md", r"^#\s+(SCN-\d+):\s*(.+)$"),
    ]
    for key, directory, glob_pat, title_pat in specs:
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob(glob_pat)):
            content = path.read_text(encoding="utf-8")
            t_match = re.search(title_pat, content, flags=re.MULTILINE)
            s_match = re.search(r"\*\*Status:\*\*\s*`([^`]+)`", content)
            d_match = re.search(r"\*\*Last Updated:\*\*\s*`([^`]+)`", content)
            story_match = re.search(r"\*\*Story:\*\*\s*`([^`]+)`", content)
            type_match = re.search(r"\*\*Type:\*\*\s*`([^`]+)`", content)
            doc_id = t_match.group(1) if t_match else path.stem.split("-")[0] + "-" + path.stem.split("-")[1]
            title = t_match.group(2).strip() if t_match else path.stem
            result[key].append(
                {
                    "id": doc_id,
                    "title": title,
                    "status": s_match.group(1).strip() if s_match else "unknown",
                    "updated": d_match.group(1).strip() if d_match else "-",
                    "story": story_match.group(1).strip() if story_match else "-",
                    "type": type_match.group(1).strip() if type_match else "-",
                    "rel_path": str(path.relative_to(base)),
                    "repo_path": str(path.relative_to(root)),
                    "full_path": str(path),
                }
            )
    return result


def scan_specs(root: Path) -> List[Dict[str, str]]:
    base = root / "docs" / "06-specs-contracts"
    found: List[Dict[str, str]] = []
    if not base.is_dir():
        return found
    for path in sorted(base.rglob("SPEC-[0-9]*.md")):
        if path.name == "SPEC_TEMPLATE.md":
            continue
        content = path.read_text(encoding="utf-8")
        t_match = re.search(r"^#\s+(SPEC-\d+):\s*(.+)$", content, flags=re.MULTILINE)
        s_match = re.search(r"\*\*Status:\*\*\s*`([^`]+)`", content)
        d_match = re.search(r"\*\*Last Updated:\*\*\s*`([^`]+)`", content)
        rel = path.relative_to(base)
        area = rel.parts[1] if len(rel.parts) >= 3 and rel.parts[0] == "specs" else "general"
        doc_id = t_match.group(1) if t_match else path.stem.split("-")[0] + "-" + path.stem.split("-")[1]
        title = t_match.group(2).strip() if t_match else path.stem
        found.append(
            {
                "id": doc_id,
                "title": title,
                "area": area,
                "status": s_match.group(1).strip() if s_match else "unknown",
                "updated": d_match.group(1).strip() if d_match else "-",
                "rel_path": str(rel),
                "full_path": str(path),
            }
        )
    return found


def scan_requirements(root: Path) -> List[str]:
    req_path = root / "docs" / "01-product" / "REQUIREMENTS.md"
    if not req_path.is_file():
        return []
    text = req_path.read_text(encoding="utf-8")
    return sorted(set(re.findall(r"`(REQ-[A-Z]+-\d+)`", text)))


def load_repo(root: Path) -> Dict[str, Any]:
    return {
        "state": load_json(root / "state" / "project_state.json"),
        "phases": load_json(root / "work" / "phases.json")["phases"],
        "epics": load_json(root / "work" / "epics.json")["epics"],
        "stories": load_json(root / "work" / "stories.json")["stories"],
        "tasks": load_json(root / "work" / "tasks.json")["tasks"],
        "tech_stack": load_json(root / "docs" / "05-tech-stack" / "tech_stack.json")["technologies"],
        "adrs": scan_adrs(root),
        "workflows": scan_workflows(root),
        "planning": scan_planning_docs(root),
        "specs": scan_specs(root),
        "requirements": scan_requirements(root),
    }


def detect_cycles(tasks: List[Dict[str, Any]]) -> List[str]:
    graph: Dict[str, List[str]] = {t["id"]: list(t.get("depends_on", [])) for t in tasks}
    visiting: Set[str] = set()
    visited: Set[str] = set()
    errors: List[str] = []

    def dfs(node: str, trail: List[str]) -> None:
        if node in visiting:
            cycle = " -> ".join(trail[trail.index(node) :] + [node])
            errors.append(f"Circular task dependency detected: {cycle}")
            return
        if node in visited:
            return
        visiting.add(node)
        for dep in graph.get(node, []):
            if dep in graph:
                dfs(dep, trail + [dep])
        visiting.remove(node)
        visited.add(node)

    for task_id in graph:
        if task_id not in visited:
            dfs(task_id, [task_id])
    return errors


def validate_repo(root: Path) -> List[str]:
    errors: List[str] = []

    for required in (
        root / "AGENTS.md",
        root / "state" / "project_state.json",
        root / "state" / "HANDOFF.md",
        root / "state" / "SESSION_LOG.md",
        root / "work" / "phases.json",
        root / "work" / "epics.json",
        root / "work" / "stories.json",
        root / "work" / "tasks.json",
        root / "docs" / "00-governance" / "DEFINITION_OF_READY_DONE.md",
        root / "docs" / "00-governance" / "dod_checklist.json",
        root / "docs" / "00-governance" / "workflows" / "README.md",
        root / "docs" / "01-product" / "planning" / "README.md",
        root / "docs" / "01-product" / "planning" / "PLAN_TEMPLATE.md",
        root / "docs" / "01-product" / "planning" / "USER_STORY_DETAIL_TEMPLATE.md",
        root / "docs" / "01-product" / "planning" / "SCENARIO_TEMPLATE.md",
        root / "docs" / "05-tech-stack" / "tech_stack.json",
        root / "docs" / "06-specs-contracts" / "README.md",
        root / "docs" / "packs" / "README.md",
        root / "src" / "README.md",
    ):
        if not required.is_file():
            errors.append(f"Missing required file: {required.relative_to(root)}")
    if errors:
        return errors

    try:
        data = load_repo(root)
        dod_data = load_json(root / "docs" / "00-governance" / "dod_checklist.json")
    except Exception as exc:
        return [f"Failed to load canonical JSON: {exc}"]

    dod_levels = dod_data.get("levels", {})
    for lvl in DOD_LEVELS:
        if lvl not in dod_levels or not dod_levels[lvl].get("items"):
            errors.append(f"dod_checklist.json missing non-empty level '{lvl}'")

    phases = data["phases"]
    epics = data["epics"]
    stories = data["stories"]
    tasks = data["tasks"]
    techs = data["tech_stack"]
    adrs = data["adrs"]
    specs = data["specs"]
    state = data["state"]

    def check_unique(items: List[Dict[str, Any]], label: str) -> Dict[str, Dict[str, Any]]:
        seen: Dict[str, Dict[str, Any]] = {}
        for item in items:
            item_id = item.get("id")
            if not item_id or not isinstance(item_id, str):
                errors.append(f"{label} entry missing string 'id': {item}")
                continue
            if item_id in seen:
                errors.append(f"Duplicate {label} ID: {item_id}")
            seen[item_id] = item
        return seen

    phase_map = check_unique(phases, "phase")
    epic_map = check_unique(epics, "epic")
    story_map = check_unique(stories, "story")
    task_map = check_unique(tasks, "task")
    tech_map = check_unique(techs, "tech")
    adr_ids = {a["id"] for a in adrs}
    if len(adr_ids) != len(adrs):
        errors.append("Duplicate ADR ID found in docs/04-adr/")
    spec_ids = {sp["id"] for sp in specs}
    if len(spec_ids) != len(specs):
        errors.append("Duplicate SPEC ID found in docs/06-specs-contracts/")
    planning = data["planning"]
    plan_ids = {p["id"] for p in planning["plans"]}
    if len(plan_ids) != len(planning["plans"]):
        errors.append("Duplicate PLAN ID found in docs/01-product/planning/plans/")
    scenario_ids = {sc["id"] for sc in planning["scenarios"]}
    if len(scenario_ids) != len(planning["scenarios"]):
        errors.append("Duplicate SCN ID found in docs/01-product/planning/scenarios/")

    def check_spec_refs(entity_id: str, refs: List[str]) -> None:
        for ref in refs:
            if (ref.startswith("docs/") or ref.startswith("src/")) and not (root / ref).exists():
                errors.append(f"{entity_id} references missing path '{ref}'")

    for p in phases:
        if p.get("status") not in PHASE_STATUSES:
            errors.append(f"Phase {p['id']} has invalid status '{p.get('status')}'")

    epics_by_phase: Dict[str, List[Dict[str, Any]]] = {pid: [] for pid in phase_map}
    for e in epics:
        if e.get("status") not in EPIC_STATUSES:
            errors.append(f"Epic {e['id']} has invalid status '{e.get('status')}'")
        if e.get("priority") not in PRIORITIES:
            errors.append(f"Epic {e['id']} has invalid priority '{e.get('priority')}'")
        pid = e.get("phase_id")
        if pid not in phase_map:
            errors.append(f"Epic {e['id']} references unknown phase_id '{pid}'")
        else:
            epics_by_phase[pid].append(e)

    stories_by_epic: Dict[str, List[Dict[str, Any]]] = {eid: [] for eid in epic_map}
    ac_to_story: Dict[str, str] = {}
    for s in stories:
        sid = s["id"]
        if s.get("status") not in STORY_STATUSES:
            errors.append(f"Story {sid} has invalid status '{s.get('status')}'")
        if s.get("priority") not in PRIORITIES:
            errors.append(f"Story {sid} has invalid priority '{s.get('priority')}'")
        eid = s.get("epic_id")
        if eid not in epic_map:
            errors.append(f"Story {sid} references unknown epic_id '{eid}'")
        else:
            stories_by_epic[eid].append(s)

        check_spec_refs(f"Story {sid}", s.get("spec_refs", []))
        if s.get("detail_doc") and not (root / s["detail_doc"]).is_file():
            errors.append(f"Story {sid} detail_doc does not exist: '{s['detail_doc']}'")
        for scn_ref in s.get("scenario_refs", []):
            if scn_ref not in scenario_ids:
                errors.append(f"Story {sid} references unknown scenario '{scn_ref}'")
        for adr_ref in s.get("adr_refs", []):
            if adr_ref not in adr_ids:
                errors.append(f"Story {sid} references unknown ADR '{adr_ref}'")

        acs = s.get("acceptance_criteria", [])
        if not acs:
            errors.append(f"Story {sid} must define at least one acceptance criterion (AC-*)")
        for ac in acs:
            ac_id = ac.get("id")
            if not ac_id:
                errors.append(f"Story {sid} has an acceptance criterion missing 'id'")
                continue
            if ac_id in ac_to_story:
                errors.append(f"Duplicate AC ID: {ac_id}")
            ac_to_story[ac_id] = sid
            ac_status = ac.get("status")
            if ac_status not in AC_STATUSES:
                errors.append(f"AC {ac_id} has invalid status '{ac_status}'")
            if ac_status == "waived":
                if not str(ac.get("waiver_reason", "")).strip() or not str(ac.get("waived_by", "")).strip():
                    errors.append(
                        f"AC {ac_id} is 'waived' and must specify non-empty 'waiver_reason' and 'waived_by'"
                    )
            if s.get("status") == "done" and ac_status not in {"pass", "waived"}:
                errors.append(f"Story {sid} cannot be 'done' while AC {ac_id} is '{ac_status}'")

    tasks_by_story: Dict[str, List[Dict[str, Any]]] = {sid: [] for sid in story_map}
    for t in tasks:
        tid = t["id"]
        if t.get("status") not in TASK_STATUSES:
            errors.append(f"Task {tid} has invalid status '{t.get('status')}'")
        if t.get("priority") not in PRIORITIES:
            errors.append(f"Task {tid} has invalid priority '{t.get('priority')}'")
        sid = t.get("story_id")
        if sid not in story_map:
            errors.append(f"Task {tid} references unknown story_id '{sid}'")
        else:
            tasks_by_story[sid].append(t)
        check_spec_refs(f"Task {tid}", t.get("spec_refs", []))
        for ac_ref in t.get("ac_refs", []):
            if ac_ref not in ac_to_story:
                errors.append(f"Task {tid} references unknown AC '{ac_ref}'")
            elif ac_to_story[ac_ref] != sid:
                errors.append(
                    f"Task {tid} (story {sid}) references AC {ac_ref} belonging to {ac_to_story[ac_ref]}"
                )
        for dep in t.get("depends_on", []):
            if dep not in task_map:
                errors.append(f"Task {tid} depends_on unknown task '{dep}'")
        for adr_ref in t.get("adr_refs", []):
            if adr_ref not in adr_ids:
                errors.append(f"Task {tid} references unknown ADR '{adr_ref}'")

        if t.get("status") == "done":
            if t.get("blockers"):
                errors.append(f"Task {tid} cannot be 'done' with open blockers: {t['blockers']}")
            for dep in t.get("depends_on", []):
                if dep in task_map and task_map[dep].get("status") != "done":
                    errors.append(
                        f"Task {tid} cannot be 'done' while dependency {dep} is '{task_map[dep].get('status')}'"
                    )
            if t.get("dod_verified") is not True:
                errors.append(f"Task {tid} cannot be 'done' without 'dod_verified': true")

    errors.extend(detect_cycles(tasks))

    for sid, story in story_map.items():
        if story.get("status") == "done":
            for child_t in tasks_by_story.get(sid, []):
                if child_t.get("status") not in {"done", "cancelled"}:
                    errors.append(
                        f"Story {sid} cannot be 'done' while task {child_t['id']} is '{child_t.get('status')}'"
                    )

    for eid, epic in epic_map.items():
        if epic.get("status") == "done":
            for child in stories_by_epic.get(eid, []):
                if child.get("status") not in {"done", "cancelled"}:
                    errors.append(
                        f"Epic {eid} cannot be 'done' while story {child['id']} is '{child.get('status')}'"
                    )

    for pid, phase in phase_map.items():
        if phase.get("status") == "done":
            for child in epics_by_phase.get(pid, []):
                if child.get("status") not in {"done", "cancelled"}:
                    errors.append(
                        f"Phase {pid} cannot be 'done' while epic {child['id']} is '{child.get('status')}'"
                    )

    for tech_id, tech in tech_map.items():
        if tech.get("category") not in TECH_CATEGORIES:
            errors.append(f"Tech {tech_id} has invalid category '{tech.get('category')}'")
        if tech.get("status") not in TECH_STATUSES:
            errors.append(f"Tech {tech_id} has invalid status '{tech.get('status')}'")
        for adr_ref in tech.get("adr_refs", []):
            if adr_ref not in adr_ids:
                errors.append(f"Tech {tech_id} references unknown ADR '{adr_ref}'")

    current = state.get("current", {})
    if current.get("phase_id") and current["phase_id"] not in phase_map:
        errors.append(f"project_state.current.phase_id '{current['phase_id']}' not found")
    if current.get("epic_id") and current["epic_id"] not in epic_map:
        errors.append(f"project_state.current.epic_id '{current['epic_id']}' not found")
    if current.get("story_id") and current["story_id"] not in story_map:
        errors.append(f"project_state.current.story_id '{current['story_id']}' not found")
    if current.get("task_id") and current["task_id"] not in task_map:
        errors.append(f"project_state.current.task_id '{current['task_id']}' not found")

    return errors


def collect_warnings(root: Path) -> List[str]:
    warnings: List[str] = []
    if validate_repo(root):
        return warnings
    data = load_repo(root)
    today = dt.date.today().isoformat()

    # 1. Approved/accepted docs still containing TBD or YYYY-MM-DD placeholders
    checked_docs: List[Tuple[str, str, str, str]] = []
    for sp in data["specs"]:
        checked_docs.append((sp["id"], sp["status"], sp["full_path"], "approved"))
    for pl in data["planning"]["plans"]:
        checked_docs.append((pl["id"], pl["status"], pl["full_path"], "approved"))
    for sc in data["planning"]["scenarios"]:
        checked_docs.append((sc["id"], sc["status"], sc["full_path"], "approved"))
    for adr in data["adrs"]:
        checked_docs.append((adr["id"], adr["status"], adr["full_path"], "accepted"))
    for doc_id, status, fpath, strict_status in checked_docs:
        if status == strict_status:
            text = Path(fpath).read_text(encoding="utf-8")
            if "TBD" in text or "YYYY-MM-DD" in text:
                warnings.append(f"{doc_id} is '{status}' but still contains placeholder text (TBD/YYYY-MM-DD)")

    # 2. Trial tech left unresolved after PH-03 (G1) is done
    ph3 = next((p for p in data["phases"] if p["id"] == "PH-03"), None)
    if ph3 and ph3.get("status") == "done":
        for tech in data["tech_stack"]:
            if tech.get("status") == "trial":
                warnings.append(f"Tech {tech['id']} ({tech['name']}) is still 'trial' after PH-03 (G1) completed")

    # 3. Expired AC waivers
    for s in data["stories"]:
        for ac in s.get("acceptance_criteria", []):
            exp = ac.get("waiver_expires")
            if ac.get("status") == "waived" and exp and str(exp) < today:
                warnings.append(f"AC {ac['id']} waiver expired on {exp}")

    # 4. Zero-dep secret pattern scan across canonical repo folders
    for folder in ("docs", "state", "work", "src"):
        base = root / folder
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in {".md", ".json", ".yaml", ".yml", ".py", ".ts", ".js", ".env"}:
                continue
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for label, pat in SECRET_PATTERNS:
                if pat.search(content):
                    warnings.append(f"Potential secret ({label}) detected in {path.relative_to(root)}")

    return warnings


def compute_metrics(data: Dict[str, Any]) -> Dict[str, Tuple[int, int]]:
    phases = data["phases"]
    epics = [e for e in data["epics"] if e["status"] != "cancelled"]
    stories = [s for s in data["stories"] if s["status"] != "cancelled"]
    acs = [ac for s in stories for ac in s.get("acceptance_criteria", [])]
    tasks = [t for t in data["tasks"] if t["status"] != "cancelled"]
    return {
        "phases": (sum(1 for p in phases if p["status"] == "done"), len(phases)),
        "epics": (sum(1 for e in epics if e["status"] == "done"), len(epics)),
        "stories": (sum(1 for s in stories if s["status"] == "done"), len(stories)),
        "acs": (sum(1 for a in acs if a["status"] in {"pass", "waived"}), len(acs)),
        "tasks": (sum(1 for t in tasks if t["status"] == "done"), len(tasks)),
    }


def analyze_traceability(data: Dict[str, Any]) -> Dict[str, Any]:
    reqs = data["requirements"]
    epics = data["epics"]
    stories = [s for s in data["stories"] if s["status"] != "cancelled"]
    tasks = [t for t in data["tasks"] if t["status"] != "cancelled"]
    epic_req_refs: Set[str] = {r for e in epics for r in e.get("req_refs", [])}
    tasks_by_story: Dict[str, List[Dict[str, Any]]] = {}
    covered_acs: Set[str] = set()
    for t in tasks:
        tasks_by_story.setdefault(t["story_id"], []).append(t)
        covered_acs.update(t.get("ac_refs", []))

    uncovered_reqs = [r for r in reqs if r not in epic_req_refs]
    stories_without_tasks = [s["id"] for s in stories if not tasks_by_story.get(s["id"])]
    acs_total = [ac for s in stories for ac in s.get("acceptance_criteria", [])]
    acs_without_task = [ac["id"] for ac in acs_total if ac["id"] not in covered_acs]
    acs_without_test = [ac["id"] for ac in acs_total if not str(ac.get("test_ref", "")).strip()]
    orphan_tasks = [t["id"] for t in tasks if not t.get("ac_refs")]

    return {
        "reqs_total": len(reqs),
        "reqs_covered": len(reqs) - len(uncovered_reqs),
        "uncovered_reqs": uncovered_reqs,
        "stories_without_tasks": stories_without_tasks,
        "acs_total": len(acs_total),
        "acs_with_task": len(acs_total) - len(acs_without_task),
        "acs_without_task": acs_without_task,
        "acs_with_test": len(acs_total) - len(acs_without_test),
        "acs_without_test": acs_without_test,
        "orphan_tasks": orphan_tasks,
    }


def render_status_md(data: Dict[str, Any]) -> str:
    state = data["state"]
    current = state.get("current", {})
    metrics = compute_metrics(data)
    packs = ", ".join(f"`{p}`" for p in state["project"].get("active_packs", [])) or "_none_"
    lines: List[str] = [
        "# Project Status Dashboard",
        "",
        "> **AUTO-GENERATED** by `python3 scripts/sdd.py sync`. Do **not** edit manually — update `work/*.json` and `state/project_state.json`, then re-run `sync`.",
        "",
        f"- **Project:** `{state['project']['name']}`",
        f"- **Stage:** `{state['project']['stage']}`",
        f"- **Active Packs:** {packs}",
        f"- **Active Focus:** `{current.get('phase_id', '-')}` (Gate `{current.get('gate_id', '-')}`) → `{current.get('epic_id', '-')}` → `{current.get('story_id', '-')}` → `{current.get('task_id', '-')}`",
        f"- **Focus Note:** {current.get('focus', '-')}",
        f"- **Last Updated By:** {state.get('last_session', {}).get('agent', 'unknown')} (`{state.get('last_session', {}).get('timestamp', '-')}`)",
        "",
        "## Overall Progress",
        "| Level | Progress |",
        "| :--- | :--- |",
        f"| **Phases** | `{progress_bar(*metrics['phases'])}` |",
        f"| **Epics** | `{progress_bar(*metrics['epics'])}` |",
        f"| **User Stories** | `{progress_bar(*metrics['stories'])}` |",
        f"| **Acceptance Criteria** | `{progress_bar(*metrics['acs'])}` |",
        f"| **Tasks** | `{progress_bar(*metrics['tasks'])}` |",
        "",
    ]

    blockers = state.get("blockers", [])
    if blockers:
        lines.extend(
            [
                "## Open Blockers",
                "| ID | Severity | Owner | Title | Unblock Action |",
                "| :--- | :--- | :--- | :--- | :--- |",
            ]
        )
        for b in blockers:
            lines.append(
                f"| `{b['id']}` | `{b['severity']}` | `{b['owner']}` | {b['title']} | {b['unblock_action']} |"
            )
        lines.append("")

    epics_by_phase: Dict[str, List[Dict[str, Any]]] = {}
    for e in data["epics"]:
        epics_by_phase.setdefault(e["phase_id"], []).append(e)
    stories_by_epic: Dict[str, List[Dict[str, Any]]] = {}
    for s in data["stories"]:
        stories_by_epic.setdefault(s["epic_id"], []).append(s)
    tasks_by_story: Dict[str, List[Dict[str, Any]]] = {}
    for t in data["tasks"]:
        tasks_by_story.setdefault(t["story_id"], []).append(t)

    lines.append("## Phase Summary")
    lines.extend(["| Phase | Gate | Name | Status | Owner | Epics |", "| :--- | :--- | :--- | :--- | :--- | :--- |"])
    for p in sorted(data["phases"], key=lambda x: x.get("order", 0)):
        pe = epics_by_phase.get(p["id"], [])
        done_e = sum(1 for e in pe if e["status"] == "done")
        lines.append(
            f"| `{p['id']}` | `{p.get('gate', '-')}` | {p['name']} | `{STATUS_BADGE[p['status']]}` | `{p['owner']}` | {done_e}/{len(pe)} |"
        )
    lines.append("")

    lines.append("## Detailed Hierarchy (Phase → Epic → Story → AC → Task)")
    for p in sorted(data["phases"], key=lambda x: x.get("order", 0)):
        lines.extend(["", f"### {p['id']} ({p.get('gate', '-')}) — {p['name']} [`{STATUS_BADGE[p['status']]}`]"])
        for e in epics_by_phase.get(p["id"], []):
            lines.extend(["", f"#### {e['id']} — {e['title']} (`{STATUS_BADGE[e['status']]}`, `{e['priority']}`)"])
            for s in stories_by_epic.get(e["id"], []):
                acs = s.get("acceptance_criteria", [])
                ac_done = sum(1 for a in acs if a["status"] in {"pass", "waived"})
                lines.append(
                    f"- **`{s['id']}`** {s['title']} — `{STATUS_BADGE[s['status']]}` · ACs `{ac_done}/{len(acs)}` · Est `{s.get('estimate', '-')}`"
                )
                for ac in acs:
                    lines.append(
                        f"  - AC `{ac['id']}` [`{STATUS_BADGE[ac['status']]}`]: Given {ac['given']}; when {ac['when']}; then {ac['then']}"
                    )
                for t in tasks_by_story.get(s["id"], []):
                    dep_txt = f" · deps: {', '.join(t['depends_on'])}" if t.get("depends_on") else ""
                    blk_txt = f" · blockers: {', '.join(t['blockers'])}" if t.get("blockers") else ""
                    dod_txt = " · DoD✓" if t.get("dod_verified") else ""
                    own_txt = f" · claimed: {t['claimed_by']}" if t.get("claimed_by") else ""
                    lines.append(
                        f"  - Task `{t['id']}` [`{STATUS_BADGE[t['status']]}`] ({t['priority']}, `{t['owner']}`): {t['title']}{dep_txt}{blk_txt}{own_txt}{dod_txt}"
                    )
    lines.append("")
    return "\n".join(lines)


def render_adr_index_md(adrs: List[Dict[str, str]]) -> str:
    lines = [
        "# 04 — Architecture Decision Records (ADRs)",
        "",
        "> **AUTO-GENERATED** by `python3 scripts/sdd.py sync`. Create new ADRs with `python3 scripts/sdd.py new-adr \"<title>\"` and follow [ADR_TEMPLATE.md](ADR_TEMPLATE.md).",
        "",
        "| ID | Title | Status | Date | Owner |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for a in adrs:
        lines.append(f"| [`{a['id']}`]({a['filename']}) | {a['title']} | `{a['status']}` | `{a['date']}` | `{a['owner']}` |")
    lines.append("")
    return "\n".join(lines)


def render_tech_stack_md(data: Dict[str, Any]) -> str:
    techs = data["tech_stack"]
    lines = [
        "# Technology Stack Registry",
        "",
        "> **AUTO-GENERATED** by `python3 scripts/sdd.py sync` from [`tech_stack.json`](tech_stack.json). Follow [DEPENDENCY_POLICY.md](DEPENDENCY_POLICY.md) before adding or changing any technology.",
        "",
        "| ID | Technology | Category | Version | Status | Purpose | ADRs | Owner |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for t in techs:
        adrs = ", ".join(f"`{a}`" for a in t.get("adr_refs", [])) or "—"
        lines.append(
            f"| `{t['id']}` | **{t['name']}** | `{t['category']}` | `{t['version']}` | `{t['status'].upper()}` | {t['purpose']} | {adrs} | `{t.get('owner', '-')}` |"
        )
    lines.append("")
    return "\n".join(lines)


def render_planning_index_md(planning: Dict[str, List[Dict[str, str]]]) -> str:
    lines = [
        "# Pre-Development Planning Index",
        "",
        "> **AUTO-GENERATED** by `python3 scripts/sdd.py sync`. Create items with `new-plan`, `new-story-doc`, and `new-scenario`. See [README.md](README.md).",
        "",
        "## Delivery / Feature Plans (`PLAN-*`)",
    ]
    if planning["plans"]:
        lines.extend(["| ID | Title | Status | Updated |", "| :--- | :--- | :--- | :--- |"])
        for p in planning["plans"]:
            lines.append(f"| [`{p['id']}`]({p['rel_path']}) | {p['title']} | `{p['status']}` | `{p['updated']}` |")
    else:
        lines.append("_No plans created yet. Run `python3 scripts/sdd.py new-plan \"<title>\"`._")

    lines.extend(["", "## Detailed User Story Dossiers (`US-*`)"])
    if planning["stories"]:
        lines.extend(["| ID | Title | Status | Updated |", "| :--- | :--- | :--- | :--- |"])
        for s in planning["stories"]:
            lines.append(f"| [`{s['id']}`]({s['rel_path']}) | {s['title']} | `{s['status']}` | `{s['updated']}` |")
    else:
        lines.append("_No detailed story dossiers created yet. Run `python3 scripts/sdd.py new-story-doc <US-ID> \"<title>\"`._")

    lines.extend(["", "## Behavioral Scenarios (`SCN-*`)"])
    if planning["scenarios"]:
        lines.extend(["| ID | Story | Type | Title | Status | Updated |", "| :--- | :--- | :--- | :--- | :--- | :--- |"])
        for sc in planning["scenarios"]:
            lines.append(
                f"| [`{sc['id']}`]({sc['rel_path']}) | `{sc['story']}` | `{sc['type']}` | {sc['title']} | `{sc['status']}` | `{sc['updated']}` |"
            )
    else:
        lines.append("_No scenarios created yet. Run `python3 scripts/sdd.py new-scenario \"<title>\" --story <US-ID>`._")
    lines.append("")
    return "\n".join(lines)


def render_specs_index_md(specs: List[Dict[str, str]]) -> str:
    lines = [
        "# Technical Specifications Index (`SPEC-*`)",
        "",
        "> **AUTO-GENERATED** by `python3 scripts/sdd.py sync`. Create specs with `python3 scripts/sdd.py new-spec \"<title>\" --area backend|frontend|shared|api|db`.",
        "",
    ]
    if specs:
        lines.extend(["| ID | Area | Title | Status | Updated |", "| :--- | :--- | :--- | :--- | :--- |"])
        for sp in specs:
            lines.append(
                f"| [`{sp['id']}`]({sp['rel_path']}) | `{sp['area']}` | {sp['title']} | `{sp['status']}` | `{sp['updated']}` |"
            )
    else:
        lines.append("_No technical specs created yet. Run `python3 scripts/sdd.py new-spec \"<title>\" --area backend`._")
    lines.append("")
    return "\n".join(lines)


def render_traceability_md(data: Dict[str, Any]) -> str:
    tr = analyze_traceability(data)
    lines = [
        "# Bidirectional Traceability Matrix",
        "",
        "> **AUTO-GENERATED** by `python3 scripts/sdd.py sync`. Run `python3 scripts/sdd.py trace` for terminal summary.",
        "",
        "## Coverage Summary",
        "| Metric | Coverage |",
        "| :--- | :--- |",
        f"| **`REQ-*` mapped to `EPIC-*`** | `{progress_bar(tr['reqs_covered'], tr['reqs_total'])}` |",
        f"| **`AC-*` covered by `TASK-*`** | `{progress_bar(tr['acs_with_task'], tr['acs_total'])}` |",
        f"| **`AC-*` linked to `test_ref`** | `{progress_bar(tr['acs_with_test'], tr['acs_total'])}` |",
        "",
        "## Story → Dossier / Scenarios / ACs / Tasks / Tests",
        "| Story | Status | Detail Doc | Scenarios | ACs | Tasks | ACs w/ Test |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    tasks_by_story: Dict[str, List[str]] = {}
    for t in data["tasks"]:
        tasks_by_story.setdefault(t["story_id"], []).append(t["id"])
    for s in data["stories"]:
        acs = s.get("acceptance_criteria", [])
        tested = sum(1 for a in acs if str(a.get("test_ref", "")).strip())
        doc = f"`{Path(s['detail_doc']).name}`" if s.get("detail_doc") else "—"
        scns = ", ".join(f"`{x}`" for x in s.get("scenario_refs", [])) or "—"
        tsks = ", ".join(f"`{x}`" for x in tasks_by_story.get(s["id"], [])) or "—"
        lines.append(
            f"| `{s['id']}` | `{STATUS_BADGE[s['status']]}` | {doc} | {scns} | {len(acs)} | {tsks} | {tested}/{len(acs)} |"
        )
    lines.extend(["", "## Coverage Gaps / Orphans"])
    lines.append(f"- **Unmapped `REQ-*`:** {', '.join(f'`{x}`' for x in tr['uncovered_reqs']) or 'none'}")
    lines.append(f"- **Stories without `TASK-*`:** {', '.join(f'`{x}`' for x in tr['stories_without_tasks']) or 'none'}")
    lines.append(f"- **`AC-*` without `TASK-*`:** {', '.join(f'`{x}`' for x in tr['acs_without_task']) or 'none'}")
    lines.append(f"- **Orphan `TASK-*` (no `ac_refs`):** {', '.join(f'`{x}`' for x in tr['orphan_tasks']) or 'none'}")
    lines.append("")
    return "\n".join(lines)


def sync_repo(root: Path, check_only: bool = False) -> List[str]:
    data = load_repo(root)
    targets = {
        root / "STATUS.md": render_status_md(data),
        root / "TRACEABILITY.md": render_traceability_md(data),
        root / "docs" / "04-adr" / "README.md": render_adr_index_md(data["adrs"]),
        root / "docs" / "05-tech-stack" / "TECH_STACK.md": render_tech_stack_md(data),
        root / "docs" / "01-product" / "planning" / "INDEX.md": render_planning_index_md(data["planning"]),
        root / "docs" / "06-specs-contracts" / "INDEX.md": render_specs_index_md(data["specs"]),
    }
    drifted: List[str] = []
    for path, content in targets.items():
        current = path.read_text(encoding="utf-8") if path.is_file() else None
        if current != content:
            rel = str(path.relative_to(root))
            if check_only:
                drifted.append(rel)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    return drifted


def cmd_resume(root: Path) -> int:
    data = load_repo(root)
    state = data["state"]
    current = state.get("current", {})
    metrics = compute_metrics(data)
    print(f"=== SDD RESUME: {state['project']['name']} ===")
    print(f"Stage:  {state['project']['stage']}")
    print(
        f"Active: {current.get('phase_id')} (Gate {current.get('gate_id')}) -> "
        f"{current.get('epic_id')} -> {current.get('story_id')} -> {current.get('task_id')}"
    )
    print(f"Focus:  {current.get('focus')}")
    print("")
    print("Progress:")
    for key, label in (("phases", "Phases "), ("epics", "Epics  "), ("stories", "Stories"), ("acs", "ACs    "), ("tasks", "Tasks  ")):
        print(f"  {label}: {progress_bar(*metrics[key])}")
    blockers = state.get("blockers", [])
    if blockers:
        print("\nOpen Blockers:")
        for b in blockers:
            print(f"  - [{b['id']}] ({b['severity']}, {b['owner']}) {b['title']}")
            print(f"    Unblock: {b['unblock_action']}")
    actions = state.get("next_actions", [])
    if actions:
        print("\nNext Actions:")
        for idx, act in enumerate(actions, 1):
            print(f"  {idx}. {act}")
    last = state.get("last_session", {})
    print(f"\nLast Session: {last.get('timestamp', '-')} by {last.get('agent', '-')}")
    print(f"Summary:      {last.get('summary', '-')}")
    print("\nRead next: AGENTS.md, state/HANDOFF.md | Workflows: python3 scripts/sdd.py workflow")
    return 0


def cmd_status(root: Path) -> int:
    data = load_repo(root)
    metrics = compute_metrics(data)
    print(f"Project: {data['state']['project']['name']}")
    for key in ("phases", "epics", "stories", "acs", "tasks"):
        print(f"  {key.capitalize():8s}: {progress_bar(*metrics[key])}")
    print("\nPhases:")
    for p in sorted(data["phases"], key=lambda x: x.get("order", 0)):
        print(f"  {p['id']} [{p.get('gate', '-')}] {STATUS_BADGE[p['status']]:11s} {p['name']}")
    return 0


def cmd_next(root: Path) -> int:
    data = load_repo(root)
    tasks = data["tasks"]
    task_map = {t["id"]: t for t in tasks}
    ready: List[Dict[str, Any]] = []
    blocked_list: List[Dict[str, Any]] = []
    for t in tasks:
        if t["status"] not in {"todo", "in_progress"}:
            continue
        deps_ok = all(task_map.get(d, {}).get("status") == "done" for d in t.get("depends_on", []))
        if deps_ok and not t.get("blockers"):
            ready.append(t)
        elif t["status"] == "todo":
            blocked_list.append(t)
    ready.sort(key=lambda x: (0 if x["status"] == "in_progress" else 1, PRIORITIES.get(x["priority"], 9), x["id"]))
    if ready:
        print("Ready / Active Tasks:")
        for t in ready[:5]:
            print(f"  - {t['id']} [{t['status']}] ({t['priority']}, {t['story_id']}): {t['title']}")
    else:
        print("No unblocked ready tasks right now.")
        if blocked_list:
            print("Next blocked/dependent tasks:")
            for t in sorted(blocked_list, key=lambda x: x["id"])[:3]:
                reason = []
                if t.get("blockers"):
                    reason.append("blockers=" + ",".join(t["blockers"]))
                unmet = [d for d in t.get("depends_on", []) if task_map.get(d, {}).get("status") != "done"]
                if unmet:
                    reason.append("waiting_on=" + ",".join(unmet))
                print(f"  - {t['id']} ({t['story_id']}): {t['title']} [{'; '.join(reason)}]")
    return 0


def cmd_find(root: Path, query: str, limit: int = 25) -> int:
    needle = query.strip().lower()
    if not needle:
        print("Provide a non-empty search query.", file=sys.stderr)
        return 1
    skip_dirs = {".git", "__pycache__", "node_modules", ".venv", "venv"}
    exts = {".md", ".json", ".yaml", ".yml", ".py", ".mdc"}
    path_hits: List[str] = []
    line_hits: List[Tuple[str, int, str]] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in skip_dirs for part in path.parts):
            continue
        if path.suffix.lower() not in exts:
            continue
        rel = str(path.relative_to(root))
        if needle in rel.lower():
            path_hits.append(rel)
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for idx, line in enumerate(lines, 1):
            if needle in line.lower():
                snippet = line.strip()
                if len(snippet) > 110:
                    snippet = snippet[:107] + "..."
                line_hits.append((rel, idx, snippet))
                break  # one representative line per file for crisp scanning
    if not path_hits and not line_hits:
        print(f"No matches for '{query}'.")
        return 1
    print(f"=== SDD FIND: '{query}' ===")
    if path_hits:
        print("Matching paths:")
        for rel in path_hits[:limit]:
            print(f"  - {rel}")
    if line_hits:
        print("Matching content:")
        for rel, lineno, snippet in line_hits[:limit]:
            print(f"  - {rel}:{lineno}  {snippet}")
        if len(line_hits) > limit:
            print(f"  ... ({len(line_hits) - limit} more files matched)")
    return 0


IMPACT_RULES: List[Tuple[Tuple[str, ...], str, List[str]]] = [
    (
        ("docs/01-product/PRD", "docs/01-product/REQUIREMENTS", "docs/01-product/RISK_REGISTER", "docs/01-product/DECISIONS_QUEUE"),
        "Product scope / requirements / risks",
        ["work/epics.json", "work/stories.json", "TRACEABILITY.md"],
    ),
    (
        ("docs/01-product/planning/",),
        "Plans, detailed user stories, or scenarios",
        ["work/stories.json (detail_doc/scenario_refs)", "work/tasks.json", "docs/01-product/planning/INDEX.md"],
    ),
    (
        ("docs/02-architecture/", "docs/03-patterns-principles/", "docs/04-adr/"),
        "Architecture / patterns / decisions",
        ["docs/04-adr/README.md", "docs/05-tech-stack/tech_stack.json", "docs/06-specs-contracts/"],
    ),
    (
        ("docs/05-tech-stack/",),
        "Tech stack or dependencies",
        ["docs/04-adr/ (backing ADR-*)", "docs/05-tech-stack/TECH_STACK.md"],
    ),
    (
        ("docs/06-specs-contracts/",),
        "Specs or API/event/DB contracts",
        ["docs/06-specs-contracts/INDEX.md", "work/stories.json", "work/tasks.json", "TRACEABILITY.md"],
    ),
    (
        ("src/",),
        "Application source code (backend/frontend/shared)",
        ["docs/06-specs-contracts/specs/", "work/tasks.json", "work/stories.json (AC-*)", "docs/08-testing-quality/TEST_MATRIX.md"],
    ),
    (
        ("docs/07-security-compliance/",),
        "Security, auth, secrets, or privacy",
        ["docs/07-security-compliance/THREAT_MODEL_STRIDE.md", "work/tasks.json"],
    ),
    (
        ("docs/09-delivery-cicd/", "docs/10-operations-sre/", ".github/workflows/"),
        "CI/CD, IaC, SRE, runbooks, or FinOps",
        ["docs/10-operations-sre/PRODUCTION_READINESS_CHECKLIST.md", "work/tasks.json"],
    ),
    (
        ("scripts/sdd.py", "AGENTS.md", "CLAUDE.md", ".cursor/", ".github/copilot-instructions.md", "docs/00-governance/", "Makefile"),
        "SDD tooling / CLI / rules / governance",
        ["README.md", "docs/README.md", "docs/08-testing-quality/TEST_MATRIX.md", "CHANGELOG.md", "tests/test_sdd.py"],
    ),
]


def detect_changed_files(root: Path) -> List[str]:
    if not (root / ".git").exists():
        return []
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return []
    if proc.returncode != 0:
        return []
    files: List[str] = []
    for line in proc.stdout.splitlines():
        if len(line) < 4:
            continue
        entry = line[3:].strip()
        if " -> " in entry:
            entry = entry.split(" -> ", 1)[1].strip()
        files.append(entry)
    return sorted(set(files))


def cmd_impact(root: Path, paths: Optional[List[str]] = None) -> int:
    changed = sorted(set(paths)) if paths else detect_changed_files(root)
    print("=== SDD PER-CHANGE IMPACT AUDIT ===")
    if not changed:
        print("No uncommitted changes detected (pass file paths explicitly to preview impact).")
        drifted = sync_repo(root, check_only=True) if not validate_repo(root) else []
        print(f"Auto-generated docs: {'up to date' if not drifted else 'DRIFTED -> ' + ', '.join(drifted)}")
        return 0

    print(f"Changed files ({len(changed)}):")
    for rel in changed[:30]:
        print(f"  - {rel}")
    if len(changed) > 30:
        print(f"  ... ({len(changed) - 30} more)")

    matched_categories: List[Tuple[str, List[str]]] = []
    for prefixes, label, targets in IMPACT_RULES:
        if any(rel.startswith(p) for rel in changed for p in prefixes):
            matched_categories.append((label, targets))

    if matched_categories:
        print("\nRelated Files To Update / Verify (per AGENTS.md §4):")
        for label, targets in matched_categories:
            print(f"  - {label}:")
            for target in targets:
                print(f"      -> {target}")

    changed_set = set(changed)
    work_touched = any(p.startswith("work/") for p in changed_set)
    handoff_touched = "state/HANDOFF.md" in changed_set
    state_touched = "state/project_state.json" in changed_set
    log_touched = "state/SESSION_LOG.md" in changed_set
    drifted = sync_repo(root, check_only=True) if not validate_repo(root) else ["(validation errors)"]

    print("\nMandatory Per-Change Sync Checklist:")
    print(f"  [{'OK  ' if work_touched else 'TODO'}] work/*.json updated (add/update US-*, AC-*, TASK-* statuses)")
    print(f"  [{'OK  ' if handoff_touched else 'TODO'}] state/HANDOFF.md updated")
    print(f"  [{'OK  ' if state_touched and log_touched else 'TODO'}] state/project_state.json & SESSION_LOG.md checkpointed (run sdd.py checkpoint)")
    print(f"  [{'OK  ' if not drifted else 'TODO'}] Auto-generated .md files synced ({', '.join(drifted) or 'all 6 up to date'})")
    return 0


def cmd_trace(root: Path) -> int:
    data = load_repo(root)
    tr = analyze_traceability(data)
    print(f"=== SDD TRACEABILITY: {data['state']['project']['name']} ===")
    print(f"  REQ -> EPIC : {progress_bar(tr['reqs_covered'], tr['reqs_total'])}")
    print(f"  AC  -> TASK : {progress_bar(tr['acs_with_task'], tr['acs_total'])}")
    print(f"  AC  -> TEST : {progress_bar(tr['acs_with_test'], tr['acs_total'])}")
    print(f"  Unmapped REQs          : {', '.join(tr['uncovered_reqs']) or 'none'}")
    print(f"  Stories without tasks  : {', '.join(tr['stories_without_tasks']) or 'none'}")
    print(f"  ACs without task       : {', '.join(tr['acs_without_task']) or 'none'}")
    print(f"  Orphan tasks (no ACs)  : {', '.join(tr['orphan_tasks']) or 'none'}")
    print("\nFull matrix: TRACEABILITY.md")
    return 0


def cmd_context(root: Path, task_id: str) -> int:
    data = load_repo(root)
    task = next((t for t in data["tasks"] if t["id"] == task_id), None)
    if not task:
        print(f"Task '{task_id}' not found.", file=sys.stderr)
        return 1
    story = next((s for s in data["stories"] if s["id"] == task["story_id"]), {})
    epic = next((e for e in data["epics"] if e["id"] == story.get("epic_id")), {})
    phase = next((p for p in data["phases"] if p["id"] == epic.get("phase_id")), {})
    adr_map = {a["id"]: a for a in data["adrs"]}
    scn_map = {sc["id"]: sc for sc in data["planning"]["scenarios"]}

    print(f"=== AI CONTEXT PACK: {task['id']} ===")
    print(f"Title:    {task['title']}")
    print(f"Status:   {task['status']} | Priority: {task['priority']} | Owner: {task['owner']}")
    print(f"Chain:    {phase.get('id', '-')} ({phase.get('gate', '-')}) -> {epic.get('id', '-')} -> {story.get('id', '-')}")
    if task.get("claimed_by"):
        print(f"Claimed:  {task['claimed_by']} (branch: {task.get('branch', '-')})")
    print(f"\nStory ({story.get('id', '-')}): {story.get('title', '-')}")
    print(f"  {story.get('statement', '-')}")
    print("\nCovered Acceptance Criteria:")
    for ac in story.get("acceptance_criteria", []):
        if ac["id"] in task.get("ac_refs", []):
            print(f"  - [{ac['id']}] ({ac['status']}) Given {ac['given']}; when {ac['when']}; then {ac['then']}")
    print("\nRead These Files First (Minimal Focused Context):")
    print("  - AGENTS.md")
    if story.get("detail_doc"):
        print(f"  - {story['detail_doc']}")
    for scn_id in story.get("scenario_refs", []):
        if scn_id in scn_map:
            print(f"  - {scn_map[scn_id]['repo_path']} ({scn_id})")
    for ref in sorted(set(task.get("spec_refs", []) + story.get("spec_refs", []))):
        print(f"  - {ref}")
    for adr_id in sorted(set(task.get("adr_refs", []) + story.get("adr_refs", []))):
        if adr_id in adr_map:
            print(f"  - docs/04-adr/{adr_map[adr_id]['filename']} ({adr_id}: {adr_map[adr_id]['title']})")
    approved_techs = [t["name"] for t in data["tech_stack"] if t["status"] == "approved"]
    print(f"\nApproved Techs ({len(approved_techs)}): {', '.join(approved_techs)}")
    packs = data["state"]["project"].get("active_packs", [])
    if packs:
        print(f"Active Domain Packs: {', '.join(f'docs/packs/{p}/README.md' for p in packs)}")
    return 0


def cmd_start(root: Path, task_id: str, agent: str, branch: Optional[str] = None) -> int:
    tasks_path = root / "work" / "tasks.json"
    stories_path = root / "work" / "stories.json"
    epics_path = root / "work" / "epics.json"
    phases_path = root / "work" / "phases.json"
    state_path = root / "state" / "project_state.json"

    tasks_data = load_json(tasks_path)
    task_map = {t["id"]: t for t in tasks_data["tasks"]}
    task = task_map.get(task_id)
    if not task:
        print(f"Task '{task_id}' not found.", file=sys.stderr)
        return 1
    unmet = [d for d in task.get("depends_on", []) if task_map.get(d, {}).get("status") != "done"]
    if unmet:
        print(f"Cannot start {task_id}: waiting on dependencies {unmet}", file=sys.stderr)
        return 1
    if task.get("blockers"):
        print(f"Cannot start {task_id}: open blockers {task['blockers']}", file=sys.stderr)
        return 1

    ts = now_iso()
    task["status"] = "in_progress"
    task["claimed_by"] = agent
    task["claimed_at"] = ts
    if branch:
        task["branch"] = branch
    task["updated_at"] = ts
    save_json(tasks_path, tasks_data)

    stories = load_json(stories_path)["stories"]
    epics = load_json(epics_path)["epics"]
    phases = load_json(phases_path)["phases"]
    story = next((s for s in stories if s["id"] == task["story_id"]), {})
    epic = next((e for e in epics if e["id"] == story.get("epic_id")), {})
    phase = next((p for p in phases if p["id"] == epic.get("phase_id")), {})

    state = load_json(state_path)
    state["current"] = {
        "phase_id": phase.get("id", ""),
        "gate_id": phase.get("gate", ""),
        "epic_id": epic.get("id", ""),
        "story_id": story.get("id", ""),
        "task_id": task_id,
        "focus": task["title"],
    }
    save_json(state_path, state)
    sync_repo(root)
    print(f"Started {task_id} (claimed by {agent}).")
    return 0


def cmd_complete(root: Path, task_id: str) -> int:
    tasks_path = root / "work" / "tasks.json"
    tasks_data = load_json(tasks_path)
    task_map = {t["id"]: t for t in tasks_data["tasks"]}
    task = task_map.get(task_id)
    if not task:
        print(f"Task '{task_id}' not found.", file=sys.stderr)
        return 1
    unmet = [d for d in task.get("depends_on", []) if task_map.get(d, {}).get("status") != "done"]
    if unmet:
        print(f"Cannot complete {task_id}: waiting on dependencies {unmet}", file=sys.stderr)
        return 1
    if task.get("blockers"):
        print(f"Cannot complete {task_id}: open blockers {task['blockers']}", file=sys.stderr)
        return 1
    for ref in task.get("spec_refs", []):
        if (ref.startswith("docs/") or ref.startswith("src/")) and not (root / ref).exists():
            print(f"Cannot complete {task_id}: missing spec_ref '{ref}'", file=sys.stderr)
            return 1

    task["status"] = "done"
    task["dod_verified"] = True
    task["updated_at"] = now_iso()
    save_json(tasks_path, tasks_data)
    errs = validate_repo(root)
    if errs:
        print("Validation errors after update:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    sync_repo(root)
    print(f"Completed {task_id} (dod_verified=true) and synced views.")
    return 0


def cmd_block(root: Path, task_id: str, blocker_id: str, reason: str, owner: str, severity: str = "medium") -> int:
    tasks_path = root / "work" / "tasks.json"
    state_path = root / "state" / "project_state.json"
    tasks_data = load_json(tasks_path)
    task = next((t for t in tasks_data["tasks"] if t["id"] == task_id), None)
    if not task:
        print(f"Task '{task_id}' not found.", file=sys.stderr)
        return 1
    task["status"] = "blocked"
    task.setdefault("blockers", [])
    if blocker_id not in task["blockers"]:
        task["blockers"].append(blocker_id)
    task["updated_at"] = now_iso()
    save_json(tasks_path, tasks_data)

    state = load_json(state_path)
    state.setdefault("blockers", [])
    if not any(b["id"] == blocker_id for b in state["blockers"]):
        state["blockers"].append(
            {
                "id": blocker_id,
                "title": reason,
                "severity": severity,
                "owner": owner,
                "unblock_action": f"Resolve blocker to resume {task_id}.",
            }
        )
    save_json(state_path, state)
    sync_repo(root)
    print(f"Blocked {task_id} on {blocker_id} and synced views.")
    return 0


def cmd_init(
    root: Path,
    name: str,
    slug: str,
    summary: str,
    packs: Optional[List[str]] = None,
    clean_backlog: bool = False,
    confirm: bool = False,
) -> int:
    selected = [p.strip() for p in (packs or []) if p.strip()]
    invalid = [p for p in selected if p not in VALID_PACKS]
    if invalid:
        print(f"Invalid pack(s): {', '.join(invalid)}. Valid: {', '.join(VALID_PACKS)}", file=sys.stderr)
        return 1
    if clean_backlog and not confirm:
        print("Refusing --clean-backlog without --yes confirmation.", file=sys.stderr)
        return 1

    state_path = root / "state" / "project_state.json"
    state = load_json(state_path)
    state["project"] = {
        "name": name,
        "slug": slug,
        "summary": summary,
        "stage": "discovery",
        "repository_mode": "project",
        "active_packs": selected,
    }
    state["blockers"] = []
    state["next_actions"] = [
        "Run WF-03 Stage A: fill docs/01-product/PRD_TEMPLATE.md, REQUIREMENTS.md, and RISK_REGISTER.md.",
        "Run WF-09: create pre-dev PLAN-*, detailed US-* dossiers, and SCN-* scenarios.",
        "Run WF-03 Stage B: update C4 architecture, FMEA, ADRs, and tech_stack.json.",
    ]
    state["last_session"] = {
        "timestamp": now_iso(),
        "agent": "sdd.py init",
        "summary": f"Initialized project '{name}' from SDD template (packs: {', '.join(selected) or 'none'}).",
        "verification": "python3 scripts/sdd.py doctor",
    }

    if clean_backlog:
        ts = now_iso()
        save_json(
            root / "work" / "phases.json",
            {
                "schema_version": "1.0.0",
                "phases": [
                    {
                        "id": "PH-01",
                        "order": 1,
                        "gate": "G0",
                        "name": "Discovery & Product Framing",
                        "status": "in_progress",
                        "owner": "project-owner",
                        "objective": "Define PRD, scope, KPIs, REQ-* catalog, and initial risks.",
                        "exit_criteria": ["PRD approved", "REQ-* baseline defined", "Risks logged"],
                        "deliverables": ["docs/01-product/"],
                    }
                ],
            },
        )
        save_json(
            root / "work" / "epics.json",
            {
                "schema_version": "1.0.0",
                "epics": [
                    {
                        "id": "EPIC-001",
                        "phase_id": "PH-01",
                        "title": "Product Discovery & Baseline",
                        "status": "in_progress",
                        "priority": "P0",
                        "owner": "project-owner",
                        "summary": f"Initial discovery and planning for {name}.",
                        "req_refs": [],
                    }
                ],
            },
        )
        save_json(
            root / "work" / "stories.json",
            {
                "schema_version": "1.0.0",
                "stories": [
                    {
                        "id": "US-001",
                        "epic_id": "EPIC-001",
                        "title": "Complete Product Discovery & PRD",
                        "status": "in_progress",
                        "priority": "P0",
                        "estimate": 3,
                        "statement": f"As a project owner of {name}, I want a signed-off PRD and requirements baseline so that architecture and specs solve the right problem.",
                        "spec_refs": ["docs/01-product/PRD_TEMPLATE.md"],
                        "adr_refs": [],
                        "acceptance_criteria": [
                            {
                                "id": "AC-001-01",
                                "given": "Discovery workshop completed",
                                "when": "PRD and REQUIREMENTS.md are finalized",
                                "then": "Problem, personas, KPIs, non-goals, and REQ-* IDs are approved.",
                                "status": "pending",
                                "test_ref": "",
                            }
                        ],
                    }
                ],
            },
        )
        save_json(
            root / "work" / "tasks.json",
            {
                "schema_version": "1.0.0",
                "tasks": [
                    {
                        "id": "TASK-001",
                        "story_id": "US-001",
                        "ac_refs": ["AC-001-01"],
                        "title": "Fill PRD, REQUIREMENTS.md, DECISIONS_QUEUE.md, and RISK_REGISTER.md",
                        "status": "todo",
                        "dod_verified": False,
                        "priority": "P0",
                        "owner": "project-owner",
                        "spec_refs": ["docs/01-product/PRD_TEMPLATE.md"],
                        "adr_refs": [],
                        "depends_on": [],
                        "blockers": [],
                        "files": ["docs/01-product/"],
                        "updated_at": ts,
                    }
                ],
            },
        )
        state["current"] = {
            "phase_id": "PH-01",
            "gate_id": "G0",
            "epic_id": "EPIC-001",
            "story_id": "US-001",
            "task_id": "TASK-001",
            "focus": f"Complete Discovery & PRD for {name}",
        }

    save_json(state_path, state)
    sync_repo(root)
    print(f"Initialized project '{name}' (packs: {', '.join(selected) or 'none'}, clean_backlog={clean_backlog}).")
    return 0


def audit_dod(root: Path, level: str, item_id: Optional[str] = None) -> Tuple[int, List[str]]:
    dod = load_json(root / "docs" / "00-governance" / "dod_checklist.json")
    if level not in dod["levels"]:
        return 1, [f"Unknown DoD level '{level}'. Choose from: {', '.join(DOD_LEVELS)}"]
    entry = dod["levels"][level]
    out: List[str] = [f"=== DoD: {entry['title']} ==="]
    for item in entry["items"]:
        tag = "AUTO" if item["enforcement"] == "auto" else "MANUAL"
        out.append(f"  [{item['id']}] ({tag}) {item['text']}")
    if not item_id:
        return 0, out

    data = load_repo(root)
    adr_ids = {a["id"] for a in data["adrs"]}
    checks: List[Tuple[bool, str]] = []
    out.append(f"\nLive Audit for {item_id}:")

    if level == "task":
        t = next((x for x in data["tasks"] if x["id"] == item_id), None)
        if not t:
            return 1, out + [f"  FAIL: Task '{item_id}' not found."]
        task_map = {x["id"]: x for x in data["tasks"]}
        unmet = [d for d in t.get("depends_on", []) if task_map.get(d, {}).get("status") != "done"]
        checks.append((not unmet, f"Dependencies done (waiting on: {', '.join(unmet) or 'none'})"))
        checks.append((not t.get("blockers"), f"No open blockers ({', '.join(t.get('blockers', [])) or 'none'})"))
        missing_specs = [r for r in t.get("spec_refs", []) if (r.startswith("docs/") or r.startswith("src/")) and not (root / r).exists()]
        checks.append((not missing_specs, f"spec_refs exist ({', '.join(missing_specs) or 'all ok'})"))
        missing_adrs = [a for a in t.get("adr_refs", []) if a not in adr_ids]
        checks.append((not missing_adrs, f"adr_refs exist ({', '.join(missing_adrs) or 'all ok'})"))
        checks.append((t.get("dod_verified") is True, f"dod_verified is true (current: {t.get('dod_verified')})"))
    elif level == "story":
        s = next((x for x in data["stories"] if x["id"] == item_id), None)
        if not s:
            return 1, out + [f"  FAIL: Story '{item_id}' not found."]
        pending_acs = [a["id"] for a in s.get("acceptance_criteria", []) if a["status"] not in {"pass", "waived"}]
        checks.append((not pending_acs, f"All ACs pass/waived (remaining: {', '.join(pending_acs) or 'none'})"))
        open_tasks = [t["id"] for t in data["tasks"] if t["story_id"] == item_id and t["status"] not in {"done", "cancelled"}]
        checks.append((not open_tasks, f"All child tasks done (remaining: {', '.join(open_tasks) or 'none'})"))
    elif level == "epic":
        e = next((x for x in data["epics"] if x["id"] == item_id), None)
        if not e:
            return 1, out + [f"  FAIL: Epic '{item_id}' not found."]
        open_stories = [s["id"] for s in data["stories"] if s["epic_id"] == item_id and s["status"] not in {"done", "cancelled"}]
        checks.append((not open_stories, f"All child stories done (remaining: {', '.join(open_stories) or 'none'})"))
    elif level == "phase":
        p = next((x for x in data["phases"] if x["id"] == item_id), None)
        if not p:
            return 1, out + [f"  FAIL: Phase '{item_id}' not found."]
        open_epics = [e["id"] for e in data["epics"] if e["phase_id"] == item_id and e["status"] not in {"done", "cancelled"}]
        checks.append((not open_epics, f"All child epics done (remaining: {', '.join(open_epics) or 'none'})"))
        drifted = sync_repo(root, check_only=True)
        checks.append((not drifted, f"Generated docs synced (drifted: {', '.join(drifted) or 'none'})"))
    else:
        out.append("  INFO: Automated ID audit is supported for task, story, epic, and phase.")
        return 0, out

    failed = False
    for ok, msg in checks:
        out.append(f"  [{'PASS' if ok else 'FAIL'}] {msg}")
        if not ok:
            failed = True
    return (1 if failed else 0), out


def cmd_workflow(root: Path, name: Optional[str] = None) -> int:
    workflows = scan_workflows(root)
    if not workflows:
        print("No workflows found in docs/00-governance/workflows/", file=sys.stderr)
        return 1
    if not name:
        print("Available SDD Workflows (docs/00-governance/workflows/):")
        for wf in workflows:
            print(f"  - {wf['slug']:36s} {wf['title']}")
        print("\nRun: python3 scripts/sdd.py workflow <slug-or-number>  (e.g., 'workflow 04')")
        return 0
    needle = name.lower()
    matches = [wf for wf in workflows if needle in wf["slug"].lower() or needle in wf["title"].lower()]
    if not matches:
        print(f"No workflow matching '{name}'.", file=sys.stderr)
        return 1
    print(Path(matches[0]["full_path"]).read_text(encoding="utf-8"))
    return 0


def cmd_doctor(root: Path) -> int:
    checks: List[Tuple[bool, str, bool]] = []
    for rel in (
        "AGENTS.md",
        "CLAUDE.md",
        ".github/copilot-instructions.md",
        ".cursor/rules/sdd.mdc",
        "state/project_state.json",
        "state/HANDOFF.md",
        "state/SESSION_LOG.md",
        "docs/README.md",
        "docs/00-governance/DEFINITION_OF_READY_DONE.md",
        "docs/00-governance/dod_checklist.json",
        "docs/00-governance/workflows/README.md",
        "docs/01-product/DECISIONS_QUEUE.md",
        "docs/01-product/planning/README.md",
        "docs/01-product/planning/PLAN_TEMPLATE.md",
        "docs/01-product/planning/USER_STORY_DETAIL_TEMPLATE.md",
        "docs/01-product/planning/SCENARIO_TEMPLATE.md",
        "docs/06-specs-contracts/README.md",
        "docs/06-specs-contracts/contracts/openapi.template.yaml",
        "docs/06-specs-contracts/contracts/event.schema.json",
        "docs/10-operations-sre/FINOPS_AND_COST_GUARDRAILS.md",
        "docs/packs/README.md",
        "docs/schemas/README.md",
        "docs/schemas/work_items.schema.json",
        "docs/schemas/tech_stack.schema.json",
        "src/README.md",
        "src/shared/README.md",
        ".editorconfig",
        ".gitattributes",
        "CODEOWNERS",
        "CHANGELOG.md",
        ".env.example",
        ".github/workflows/sdd-gates.yml",
        ".github/PULL_REQUEST_TEMPLATE.md",
        "Makefile",
    ):
        checks.append(((root / rel).is_file(), f"File present: {rel}", True))

    for rel_dir in ("src/backend", "src/frontend", "src/shared"):
        checks.append(((root / rel_dir).is_dir(), f"Directory present: {rel_dir}/", True))

    wfs = scan_workflows(root)
    checks.append((len(wfs) >= 9, f"Workflow playbooks present: {len(wfs)} (>=9 expected)", True))

    errs = validate_repo(root)
    checks.append((not errs, f"SDD validation: {len(errs)} error(s)", True))

    warnings = collect_warnings(root) if not errs else []
    checks.append((not warnings, f"Anti-rot / secret scan warnings: {len(warnings)}", False))

    drifted = sync_repo(root, check_only=True) if not errs else ["(skipped due to validation errors)"]
    checks.append((not drifted, f"Generated docs freshness: {', '.join(drifted) or 'up to date'}", True))

    checks.append(((root / ".git").exists(), "Git repository initialized (.git) [optional]", False))

    print("=== SDD DOCTOR ===")
    hard_fail = False
    for ok, label, required in checks:
        status = "OK  " if ok else ("FAIL" if required else "WARN")
        if not ok and required:
            hard_fail = True
        print(f"  [{status}] {label}")
    if errs:
        print("\nValidation details:")
        for e in errs:
            print(f"  - {e}")
    if warnings:
        print("\nWarnings:")
        for w in warnings:
            print(f"  - {w}")
    return 1 if hard_fail else 0


def cmd_checkpoint(
    root: Path,
    agent: str,
    summary: str,
    focus: Optional[str] = None,
    next_action: Optional[List[str]] = None,
) -> int:
    state_path = root / "state" / "project_state.json"
    log_path = root / "state" / "SESSION_LOG.md"
    state = load_json(state_path)
    ts = now_iso()

    if focus:
        state["current"]["focus"] = focus
    if next_action:
        state["next_actions"] = next_action
    state["last_session"] = {
        "timestamp": ts,
        "agent": agent,
        "summary": summary,
        "verification": "python3 scripts/sdd.py sync && python3 scripts/sdd.py validate",
    }
    save_json(state_path, state)

    cur = state.get("current", {})
    entry = (
        f"\n## {ts} — {agent}\n"
        f"- **Phase / Task:** `{cur.get('phase_id', '-')}` / `{cur.get('epic_id', '-')}` / `{cur.get('task_id', '-')}`\n"
        f"- **Summary:** {summary}\n"
        f"- **Focus:** {cur.get('focus', '-')}\n"
    )
    existing = log_path.read_text(encoding="utf-8")
    marker = "\n---\n"
    if marker in existing:
        head, tail = existing.split(marker, 1)
        updated = head + marker + entry + tail
    else:
        updated = existing.rstrip() + "\n" + entry
    log_path.write_text(updated, encoding="utf-8")

    errs = validate_repo(root)
    if errs:
        print("Checkpoint saved state/log, but validation failed:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    sync_repo(root)
    print(f"Checkpoint recorded ({ts}) and generated docs synced.")
    return 0


def next_number(directory: Path, prefix: str) -> int:
    highest = 0
    pattern = re.compile(rf"^{re.escape(prefix)}-(\d+)")
    if directory.is_dir():
        for p in directory.rglob(f"{prefix}-*.md"):
            m = pattern.match(p.name)
            if m:
                highest = max(highest, int(m.group(1)))
    return highest + 1


def scaffold_doc(
    root: Path,
    kind: str,
    title: str,
    story_id: Optional[str] = None,
    area: Optional[str] = None,
) -> Path:
    today = dt.date.today().isoformat()
    slug = slugify(title)
    if kind == "adr":
        target_dir = root / "docs" / "04-adr"
        num = next_number(target_dir, "ADR")
        doc_id = f"ADR-{num:04d}"
        out = target_dir / f"{doc_id}-{slug}.md"
        tpl = (target_dir / "ADR_TEMPLATE.md").read_text(encoding="utf-8")
        content = (
            tpl.replace("ADR-NNNN: Short Imperative Decision Title", f"{doc_id}: {title}")
            .replace("`ADR-NNNN`", f"`{doc_id}`")
            .replace("`YYYY-MM-DD`", f"`{today}`")
        )
    elif kind == "spec":
        spec_base = root / "docs" / "06-specs-contracts"
        target_dir = spec_base / "specs" / area if area else spec_base / "specs"
        target_dir.mkdir(parents=True, exist_ok=True)
        num = next_number(spec_base, "SPEC")
        doc_id = f"SPEC-{num:04d}"
        out = target_dir / f"{doc_id}-{slug}.md"
        tpl = (spec_base / "SPEC_TEMPLATE.md").read_text(encoding="utf-8")
        content = (
            tpl.replace("SPEC-NNNN: Feature / Subsystem Specification Title", f"{doc_id}: {title}")
            .replace("`SPEC-NNNN`", f"`{doc_id}`")
            .replace("`YYYY-MM-DD`", f"`{today}`")
        )
    elif kind == "runbook":
        target_dir = root / "docs" / "10-operations-sre"
        num = next_number(target_dir, "RB")
        doc_id = f"RB-{num:04d}"
        out = target_dir / f"{doc_id}-{slug}.md"
        tpl = (target_dir / "RUNBOOK_TEMPLATE.md").read_text(encoding="utf-8")
        content = (
            tpl.replace("RB-NNNN: Operational Runbook Title", f"{doc_id}: {title}")
            .replace("`RB-NNNN`", f"`{doc_id}`")
            .replace("`YYYY-MM-DD`", f"`{today}`")
        )
    elif kind == "plan":
        plan_base = root / "docs" / "01-product" / "planning"
        target_dir = plan_base / "plans"
        target_dir.mkdir(parents=True, exist_ok=True)
        num = next_number(target_dir, "PLAN")
        doc_id = f"PLAN-{num:04d}"
        out = target_dir / f"{doc_id}-{slug}.md"
        tpl = (plan_base / "PLAN_TEMPLATE.md").read_text(encoding="utf-8")
        content = (
            tpl.replace("PLAN-NNNN: Pre-Development Delivery / Feature Plan Title", f"{doc_id}: {title}")
            .replace("`PLAN-NNNN`", f"`{doc_id}`")
            .replace("`YYYY-MM-DD`", f"`{today}`")
        )
    elif kind == "story-doc":
        if not story_id:
            raise ValueError("story_id is required for story-doc scaffolding")
        plan_base = root / "docs" / "01-product" / "planning"
        target_dir = plan_base / "stories"
        target_dir.mkdir(parents=True, exist_ok=True)
        out = target_dir / f"{story_id}-{slug}.md"
        tpl = (plan_base / "USER_STORY_DETAIL_TEMPLATE.md").read_text(encoding="utf-8")
        content = (
            tpl.replace("US-NNN: Detailed User Story Title", f"{story_id}: {title}")
            .replace("`US-NNN`", f"`{story_id}`")
            .replace("`YYYY-MM-DD`", f"`{today}`")
        )
    elif kind == "scenario":
        plan_base = root / "docs" / "01-product" / "planning"
        target_dir = plan_base / "scenarios"
        target_dir.mkdir(parents=True, exist_ok=True)
        num = next_number(target_dir, "SCN")
        doc_id = f"SCN-{num:04d}"
        out = target_dir / f"{doc_id}-{slug}.md"
        tpl = (plan_base / "SCENARIO_TEMPLATE.md").read_text(encoding="utf-8")
        content = (
            tpl.replace("SCN-NNNN: Behavioral Scenario Title", f"{doc_id}: {title}")
            .replace("`SCN-NNNN`", f"`{doc_id}`")
            .replace("`US-NNN`", f"`{story_id or 'US-NNN'}`")
            .replace("`YYYY-MM-DD`", f"`{today}`")
        )
    else:
        raise ValueError(f"Unsupported scaffold kind: {kind}")

    out.write_text(content, encoding="utf-8")
    return out


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Agent-portable Spec-Driven Development CLI (v1.0)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("resume", help="Print concise session-resume briefing for any AI agent")
    sub.add_parser("status", help="Print hierarchical completion summary")
    sub.add_parser("next", help="Recommend next unblocked task (or explain what is blocked)")
    sub.add_parser("trace", help="Report bidirectional traceability coverage and gaps")
    sub.add_parser("doctor", help="Run full SDD environment health self-check")

    imp_p = sub.add_parser("impact", help="Audit changed files and list every related .json/.md file to update")
    imp_p.add_argument("paths", nargs="*", help="Optional explicit file paths (defaults to git status changes)")

    find_p = sub.add_parser("find", help="Search docs, specs, work items, ADRs, and code by keyword or ID")
    find_p.add_argument("query", help="Keyword or ID (e.g., rollback, TASK-006, STRIDE)")

    val_p = sub.add_parser("validate", help="Validate JSON state, IDs, cross-refs, cycles, and DoD invariants")
    val_p.add_argument("--strict", action="store_true", help="Treat anti-rot and secret warnings as errors")

    sync_p = sub.add_parser("sync", help="Regenerate STATUS.md, TRACEABILITY.md, and doc indexes")
    sync_p.add_argument("--check", action="store_true", help="Fail if generated files are out of date")

    ctx_p = sub.add_parser("context", help="Print minimal focused AI context bundle for a task")
    ctx_p.add_argument("task_id", help="Task ID (e.g., TASK-006)")

    start_p = sub.add_parser("start", help="Claim and start a task (checks DoR)")
    start_p.add_argument("task_id")
    start_p.add_argument("--agent", required=True)
    start_p.add_argument("--branch")

    comp_p = sub.add_parser("complete", help="Mark a task done with dod_verified=true (checks DoD)")
    comp_p.add_argument("task_id")

    blk_p = sub.add_parser("block", help="Mark a task blocked and record blocker in project_state.json")
    blk_p.add_argument("task_id")
    blk_p.add_argument("--id", dest="blocker_id", required=True)
    blk_p.add_argument("--reason", required=True)
    blk_p.add_argument("--owner", required=True)
    blk_p.add_argument("--severity", default="medium", choices=("low", "medium", "high", "critical"))

    init_p = sub.add_parser("init", help="Initialize this SDD template for a new project")
    init_p.add_argument("--name", required=True)
    init_p.add_argument("--slug", required=True)
    init_p.add_argument("--summary", required=True)
    init_p.add_argument("--packs", help="Comma-separated packs: ai-agent,web-saas,embedded-edge,data-ml")
    init_p.add_argument("--clean-backlog", action="store_true", help="Reset work/*.json to a clean Day-1 backlog")
    init_p.add_argument("--yes", action="store_true", help="Confirm destructive --clean-backlog reset")

    dod_p = sub.add_parser("dod", help="Show DoD checklist and optionally audit a specific ID")
    dod_p.add_argument("level", choices=DOD_LEVELS, help="Artifact level")
    dod_p.add_argument("item_id", nargs="?", help="Optional ID (e.g., TASK-006, US-004, PH-02)")

    wf_p = sub.add_parser("workflow", help="List SDD workflows or print a specific playbook")
    wf_p.add_argument("name", nargs="?", help="Optional workflow number or keyword")

    cp_p = sub.add_parser("checkpoint", help="Record session checkpoint to state/ and sync views")
    cp_p.add_argument("--agent", required=True)
    cp_p.add_argument("--summary", required=True)
    cp_p.add_argument("--focus")
    cp_p.add_argument("--next", dest="next_actions", action="append")

    for name in ("new-adr", "new-runbook", "new-plan"):
        p = sub.add_parser(name, help=f"Scaffold a new {name.split('-')[1].upper()} document")
        p.add_argument("title")

    sp_p = sub.add_parser("new-spec", help="Scaffold a new SPEC-* document under docs/06-specs-contracts/specs/")
    sp_p.add_argument("title")
    sp_p.add_argument("--area", choices=SPEC_AREAS, help="Optional spec area folder")

    sd_p = sub.add_parser("new-story-doc", help="Scaffold a detailed User Story dossier")
    sd_p.add_argument("story_id")
    sd_p.add_argument("title")

    sc_p = sub.add_parser("new-scenario", help="Scaffold a behavioral Scenario (SCN-*)")
    sc_p.add_argument("title")
    sc_p.add_argument("--story", dest="story_id")
    return parser


def main(argv: Optional[List[str]] = None, root: Optional[Path] = None) -> int:
    repo_root = root or ROOT
    args = build_parser().parse_args(argv)

    if args.command == "resume":
        return cmd_resume(repo_root)
    if args.command == "status":
        return cmd_status(repo_root)
    if args.command == "next":
        return cmd_next(repo_root)
    if args.command == "trace":
        return cmd_trace(repo_root)
    if args.command == "impact":
        return cmd_impact(repo_root, args.paths)
    if args.command == "find":
        return cmd_find(repo_root, args.query)
    if args.command == "context":
        return cmd_context(repo_root, args.task_id)
    if args.command == "start":
        return cmd_start(repo_root, args.task_id, args.agent, args.branch)
    if args.command == "complete":
        return cmd_complete(repo_root, args.task_id)
    if args.command == "block":
        return cmd_block(repo_root, args.task_id, args.blocker_id, args.reason, args.owner, args.severity)
    if args.command == "init":
        packs = args.packs.split(",") if args.packs else []
        return cmd_init(repo_root, args.name, args.slug, args.summary, packs, args.clean_backlog, args.yes)
    if args.command == "doctor":
        return cmd_doctor(repo_root)
    if args.command == "workflow":
        return cmd_workflow(repo_root, args.name)
    if args.command == "dod":
        rc, lines = audit_dod(repo_root, args.level, args.item_id)
        for line in lines:
            print(line)
        return rc
    if args.command == "checkpoint":
        return cmd_checkpoint(repo_root, args.agent, args.summary, args.focus, args.next_actions)
    if args.command == "validate":
        errs = validate_repo(repo_root)
        if errs:
            print("SDD VALIDATION FAILED:", file=sys.stderr)
            for err in errs:
                print(f"  - {err}", file=sys.stderr)
            return 1
        warnings = collect_warnings(repo_root)
        if warnings:
            print(f"Warnings ({len(warnings)}):", file=sys.stderr if args.strict else sys.stdout)
            for w in warnings:
                print(f"  - {w}", file=sys.stderr if args.strict else sys.stdout)
            if args.strict:
                return 1
        print("SDD validation passed (0 errors).")
        return 0
    if args.command == "sync":
        errs = validate_repo(repo_root)
        if errs:
            print("Cannot sync while validation fails:", file=sys.stderr)
            for err in errs:
                print(f"  - {err}", file=sys.stderr)
            return 1
        drifted = sync_repo(repo_root, check_only=args.check)
        if args.check and drifted:
            print("Generated files are out of date (run 'python3 scripts/sdd.py sync'):", file=sys.stderr)
            for path in drifted:
                print(f"  - {path}", file=sys.stderr)
            return 1
        if args.check:
            print("Generated SDD docs are up to date.")
        else:
            print(
                "Synced: STATUS.md, TRACEABILITY.md, docs/04-adr/README.md, "
                "docs/05-tech-stack/TECH_STACK.md, docs/01-product/planning/INDEX.md, "
                "docs/06-specs-contracts/INDEX.md"
            )
        return 0
    if args.command in {"new-adr", "new-runbook", "new-plan"}:
        kind = args.command.split("-")[1]
        out = scaffold_doc(repo_root, kind, args.title)
        sync_repo(repo_root)
        print(f"Created {out.relative_to(repo_root)} and synced indexes.")
        return 0
    if args.command == "new-spec":
        out = scaffold_doc(repo_root, "spec", args.title, area=args.area)
        sync_repo(repo_root)
        print(f"Created {out.relative_to(repo_root)} and synced specs INDEX.md.")
        return 0
    if args.command == "new-story-doc":
        out = scaffold_doc(repo_root, "story-doc", args.title, story_id=args.story_id)
        sync_repo(repo_root)
        print(f"Created {out.relative_to(repo_root)} and synced planning INDEX.md.")
        return 0
    if args.command == "new-scenario":
        out = scaffold_doc(repo_root, "scenario", args.title, story_id=args.story_id)
        sync_repo(repo_root)
        print(f"Created {out.relative_to(repo_root)} and synced planning INDEX.md.")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
