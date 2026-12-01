# Security Policy

## Scope & Ethical Guardrails

DevFortress is a **defensive engineering, static analysis, and authorized quality assurance toolkit**.

### Non-Negotiable Security Rules

1. **Authorized targets only:** Never run scanners, APK analyzers, or Firebase endpoint checks against systems, repositories, or cloud projects you do not own or lack explicit written authorization to audit.
2. **Never expose or exfiltrate secrets:** When secret scanners detect credentials, report the file path, line number, rule ID, and a redacted preview (e.g., first 4 chars + `***`). Never print full secrets to reports, logs, or commits.
3. **Never claim complete coverage without execution:** If a required tool (e.g., `semgrep`, `apktool`, `npm audit`, `pip-audit`, `flutter analyze`) is not installed or failed to run, explicitly mark that check as **not executed / unassessed** in the report.
4. **Never auto-resolve findings without retesting:** A finding transitions from `open` to `fixed_verified` only after the relevant fix is applied and the scanner/test suite is re-executed and observed passing.
5. **No destructive actions without approval:** Never delete user data, rewrite production configs, or overwrite uninspected files without reading them first and obtaining confirmation for risky operations.

## Reporting a Vulnerability in DevFortress

If you discover a security issue in DevFortress itself (for example, command injection in a CLI wrapper, path traversal in report generation, or unsafe deserialization):

1. Do **not** open a public issue with exploit details.
2. Contact the repository maintainers privately or via GitHub Security Advisories (`Security -> Advisories -> Report a vulnerability`).
3. Include:
   - Affected file(s) and version/commit
   - Minimal reproduction steps
   - Potential impact and suggested remediation

We aim to acknowledge reports within 72 hours and ship verified patches with regression tests.
