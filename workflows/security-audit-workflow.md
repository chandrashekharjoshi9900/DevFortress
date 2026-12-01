# Security Audit Workflow

1. **Confirm authorization & scope** — Verify permission to audit the target repository/artifacts.
2. **Detect stacks & available scanners** — `python scripts/devfortress.py detect --root .`.
3. **Run DevFortress static analyzers** — `python scripts/devfortress.py audit --root . --json`.
4. **Run stack-specific deep checks** —
   - Web/Backend: `security-auditor` (OWASP Top 10, `sharp-edges`, `insecure-defaults`, optional `semgrep --metrics=off`).
   - Firebase: `firebase-security` (`firestore.rules`, `database.rules.json`, `storage.rules`, Auth config).
   - Android: `android-security` (`AndroidManifest.xml`, `network_security_config.xml`, WebView/storage, optional `apktool`).
5. **False-positive verification** — Trace untrusted source-to-sink paths before confirming findings.
6. **Report & retest gate** — Write `templates/security-report.md`; keep findings `open`/`fixed_unverified` until patched and retested.
