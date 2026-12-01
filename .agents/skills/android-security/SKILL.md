---
name: android-security
description: >-
  Audits Android, Kotlin, and Java mobile applications and APK configurations
  for insecure manifest settings, network security gaps, WebView risks, insecure
  local storage, exported components, and embedded Firebase configurations.
license: CC-BY-SA-4.0
metadata:
  attribution: Incorporates Android/APK security patterns from Trail of Bits firebase-apk-scanner (CC BY-SA 4.0)
---

# Android Security

**Description:** Performs defensive security reviews of Android/Kotlin/Java codebases, `AndroidManifest.xml`, Gradle build configurations, network security configs, and authorized APK artifacts. Integrates Android and Firebase APK auditing concepts from **Trail of Bits** (`firebase-apk-scanner`, CC BY-SA 4.0).

## When to Use

- Auditing Android/Kotlin/Java source code, `AndroidManifest.xml`, or `build.gradle*`
- Checking `network_security_config.xml`, TLS pinning, WebView bridges, and local storage (`SharedPreferences`, SQLite, Keystore)
- Reviewing exported Activities, Services, BroadcastReceivers, ContentProviders, and Deep Links
- Auditing an authorized APK for hardcoded secrets, debug flags, or embedded Firebase endpoints

## When Not to Use

- Scanning or decompiling third-party APKs without explicit authorization
- Pure web frontend or backend Python/Node.js projects with no Android target
- Authoring Firestore/RTDB rules themselves (pair with `firebase-security`)

## Step-by-Step Instructions

1. **Inspect Android project structure & tooling:**
   - Run `python scripts/devfortress.py detect --root .` to identify Gradle/Kotlin/Java files and check whether `apktool` and `java` are installed.
   - Run `python scripts/devfortress.py audit --root .` to run static secret, manifest, and code pattern scans.
2. **Audit `AndroidManifest.xml` & `network_security_config.xml`:**
   - Flag `android:debuggable="true"`, `android:allowBackup="true"`, and `android:usesCleartextTraffic="true"`.
   - Inspect every `android:exported="true"` component and intent-filter for missing `android:permission` guards or unvalidated Intent extras.
3. **Audit Kotlin/Java security patterns:**
   - **Storage:** Ensure sensitive tokens use Android `Keystore` / `EncryptedSharedPreferences`, never world-readable files or plaintext logs (`Log.d` with PII/tokens).
   - **WebView:** When `javaScriptEnabled = true`, verify strict HTTPS origin allowlists, disabled `allowFileAccess`/`allowUniversalAccessFromFileURLs`, and audited `@JavascriptInterface` methods.
   - **Networking:** Reject custom `TrustManager` implementations that accept all certificates or blank `HostnameVerifier` checks.
4. **Audit Gradle & Release Hardening:**
   - Verify `isMinifyEnabled = true` / R8 obfuscation on release builds and pinned dependency versions (no `:+` dynamic versions).
5. **Authorized APK inspection (if `.apk` provided):**
   - Only when `apktool` is installed and authorization is confirmed, decompile locally (`apktool d <app.apk>`) and inspect `AndroidManifest.xml`, `res/values/strings.xml`, and `google-services.json` without probing unauthorized live backends.
   - If `apktool` is missing, explicitly state APK binary decompilation was **not executed**.

## Recommended Tools

- `scripts/devfortress.py audit` (`tools/security_scanner.py`, `tools/secret_scanner.py`, `tools/dependency_auditor.py`)
- `tools/firebase_auditor.py` (when `google-services.json` is present)
- Optional local tools (when installed): `./gradlew test`, `./gradlew lint`, `apktool`

## Expected Outputs

- Categorized Android security findings (`Critical` / `High` / `Medium` / `Low`) with file & line locations
- Concrete Kotlin/Java/XML remediation patches
- Explicit report of executed vs. unexecuted checks (e.g., Gradle lint vs. `apktool`)

## Verification Checklist

- [ ] `usesCleartextTraffic` disabled and `network_security_config.xml` enforces HTTPS
- [ ] `allowBackup` disabled or scoped via `dataExtractionRules`
- [ ] Exported components and deep links validate callers and Intent parameters
- [ ] No empty TLS `TrustManager` or world-readable storage calls exist
- [ ] Security audit re-run after fixes (`./gradlew lint` / `devfortress.py audit`)

## Security Considerations

- Never decompile or test APKs without explicit authorization from the app owner.
- Never log decrypted keys, tokens, or PII via `Log.*` or crash reporters.
- Do not assume ProGuard/R8 obfuscation protects hardcoded API secrets; keep privileged secrets on the backend.

---
*Incorporates mobile/APK auditing concepts from Trail of Bits (`trailofbits/skills`, CC BY-SA 4.0).*
