# Supported Technologies

DevFortress only claims support for technologies that have implemented detection markers, skill workflows, and verification/audit tooling:

| Technology | Detection (`project_detector.py`) | Skill(s) | Automated Checks / Validators |
|---|---|---|---|
| **Flutter & Dart** | `pubspec.yaml`, `.dart` | `frontend-engineer`, `ui-ux-engineer`, `testing-engineer` | `flutter analyze`, `flutter test`, `ui_slop_auditor`, `security_scanner`, `dependency_auditor` |
| **Android & Kotlin** | `AndroidManifest.xml`, `build.gradle*`, `.kt` | `android-security`, `testing-engineer` | `./gradlew test`, `security_scanner` (manifest/WebView/cleartext), `dependency_auditor` |
| **Java** | `pom.xml`, `build.gradle*`, `.java` | `backend-engineer`, `android-security`, `testing-engineer` | `mvn test`, `./gradlew test`, `security_scanner` (SQLi/cmd injection/hash) |
| **React & Next.js** | `package.json` (`react`, `next`), `next.config.*` | `frontend-engineer`, `ui-ux-engineer`, `testing-engineer` | `npm run lint`, `npm test`, `npm run build`, `ui_slop_auditor`, `security_scanner` |
| **HTML, CSS & JS** | `.html`, `.css`, `.scss`, `.js`, `.ts` | `frontend-engineer`, `ui-ux-engineer` | `ui_slop_auditor`, `security_scanner` (XSS/localStorage/eval) |
| **Node.js** | `package.json` server deps/scripts | `backend-engineer`, `security-auditor`, `testing-engineer` | `npm test`, `security_scanner`, `secret_scanner`, `dependency_auditor` |
| **Python** | `pyproject.toml`, `requirements*.txt`, `.py` | `backend-engineer`, `security-auditor`, `testing-engineer` | `unittest` / `pytest` / `ruff`, `security_scanner`, `secret_scanner`, `dependency_auditor` |
| **Firebase Auth / Firestore / RTDB** | `firebase.json`, `firestore.rules`, `database.rules.json`, `google-services.json`, SDK deps | `firebase-security`, `backend-engineer` | `firebase_auditor` (open rules, auth-only rules, RTDB JSON, test-mode rules) |
| **REST APIs** | `openapi.*`, `swagger.*`, route decorators/handlers | `backend-engineer`, `security-auditor`, `testing-engineer` | `security_scanner`, `project_detector`, API test execution via `verification_runner` |
| **SQL & NoSQL Databases** | `.sql`, `schema.prisma`, ORM/DB patterns | `backend-engineer`, `software-architect`, `security-auditor`, `performance-engineer` | `security_scanner` (SQLi patterns), schema/index review guidelines |
