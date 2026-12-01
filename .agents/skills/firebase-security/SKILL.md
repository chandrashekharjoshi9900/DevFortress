---
name: firebase-security
description: >-
  Audits Firebase Authentication, Firestore Security Rules, Realtime Database
  rules, Cloud Storage rules, and client Firebase configurations for open
  access, anonymous auth bypasses, missing ownership checks, and misconfigurations.
license: CC-BY-SA-4.0
metadata:
  attribution: Incorporates Firebase security patterns from Trail of Bits firebase-apk-scanner (CC BY-SA 4.0)
---

# Firebase Security

**Description:** Audits Firebase projects across Authentication, Firestore, Realtime Database, Cloud Storage, and client configuration files (`google-services.json`, `firebase.json`, `firestore.rules`, `database.rules.json`, `storage.rules`). Incorporates vulnerability patterns from **Trail of Bits** `firebase-apk-scanner` (CC BY-SA 4.0).

## When to Use

- Auditing `firestore.rules`, `database.rules.json`, or `storage.rules`
- Reviewing Firebase Authentication flows (anonymous auth, signup restrictions, email enumeration, custom claims)
- Auditing `firebase.json` or client configs (`google-services.json`, `GoogleService-Info.plist`, web `firebaseConfig`)
- Verifying tenant/user isolation and data validation in Firebase-backed apps

## When Not to Use

- Testing live production Firebase endpoints without explicit written authorization
- Non-Firebase SQL/Mongo backends (use `backend-engineer` / `security-auditor`)
- Decompiling Android APKs (use `android-security` first, then apply Firebase rules checks)

## Step-by-Step Instructions

1. **Locate all Firebase artifacts:** Inspect `firebase.json`, `firestore.rules`, `database.rules.json`, `storage.rules`, `google-services.json`, and server/client SDK usage.
2. **Run automated Firebase audit:**
   - Execute `python scripts/devfortress.py audit --root .` (which invokes `tools/firebase_auditor.py`).
3. **Audit Firestore & Storage rules line by line:**
   - Consult [references/rules-patterns.md](references/rules-patterns.md).
   - Flag any `if true;`, time-expiring test rules (`timestamp.date(...)`), or wildcard `match /{document=**}` blocks.
   - Flag `if request.auth != null;` where ownership (`request.auth.uid == userId`) or role claims are missing — remember **Anonymous Auth** satisfies `request.auth != null`.
   - Verify schema/type/size validation on `create` and `update` rules (prevent privilege-field injection like setting `role: "admin"`).
4. **Audit Realtime Database (`database.rules.json`):**
   - Flag `".read": true` or `".write": true`.
   - Flag `"auth != null"` without `$uid === auth.uid` or explicit claim checks, and verify `.validate` rules exist.
5. **Audit Firebase Authentication & Cloud Functions:**
   - Check whether anonymous auth or self-registration is intentionally required or accidentally open.
   - Ensure privileged operations run in verified Cloud Functions / Admin SDK with `context.auth` & claim checks, never trusting client-supplied `uid` or `isAdmin` flags.
6. **Recommend emulator-backed rule tests:** Write or verify Firebase Rules Unit Tests (`@firebase/rules-unit-testing`) for allowed vs. denied read/write scenarios, and re-run `firebase_auditor.py` after fixes.

## Recommended Tools

- `tools/firebase_auditor.py` (via `python scripts/devfortress.py audit --root .`)
- [references/rules-patterns.md](references/rules-patterns.md)
- Firebase Emulator Suite (`firebase emulators:exec`) when installed locally

## Expected Outputs

- Prioritized Firebase security findings with exact rule path/line numbers
- Hardened `firestore.rules` / `database.rules.json` / `storage.rules` recommendations
- Verification status stating whether Firebase Emulator unit tests were executed

## Verification Checklist

- [ ] Zero `if true` or `".read": true` / `".write": true` rules remain
- [ ] Every user-owned path verifies `request.auth.uid` (or `$uid === auth.uid`)
- [ ] Write rules validate allowed fields, types, and immutability of role/owner fields
- [ ] API key restrictions and Anonymous Auth settings documented for console verification
- [ ] Rules re-audited and emulator tests executed (or explicitly marked unexecuted if Emulator unavailable)

## Security Considerations

- Never run active write/read probes against third-party or production Firebase URLs without written authorization.
- Never treat client Firebase API keys as secret, and never rely on hidden collection names as access control.
- Do not mark Firebase rule findings resolved until rules are updated and re-verified.

---
*Incorporates Firebase vulnerability patterns from Trail of Bits (`trailofbits/skills`, CC BY-SA 4.0).*
