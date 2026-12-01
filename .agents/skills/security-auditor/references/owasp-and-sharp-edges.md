# OWASP Top 10, Insecure Defaults & Sharp Edges Reference

*Adapted from Trail of Bits Skills (`sharp-edges`, `insecure-defaults`, `static-analysis`, CC BY-SA 4.0) and GRAVITAS Security Extension (MIT).*

## Rationalizations to Reject

- *"It's only a fallback secret for local dev"* — Fallback secrets (`secret = env.get("KEY", "dev123")`) ship to production when env vars are omitted. Fail closed at startup instead.
- *"The database is internal"* — SSRF, misconfigured rules, and compromised clients reach internal services. Authenticate and validate everywhere.
- *"We validated in the UI"* — Client validation is UX, not security. Enforce validation and authorization server-side.
- *"No scanner found issues, so we're secure"* — Pattern scanners miss business-logic flaws, IDORs, and multi-file taint if Semgrep/CodeQL did not run.

## High-Priority Audit Checks

| Class | What to Look For | Secure Replacement |
|---|---|---|
| A01 Broken Access Control | Routes missing auth/ownership checks; `req.params.id` used without `userId == ownerId` | Require auth middleware + explicit ownership/RBAC assertion |
| A02 Cryptographic Failures | `MD5`/`SHA1` passwords, `verify=False`, hardcoded keys, fallback JWT secrets | Argon2id/bcrypt, strict TLS verification, fail-fast env secrets |
| A03 Injection | String-interpolated SQL, `innerHTML`, `dangerouslySetInnerHTML`, `shell=True`, `eval` | Parameterized SQL, escaped DOM / DOMPurify, `shell=False` arg arrays |
| A04 Insecure Design / Sharp Edges | `alg: none` JWTs, `timeout=0` disabling expiry, raw `bytes` params for keys/nonces | Allowlist algorithms (e.g. `["HS256"]`), validate bounds, typed wrappers |
| A05 Security Misconfiguration | `DEBUG=True` in prod, wildcard CORS with credentials, open `firestore.rules` | Fail-closed production config, explicit CORS origin allowlists |
| A06 Vulnerable Components | Wildcard `*` versions, missing lockfiles, unreviewed `postinstall` hooks | Pinned lockfiles + `npm audit` / `pip-audit` |
| A08 Software/Data Integrity | `pickle.loads`, unguarded `yaml.load`, unsigned updates | `json` / `yaml.safe_load`, integrity hashes |
| A10 SSRF | Fetching user-supplied URLs directly with `requests.get`/`fetch` | Allowlist schemes/hosts and block private/metadata IP ranges |
