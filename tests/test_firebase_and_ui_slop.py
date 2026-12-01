import json
import tempfile
import unittest
from pathlib import Path

from tools.dependency_auditor import audit_dependencies
from tools.firebase_auditor import audit_firebase
from tools.ui_slop_auditor import audit_ui_slop


class FirebaseUiAndDependencyTests(unittest.TestCase):
    def test_firebase_auditor_flags_open_and_auth_only_rules(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "firestore.rules").write_text(
                "rules_version = '2';\n"
                "service cloud.firestore {\n"
                "  match /databases/{database}/documents {\n"
                "    match /public/{id} { allow read, write: if true; }\n"
                "    match /notes/{id} { allow read: if request.auth != null; }\n"
                "  }\n"
                "}\n",
                encoding="utf-8",
            )
            (root / "database.rules.json").write_text(
                json.dumps({"rules": {".read": True, "users": {".write": "auth != null"}}}),
                encoding="utf-8",
            )
            findings = audit_firebase(root)
            ids = {f.id for f in findings}
            self.assertIn("FB-OPEN-RULE", ids)
            self.assertIn("FB-AUTH-ONLY-RULE", ids)
            self.assertIn("FB-RTDB-PUBLIC", ids)
            self.assertIn("FB-RTDB-AUTH-ANY", ids)

    def test_ui_slop_auditor_catches_slop_and_allows_clean_4px_ui(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "slop.tsx").write_text(
                '<div className="bg-gradient-to-r from-purple-600 to-blue-500 mt-[13px] transition-all">\n'
                '  <h1 className="bg-clip-text text-transparent">Welcome back, Alex!!</h1>\n'
                '  <span className="animate-pulse uppercase tracking-widest">NEW</span>\n'
                '</div>\n',
                encoding="utf-8",
            )
            findings = audit_ui_slop(root)
            ids = {f.id for f in findings}
            self.assertIn("UI-SLOP-GRADIENT-HUE", ids)
            self.assertIn("UI-SLOP-GRADIENT-TEXT", ids)
            self.assertIn("UI-SLOP-ARBITRARY-SPACING", ids)
            self.assertIn("UI-SLOP-TRANSITION-ALL", ids)
            self.assertIn("UI-SLOP-LOOPING-MOTION", ids)
            self.assertIn("UI-SLOP-UPPERCASE-TRACKED", ids)

            (root / "slop.tsx").unlink()
            (root / "clean.tsx").write_text(
                '<section className="bg-neutral-900 p-[16px] border border-white/10 transition-colors">\n'
                '  <h1 className="text-neutral-100 font-medium">Billing overview</h1>\n'
                '</section>\n',
                encoding="utf-8",
            )
            self.assertEqual(audit_ui_slop(root), [])

    def test_dependency_auditor_flags_unpinned_and_reports_coverage_honestly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text(
                json.dumps({"name": "demo", "dependencies": {"lodash": "*"}}),
                encoding="utf-8",
            )
            res = audit_dependencies(root)
            ids = {f.id for f in res["findings"]}
            self.assertIn("DEP-NPM-NO-LOCKFILE", ids)
            self.assertIn("DEP-UNPINNED-VERSION", ids)
            self.assertFalse(res["cve_scan_executed"])


if __name__ == "__main__":
    unittest.main()
