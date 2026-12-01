# Quality Control & Verification System

DevFortress enforces evidence-backed Quality Control (`tools/quality_report.py` and `tools/verification_runner.py`):

## Required Report Fields

Every Quality Control report (`devfortress-report.json` and `devfortress-report.md`) records:

1. **Issues detected** — Unique rule ID, title, category, and evidence snippet.
2. **Severity** — `Critical`, `High`, `Medium`, or `Low`.
3. **File and location** — Relative POSIX file path and exact line number.
4. **Explanation** — Why the defect matters and its potential impact.
5. **Recommended fix** — Concrete, actionable remediation guidance.
6. **Fix status** — `open`, `fixed_verified`, `fixed_unverified`, `false_positive`, or `accepted_risk`.
7. **Tests executed** — Exact validator IDs, commands, execution status, and duration.
8. **Tests passed and failed** — Observed pass/fail/not-executed counts.
9. **Remaining risks** — Open Critical/High issues and explicit coverage gaps for unexecuted tools.

## Non-Negotiable Quality Rules

- **Retest before closing security findings:** `mark_finding_status(..., "fixed_verified")` refuses to mark security/Firebase/Android findings as `fixed_verified` unless `retest_passed=True` is supplied after re-verification; otherwise status is recorded as `fixed_unverified`.
- **Freshness tracking:** `verification_runner.py` hashes workspace files before and after running validators to track whether source mutations occurred.
- **No silent coverage omissions:** Missing binaries (`semgrep`, `apktool`, `pip-audit`) are explicitly recorded under `unexecuted_checks` and `remaining_risks`.
