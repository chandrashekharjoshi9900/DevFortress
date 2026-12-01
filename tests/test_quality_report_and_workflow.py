import json
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.devfortress import main as cli_main
from tools.common import Finding
from tools.quality_report import build_quality_report, mark_finding_status, render_markdown_report
from tools.verification_runner import verify_project
from workflows.workflow_engine import select_skills


class QualityReportWorkflowAndCliTests(unittest.TestCase):
    def test_security_finding_cannot_be_verified_without_retest(self) -> None:
        finding = Finding(
            id="OWASP-SQLI-INTERP",
            category="SQL Injection",
            severity="Critical",
            file="app.py",
            line=10,
            title="SQLi",
            explanation="Interpolated SQL",
            recommended_fix="Use parameters",
            tags=["sqli"],
        )
        mark_finding_status(finding, "fixed_verified", retest_passed=False)
        self.assertEqual(finding.status, "fixed_unverified")

        mark_finding_status(finding, "fixed_verified", retest_passed=True)
        self.assertEqual(finding.status, "fixed_verified")

    def test_task_based_skill_selection_is_selective(self) -> None:
        skills_fb = select_skills("Audit firestore.rules", ["firebase_firestore"])
        self.assertIn("devfortress", skills_fb)
        self.assertIn("firebase-security", skills_fb)
        self.assertNotIn("ui-ux-engineer", skills_fb)

        skills_ui = select_skills("Redesign React dashboard layout", ["react"])
        self.assertIn("ui-ux-engineer", skills_ui)
        self.assertIn("frontend-engineer", skills_ui)
        self.assertNotIn("android-security", skills_ui)

    def test_verification_runner_and_quality_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            verif = verify_project(root, custom_commands=[[sys.executable, "-c", "print('ok')"]])
            self.assertEqual(verif["verdict"], "PASS")
            self.assertEqual(verif["summary"]["passed"], 1)

            report = build_quality_report(
                project_name="demo",
                detected_stacks=["python"],
                selected_skills=["devfortress"],
                findings=[],
                verification=verif,
                unexecuted_checks=["Semgrep not installed"],
            )
            md = render_markdown_report(report)
            self.assertIn("VERDICT", md.upper())
            self.assertIn("Semgrep not installed", md)

    def test_cli_detect_plan_audit_and_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.py").write_text("print('hello')\n", encoding="utf-8")
            out_dir = root / "reports"
            self.assertEqual(cli_main(["detect", "--root", str(root)]), 0)
            self.assertEqual(cli_main(["plan", "--root", str(root), "--task", "Fix bug in app.py"]), 0)
            self.assertEqual(cli_main(["audit", "--root", str(root), "--json"]), 0)
            self.assertEqual(
                cli_main(["report", "--root", str(root), "--out", str(out_dir), "--skip-verify"]),
                0,
            )
            report_json = json.loads((out_dir / "devfortress-report.json").read_text(encoding="utf-8"))
            self.assertEqual(report_json["project"], root.name)
            self.assertTrue((out_dir / "devfortress-report.md").exists())


if __name__ == "__main__":
    unittest.main()
