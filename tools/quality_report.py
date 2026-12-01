"""Quality Control report generator and finding lifecycle validator for DevFortress."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from tools.common import SEVERITY_ORDER, Finding, normalize_severity


def mark_finding_status(
    finding: Finding,
    new_status: str,
    retest_passed: bool = False,
) -> Finding:
    """Transition a finding status while enforcing retesting for security findings.

    Security/Firebase/Android findings cannot be marked `fixed_verified` unless
    `retest_passed=True` is explicitly provided after re-running verification.
    """
    allowed = {"open", "fixed_verified", "fixed_unverified", "false_positive", "accepted_risk"}
    if new_status not in allowed:
        raise ValueError(f"Unsupported finding status: {new_status}")

    is_security = any(
        tag in finding.tags
        for tag in ("secrets", "sqli", "xss", "firebase", "android", "owasp-a01", "owasp-a02", "owasp-a03")
    ) or finding.category in {"Secrets", "SQL Injection", "XSS", "Command Injection", "Network Security", "Firebase Security", "Android Security"}

    if new_status == "fixed_verified" and is_security and not retest_passed:
        finding.status = "fixed_unverified"
        return finding

    finding.status = new_status
    return finding


def build_quality_report(
    project_name: str,
    detected_stacks: list[str],
    selected_skills: list[str],
    findings: list[Finding],
    verification: dict[str, Any] | None = None,
    remaining_risks: list[str] | None = None,
    unexecuted_checks: list[str] | None = None,
) -> dict[str, Any]:
    """Assemble a Quality Control report containing all required audit & test fields."""
    normalized: list[Finding] = []
    for f in findings:
        f.severity = normalize_severity(f.severity)
        normalized.append(f)

    sorted_findings = sorted(
        normalized,
        key=lambda item: (SEVERITY_ORDER.get(item.severity, 99), item.file, item.line, item.id),
    )

    counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    fixed_count = 0
    for item in sorted_findings:
        counts[item.severity] = counts.get(item.severity, 0) + 1
        if item.status == "fixed_verified":
            fixed_count += 1

    verif = verification or {
        "verdict": "NOT EXECUTED",
        "summary": {"total": 0, "executed": 0, "passed": 0, "failed": 0, "not_executed": 0},
        "results": [],
    }

    risks = list(remaining_risks or [])
    for gap in unexecuted_checks or []:
        risks.append(f"Coverage gap (not executed): {gap}")

    open_critical_high = sum(
        1 for f in sorted_findings if f.status in {"open", "fixed_unverified"} and f.severity in {"Critical", "High"}
    )
    if open_critical_high > 0 and "Open Critical/High findings remain unresolved or unverified." not in risks:
        risks.append(f"{open_critical_high} Critical/High finding(s) remain open or unverified.")

    return {
        "schema_version": "1.0.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": project_name,
        "detected_stacks": detected_stacks,
        "selected_skills": selected_skills,
        "severity_counts": counts,
        "total_findings": len(sorted_findings),
        "fixed_verified_count": fixed_count,
        "issues": [f.to_dict() for f in sorted_findings],
        "verification": verif,
        "unexecuted_checks": list(unexecuted_checks or []),
        "remaining_risks": risks,
    }


def render_markdown_report(report: dict[str, Any]) -> str:
    """Render a structured Markdown Quality Control engineering report."""
    counts = report["severity_counts"]
    verif = report["verification"]
    summary = verif.get("summary", {})

    lines = [
        f"# DevFortress Engineering & Quality Report — {report['project']}",
        "",
        f"- **Generated (UTC):** {report['generated_at']}",
        f"- **Detected Stacks:** {', '.join(report['detected_stacks']) or 'none'}",
        f"- **Selected Skills:** {', '.join(report['selected_skills']) or 'none'}",
        f"- **Verification Verdict:** `{verif.get('verdict', 'NOT EXECUTED')}`",
        "",
        "## Summary",
        "",
        "| Severity | Count |",
        "|---|---:|",
        f"| Critical | {counts.get('Critical', 0)} |",
        f"| High | {counts.get('High', 0)} |",
        f"| Medium | {counts.get('Medium', 0)} |",
        f"| Low | {counts.get('Low', 0)} |",
        "",
        f"**Tests Executed:** {summary.get('executed', 0)} | **Passed:** {summary.get('passed', 0)} | **Failed:** {summary.get('failed', 0)} | **Not Executed:** {summary.get('not_executed', 0)}",
        "",
        "## Issues Detected",
        "",
    ]

    issues = report.get("issues", [])
    if not issues:
        lines.append("No static issues detected by the executed DevFortress analyzers.")
    else:
        for idx, issue in enumerate(issues, start=1):
            lines.extend(
                [
                    f"### {idx}. [{issue['severity']}] {issue['title']} (`{issue['id']}`)",
                    f"- **Location:** `{issue['file']}:{issue['line']}`",
                    f"- **Category:** {issue['category']}",
                    f"- **Status:** `{issue['status']}`",
                    f"- **Explanation:** {issue['explanation']}",
                    f"- **Recommended Fix:** {issue['recommended_fix']}",
                ]
            )
            if issue.get("evidence"):
                lines.append(f"- **Evidence:** `{issue['evidence']}`")
            lines.append("")

    lines.extend(["## Tests Executed", ""])
    results = verif.get("results", [])
    if not results:
        lines.append("No automated test/validator commands were executed.")
    else:
        lines.extend(["| Validator | Kind | Executed | Passed | Duration (s) | Note |", "|---|---|---:|---:|---:|---|"])
        for res in results:
            lines.append(
                f"| `{res['id']}` | {res['kind']} | {res['executed']} | {res['passed']} | {res['duration_sec']} | {res.get('note', '')} |"
            )

    lines.extend(["", "## Remaining Risks & Coverage Gaps", ""])
    risks = report.get("remaining_risks", [])
    if not risks:
        lines.append("No additional remaining risks recorded.")
    else:
        for risk in risks:
            lines.append(f"- {risk}")

    lines.append("")
    return "\n".join(lines)


def write_report_files(report: dict[str, Any], out_dir: Path, stem: str = "devfortress-report") -> tuple[Path, Path]:
    """Write JSON and Markdown quality reports to disk and return their paths."""
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / f"{stem}.json"
    md_path = out_dir / f"{stem}.md"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    md_path.write_text(render_markdown_report(report), encoding="utf-8")
    return json_path, md_path
