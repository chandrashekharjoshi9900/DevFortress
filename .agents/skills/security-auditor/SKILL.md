---
name: security-auditor
description: >-
  Performs defensive application security audits covering OWASP Top 10,
  authentication/authorization, secrets, SQLi/XSS/SSRF, insecure defaults,
  sharp-edge APIs, static analysis, and supply-chain dependency risks. Integrates
  Trail of Bits security methodologies and GRAVITAS security verification.
license: CC-BY-SA-4.0
metadata:
  attribution: Incorporates methodologies from Trail of Bits Skills (CC BY-SA 4.0) and GRAVITAS (MIT)
---

# Security Auditor

**Description:** Executes systematic, evidence-backed defensive security audits across source code, configurations, APIs, and dependency manifests. Integrates `sharp-edges`, `insecure-defaults`, `static-analysis`, `supply-chain-risk-auditor`, and `fp-check` patterns from **Trail of Bits Skills** (CC BY-SA 4.0) and security verification gates from **GRAVITAS** (MIT).

## When to Use

- Auditing authentication, authorization, session management, or RBAC logic
- Reviewing APIs, SQL/NoSQL queries, DOM rendering, file I/O, or cryptography
- Scanning for hardcoded secrets, insecure fail-open defaults, or sharp-edge APIs
- Auditing dependency manifests (`package.json`, `requirements.txt`, `pubspec.yaml`, `build.gradle`)
- Running pre-release OWASP Top 10 security verification

## When Not to Use

- Unauthorized penetration testing or scanning external targets without written permission
- Firebase-specific rule/endpoint auditing alone (use `firebase-security`)
- Android manifest/APK binary inspection alone (use `android-security`)

## Step-by-Step Instructions

1. **Verify authorization & scope:** Confirm the target repository is authorized for security review. Define exact directories and trust boundaries.
2. **Run DevFortress static & secret scanners:**
   - Execute `python scripts/devfortress.py audit --root . --json`.
   - Record which external scanners (`semgrep`, `npm audit`, `pip-audit`) are installed vs. absent. Never claim full coverage if a scanner did not run.
3. **Audit against OWASP Top 10, Insecure Defaults, and Sharp Edges:**
   - Consult [references/owasp-and-sharp-edges.md](references/owasp-and-sharp-edges.md).
   - Check fail-open auth switches, fallback secrets (`os.getenv("SECRET", "dev")`), TLS verification bypasses, SQL injection, XSS sinks, SSRF, and mass assignment.
   - If `semgrep` is installed, always pass `--metrics=off` to prevent telemetry leakage.
4. **Verify findings (False-Positive Gate):**
   - For every candidate finding, trace data flow from untrusted source to security-sensitive sink before reporting as confirmed.
   - Classify severity accurately: `Critical`, `High`, `Medium`, or `Low`.
5. **Audit dependencies honestly:**
   - Report unpinned dependencies, missing lockfiles, and install scripts from `tools/dependency_auditor.py`.
   - Explicitly distinguish *assessed clean* from *unassessable* (for example, offline environment without `npm audit` / `pip-audit`).
6. **Generate Quality Control Security Report & verify fixes:**
   - Write `templates/security-report.md` or run `python scripts/devfortress.py report --root .`.
   - Security findings MUST remain `open` or `fixed_unverified` until fixed and retested with passing regression/security tests.

## Recommended Tools

- `scripts/devfortress.py audit` and `report`
- `tools/secret_scanner.py`, `tools/security_scanner.py`, `tools/dependency_auditor.py`
- [references/owasp-and-sharp-edges.md](references/owasp-and-sharp-edges.md)
- Optional external tools (when installed): `semgrep --metrics=off`, `npm audit`, `pip-audit`

## Expected Outputs

- Redacted, line-anchored vulnerability findings (`Critical` / `High` / `Medium` / `Low`)
- Explicit coverage table stating which static/dependency tools ran vs. were skipped
- Actionable remediation steps and regression security test recommendations

## Verification Checklist

- [ ] All discovered secrets are redacted in logs and reports
- [ ] Every finding includes file path, line number, explanation, and concrete fix
- [ ] Candidate findings verified for reachability (false-positive check)
- [ ] Unexecuted external scanners (`semgrep`, CVE tools) explicitly listed as coverage gaps
- [ ] Remediated security findings retested before marking `fixed_verified`

## Security Considerations

- **Never expose raw credentials:** Redact matched secrets immediately.
- **Never fabricate clean results:** An absent scanner or offline check is a coverage gap, never a clean bill of health.
- **Defensive scope only:** Do not generate exploit payloads for unauthorized targets or bypass production access controls.

---
*Incorporates security auditing workflows adapted from Trail of Bits (`trailofbits/skills`, CC BY-SA 4.0) and GRAVITAS (MIT).*
