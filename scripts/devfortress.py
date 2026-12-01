#!/usr/bin/env python3
"""DevFortress unified CLI for project detection, workflow planning, auditing, verification, and reporting."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.validate_skills import validate_all_skills
from tools.common import Finding
from tools.dependency_auditor import audit_dependencies
from tools.firebase_auditor import audit_firebase
from tools.project_detector import inspect_project
from tools.quality_report import build_quality_report, write_report_files
from tools.secret_scanner import scan_secrets
from tools.security_scanner import scan_security
from tools.ui_slop_auditor import audit_ui_slop
from tools.verification_runner import verify_project
from workflows.workflow_engine import build_workflow_plan, select_skills


def run_full_audit(root: Path, include_ui: bool = True, exclude_paths: set[str] | None = None) -> dict[str, Any]:
    """Run DevFortress static security, secrets, Firebase, dependency, and optional UI slop audits."""
    project = inspect_project(root)
    findings: list[Finding] = []
    findings.extend(scan_secrets(root, exclude_paths=exclude_paths))
    findings.extend(scan_security(root, exclude_paths=exclude_paths))
    findings.extend(audit_firebase(root))
    dep_result = audit_dependencies(root)
    findings.extend(dep_result["findings"])

    ui_checked = False
    if include_ui:
        findings.extend(audit_ui_slop(root))
        ui_checked = True

    unexecuted: list[str] = []
    avail = project["available_tools"]
    if not avail.get("semgrep"):
        unexecuted.append("Semgrep static analysis (semgrep CLI not installed)")
    if not dep_result["cve_scan_executed"]:
        unexecuted.append(dep_result["coverage_note"])
    if "android_kotlin" in project["detected_stacks"] and not avail.get("apktool"):
        unexecuted.append("APK binary decompilation (apktool not installed)")

    return {
        "project": project,
        "findings": findings,
        "dependency_audit": dep_result,
        "ui_checked": ui_checked,
        "unexecuted_checks": unexecuted,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="devfortress", description="DevFortress AI Engineering & QA CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_detect = sub.add_parser("detect", help="Detect tech stacks, validators, and tools")
    p_detect.add_argument("--root", default=".", help="Target repository path")

    p_plan = sub.add_parser("plan", help="Select skills and build Smart Agent Workflow plan")
    p_plan.add_argument("--root", default=".", help="Target repository path")
    p_plan.add_argument("--task", required=True, help="Task description")

    p_audit = sub.add_parser("audit", help="Run static security, Firebase, dependency, and UI slop audits")
    p_audit.add_argument("--root", default=".", help="Target repository path")
    p_audit.add_argument("--no-ui", action="store_true", help="Skip UI/UX slop audit")
    p_audit.add_argument("--json", action="store_true", help="Output raw JSON")

    p_verify = sub.add_parser("verify", help="Run discovered project tests, linters, and build checks")
    p_verify.add_argument("--root", default=".", help="Target repository path")
    p_verify.add_argument("--kind", choices=["test", "lint", "build"], help="Filter validator kind")

    p_report = sub.add_parser("report", help="Run audit + verification and write JSON/Markdown report")
    p_report.add_argument("--root", default=".", help="Target repository path")
    p_report.add_argument("--out", default="devfortress-reports", help="Output directory")
    p_report.add_argument("--task", default="Full quality and security audit", help="Task description")
    p_report.add_argument("--skip-verify", action="store_true", help="Skip running project validators")

    p_val = sub.add_parser("validate-skills", help="Validate .agents/skills/*/SKILL.md files")
    p_val.add_argument("--skills-dir", default=str(REPO_ROOT / ".agents" / "skills"))

    args = parser.parse_args(argv)

    if args.command == "detect":
        print(json.dumps(inspect_project(Path(args.root)), indent=2))
        return 0

    if args.command == "plan":
        info = inspect_project(Path(args.root))
        print(json.dumps(build_workflow_plan(args.task, info), indent=2))
        return 0

    if args.command == "audit":
        root = Path(args.root)
        res = run_full_audit(root, include_ui=not args.no_ui)
        if args.json:
            payload = {
                "detected_stacks": res["project"]["detected_stacks"],
                "total_findings": len(res["findings"]),
                "findings": [f.to_dict() for f in res["findings"]],
                "unexecuted_checks": res["unexecuted_checks"],
            }
            print(json.dumps(payload, indent=2))
        else:
            print(f"Stacks: {', '.join(res['project']['detected_stacks']) or 'none'}")
            print(f"Findings: {len(res['findings'])}")
            for f in res["findings"]:
                print(f"  [{f.severity}] {f.id} {f.file}:{f.line} — {f.title}")
            for gap in res["unexecuted_checks"]:
                print(f"  [UNEXECUTED] {gap}")
        return 0

    if args.command == "verify":
        kinds = {args.kind} if args.kind else None
        verif = verify_project(Path(args.root), kinds=kinds)
        print(json.dumps(verif, indent=2))
        return 0 if verif["verdict"] == "PASS" else 1

    if args.command == "report":
        root = Path(args.root).resolve()
        audit_res = run_full_audit(root)
        verif = None if args.skip_verify else verify_project(root)
        skills = select_skills(args.task, audit_res["project"]["detected_stacks"])
        report = build_quality_report(
            project_name=root.name,
            detected_stacks=audit_res["project"]["detected_stacks"],
            selected_skills=skills,
            findings=audit_res["findings"],
            verification=verif,
            unexecuted_checks=audit_res["unexecuted_checks"],
        )
        json_p, md_p = write_report_files(report, Path(args.out))
        print(f"Wrote JSON report: {json_p}")
        print(f"Wrote Markdown report: {md_p}")
        return 0

    if args.command == "validate-skills":
        count, errors = validate_all_skills(Path(args.skills_dir))
        if errors:
            for e in errors:
                print(f"FAIL: {e}")
            return 1
        print(f"PASS: Validated {count} skill(s) with 0 errors.")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
