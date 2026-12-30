import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import sdd  # noqa: E402


class TestSDDTooling(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = Path(tempfile.mkdtemp(prefix="sdd_test_"))
        self.repo = self.tmpdir / "repo"
        shutil.copytree(ROOT, self.repo, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmpdir)

    def test_validate_current_repo_passes(self) -> None:
        self.assertEqual(sdd.validate_repo(ROOT), [])

    def test_sync_check_detects_drift(self) -> None:
        sdd.sync_repo(self.repo)
        self.assertEqual(sdd.sync_repo(self.repo, check_only=True), [])
        status_file = self.repo / "STATUS.md"
        status_file.write_text(status_file.read_text(encoding="utf-8") + "\nmanual edit\n", encoding="utf-8")
        drifted = sdd.sync_repo(self.repo, check_only=True)
        self.assertIn("STATUS.md", drifted)

    def test_story_done_requires_passed_or_waived_acs(self) -> None:
        stories_path = self.repo / "work" / "stories.json"
        data = json.loads(stories_path.read_text(encoding="utf-8"))
        for story in data["stories"]:
            if story["id"] == "US-004":
                story["status"] = "done"
        stories_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        errs = sdd.validate_repo(self.repo)
        self.assertTrue(any("US-004" in e and "AC-004-01" in e for e in errs))

    def test_waived_ac_requires_reason_and_approver(self) -> None:
        stories_path = self.repo / "work" / "stories.json"
        data = json.loads(stories_path.read_text(encoding="utf-8"))
        for story in data["stories"]:
            if story["id"] == "US-004":
                story["acceptance_criteria"][0]["status"] = "waived"
        stories_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        errs = sdd.validate_repo(self.repo)
        self.assertTrue(any("AC-004-01" in e and "waiver_reason" in e for e in errs))

    def test_task_done_requires_dod_verified_and_no_blockers(self) -> None:
        tasks_path = self.repo / "work" / "tasks.json"
        data = json.loads(tasks_path.read_text(encoding="utf-8"))
        for task in data["tasks"]:
            if task["id"] == "TASK-006":
                task["status"] = "done"
                task["dod_verified"] = False
        tasks_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        errs = sdd.validate_repo(self.repo)
        self.assertTrue(any("TASK-006" in e and "open blockers" in e for e in errs))
        self.assertTrue(any("TASK-006" in e and "dod_verified" in e for e in errs))

    def test_detects_missing_spec_ref_file(self) -> None:
        tasks_path = self.repo / "work" / "tasks.json"
        data = json.loads(tasks_path.read_text(encoding="utf-8"))
        data["tasks"][0]["spec_refs"].append("docs/06-specs-contracts/DOES_NOT_EXIST.md")
        tasks_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        errs = sdd.validate_repo(self.repo)
        self.assertTrue(any("DOES_NOT_EXIST.md" in e for e in errs))

    def test_detects_circular_task_dependency(self) -> None:
        tasks_path = self.repo / "work" / "tasks.json"
        data = json.loads(tasks_path.read_text(encoding="utf-8"))
        data["tasks"][0]["depends_on"] = ["TASK-002"]
        tasks_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        errs = sdd.validate_repo(self.repo)
        self.assertTrue(any("Circular task dependency" in e for e in errs))

    def test_detects_unknown_adr_reference(self) -> None:
        tech_path = self.repo / "docs" / "05-tech-stack" / "tech_stack.json"
        data = json.loads(tech_path.read_text(encoding="utf-8"))
        data["technologies"][0]["adr_refs"].append("ADR-9999")
        tech_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        errs = sdd.validate_repo(self.repo)
        self.assertTrue(any("ADR-9999" in e for e in errs))

    def test_dod_audit_workflow_and_doctor(self) -> None:
        rc_ok, lines_ok = sdd.audit_dod(self.repo, "task", "TASK-001")
        self.assertEqual(rc_ok, 0)
        self.assertTrue(any("[PASS]" in ln for ln in lines_ok))

        rc_fail, lines_fail = sdd.audit_dod(self.repo, "task", "TASK-006")
        self.assertEqual(rc_fail, 1)
        self.assertTrue(any("[FAIL]" in ln for ln in lines_fail))

        buf_wf = io.StringIO()
        with redirect_stdout(buf_wf):
            rc_wf = sdd.cmd_workflow(self.repo)
        self.assertEqual(rc_wf, 0)
        self.assertIn("04-feature-delivery", buf_wf.getvalue())

        buf_wf4 = io.StringIO()
        with redirect_stdout(buf_wf4):
            rc_wf4 = sdd.cmd_workflow(self.repo, "04")
        self.assertEqual(rc_wf4, 0)
        self.assertIn("WF-04: End-to-End Feature Delivery", buf_wf4.getvalue())

        sdd.sync_repo(self.repo)
        buf_doc = io.StringIO()
        with redirect_stdout(buf_doc):
            rc_doc = sdd.cmd_doctor(self.repo)
        self.assertEqual(rc_doc, 0)
        self.assertIn("Workflow playbooks present: 9", buf_doc.getvalue())

        rc_plan, lines_plan = sdd.audit_dod(self.repo, "plan")
        self.assertEqual(rc_plan, 0)
        self.assertTrue(any("DOD-PL-01" in ln for ln in lines_plan))
        rc_scn, lines_scn = sdd.audit_dod(self.repo, "scenario")
        self.assertEqual(rc_scn, 0)
        self.assertTrue(any("DOD-SC-01" in ln for ln in lines_scn))

    def test_planning_scaffolding_index_sync_and_ref_validation(self) -> None:
        plan = sdd.scaffold_doc(self.repo, "plan", "MVP Launch Plan")
        story_doc = sdd.scaffold_doc(self.repo, "story-doc", "Define Product Vision", story_id="US-004")
        scn = sdd.scaffold_doc(self.repo, "scenario", "Happy Path Discovery", story_id="US-004")
        self.assertTrue(plan.name.startswith("PLAN-0001-"))
        self.assertTrue(story_doc.name.startswith("US-004-"))
        self.assertTrue(scn.name.startswith("SCN-0001-"))

        sdd.sync_repo(self.repo)
        index_path = self.repo / "docs" / "01-product" / "planning" / "INDEX.md"
        index_text = index_path.read_text(encoding="utf-8")
        self.assertIn("PLAN-0001", index_text)
        self.assertIn("US-004", index_text)
        self.assertIn("SCN-0001", index_text)
        self.assertEqual(sdd.sync_repo(self.repo, check_only=True), [])

        # Link valid detail_doc and scenario_refs -> passes validation
        stories_path = self.repo / "work" / "stories.json"
        data = json.loads(stories_path.read_text(encoding="utf-8"))
        for story in data["stories"]:
            if story["id"] == "US-004":
                story["detail_doc"] = str(story_doc.relative_to(self.repo))
                story["scenario_refs"] = ["SCN-0001"]
        stories_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        self.assertEqual(sdd.validate_repo(self.repo), [])

        # Broken scenario_refs & detail_doc -> caught by validation
        for story in data["stories"]:
            if story["id"] == "US-004":
                story["detail_doc"] = "docs/01-product/planning/stories/US-999-missing.md"
                story["scenario_refs"] = ["SCN-9999"]
        stories_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        errs = sdd.validate_repo(self.repo)
        self.assertTrue(any("US-999-missing.md" in e for e in errs))
        self.assertTrue(any("SCN-9999" in e for e in errs))

        # Drift check detects manual edit to planning INDEX.md
        index_path.write_text(index_text + "\nmanual\n", encoding="utf-8")
        self.assertIn("docs/01-product/planning/INDEX.md", sdd.sync_repo(self.repo, check_only=True))

    def test_checkpoint_updates_state_log_and_syncs(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdd.cmd_checkpoint(
                self.repo,
                agent="TestAgent",
                summary="Verified checkpoint flow",
                focus="Testing handoff",
                next_action=["Step A"],
            )
        self.assertEqual(rc, 0)
        state = json.loads((self.repo / "state" / "project_state.json").read_text(encoding="utf-8"))
        self.assertEqual(state["last_session"]["agent"], "TestAgent")
        self.assertEqual(state["current"]["focus"], "Testing handoff")
        self.assertEqual(state["next_actions"], ["Step A"])
        log_text = (self.repo / "state" / "SESSION_LOG.md").read_text(encoding="utf-8")
        self.assertIn("Verified checkpoint flow", log_text)
        self.assertEqual(sdd.sync_repo(self.repo, check_only=True), [])

    def test_resume_and_next_output(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdd.cmd_resume(self.repo)
        self.assertEqual(rc, 0)
        output = buf.getvalue()
        self.assertIn("SDD RESUME", output)
        self.assertIn("PH-02", output)
        self.assertIn("BLK-001", output)

        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            rc2 = sdd.cmd_next(self.repo)
        self.assertEqual(rc2, 0)
        self.assertIn("TASK-", buf2.getvalue())

    def test_scaffold_adr_spec_runbook(self) -> None:
        adr = sdd.scaffold_doc(self.repo, "adr", "Choose Primary Runtime")
        self.assertTrue(adr.name.startswith("ADR-0003-"))
        self.assertTrue(adr.is_file())
        sdd.sync_repo(self.repo)
        self.assertIn("ADR-0003", (self.repo / "docs" / "04-adr" / "README.md").read_text(encoding="utf-8"))

        spec = sdd.scaffold_doc(self.repo, "spec", "Agent Execution Loop", area="backend")
        self.assertTrue(spec.name.startswith("SPEC-0001-"))
        self.assertEqual(spec.parent.name, "backend")
        self.assertTrue(spec.is_file())
        sdd.sync_repo(self.repo)
        self.assertIn("SPEC-0001", (self.repo / "docs" / "06-specs-contracts" / "INDEX.md").read_text(encoding="utf-8"))

        rb = sdd.scaffold_doc(self.repo, "runbook", "High Error Rate")
        self.assertTrue(rb.name.startswith("RB-0001-"))
        self.assertTrue(rb.is_file())

    def test_context_trace_lifecycle_init_and_warnings(self) -> None:
        # Context pack works
        buf_ctx = io.StringIO()
        with redirect_stdout(buf_ctx):
            self.assertEqual(sdd.cmd_context(self.repo, "TASK-001"), 0)
        self.assertIn("AI CONTEXT PACK: TASK-001", buf_ctx.getvalue())
        self.assertIn("ADR-0001", buf_ctx.getvalue())

        # Traceability matrix & CLI work
        sdd.sync_repo(self.repo)
        buf_tr = io.StringIO()
        with redirect_stdout(buf_tr):
            self.assertEqual(sdd.cmd_trace(self.repo), 0)
        self.assertIn("REQ -> EPIC", buf_tr.getvalue())
        self.assertTrue((self.repo / "TRACEABILITY.md").is_file())

        # Block / start / complete lifecycle on a clean project initialized via sdd.py init
        self.assertEqual(
            sdd.cmd_init(
                self.repo,
                name="DemoApp",
                slug="demo-app",
                summary="Demo app",
                packs=["ai-agent", "web-saas"],
                clean_backlog=True,
                confirm=True,
            ),
            0,
        )
        self.assertEqual(sdd.validate_repo(self.repo), [])
        self.assertEqual(sdd.cmd_start(self.repo, "TASK-001", agent="Claude", branch="feat/TASK-001"), 0)
        tasks = json.loads((self.repo / "work" / "tasks.json").read_text(encoding="utf-8"))["tasks"]
        self.assertEqual(tasks[0]["claimed_by"], "Claude")
        self.assertEqual(tasks[0]["status"], "in_progress")

        self.assertEqual(sdd.cmd_complete(self.repo, "TASK-001"), 0)
        tasks = json.loads((self.repo / "work" / "tasks.json").read_text(encoding="utf-8"))["tasks"]
        self.assertEqual(tasks[0]["status"], "done")
        self.assertTrue(tasks[0]["dod_verified"])

        # Block rejects start
        self.assertEqual(sdd.cmd_block(self.repo, "TASK-001", "BLK-999", "Wait on API", "tech-lead"), 0)
        self.assertEqual(sdd.cmd_start(self.repo, "TASK-001", agent="Antigravity"), 1)

        # Anti-rot warning catches placeholder in approved spec and secret pattern
        spec = sdd.scaffold_doc(self.repo, "spec", "Auth API", area="backend")
        spec.write_text(
            spec.read_text(encoding="utf-8").replace("`draft`", "`approved`") + "\nTBD\n",
            encoding="utf-8",
        )
        (self.repo / "docs" / "secret_leak.md").write_text("key = AKIA" + "1234567890ABCDEF\n", encoding="utf-8")
        warnings = sdd.collect_warnings(self.repo)
        self.assertTrue(any("SPEC-0001" in w and "placeholder" in w for w in warnings))
        self.assertTrue(any("AWS Access Key" in w for w in warnings))

    def test_find_command_locates_files_and_ids(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdd.cmd_find(self.repo, "STRIDE")
        self.assertEqual(rc, 0)
        self.assertIn("THREAT_MODEL_STRIDE.md", buf.getvalue())

        buf_miss = io.StringIO()
        missing = "zzz_" + "no_such_" + "token_999"
        with redirect_stdout(buf_miss):
            rc_miss = sdd.cmd_find(self.repo, missing)
        self.assertEqual(rc_miss, 1)

    def test_impact_command_maps_changed_files_to_related_docs(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdd.cmd_impact(self.repo, ["src/backend/app.py", "docs/04-adr/ADR-0001-adopt-sdd-and-agent-portability.md"])
        self.assertEqual(rc, 0)
        out = buf.getvalue()
        self.assertIn("SDD PER-CHANGE IMPACT AUDIT", out)
        self.assertIn("TEST_MATRIX.md", out)
        self.assertIn("tech_stack.json", out)
        self.assertIn("state/HANDOFF.md", out)
        self.assertIn("DOD-TK-10", (self.repo / "docs" / "00-governance" / "dod_checklist.json").read_text(encoding="utf-8"))
        self.assertIn("Mandatory Per-Change Synchronization Loop", (self.repo / "AGENTS.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
