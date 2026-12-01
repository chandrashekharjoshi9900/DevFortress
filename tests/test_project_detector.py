import json
import tempfile
import unittest
from pathlib import Path

from tools.project_detector import detect_stacks, discover_validators


class ProjectDetectorTests(unittest.TestCase):
    def test_detects_flutter_and_firebase(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "pubspec.yaml").write_text(
                "name: demo\ndependencies:\n  flutter:\n    sdk: flutter\n  firebase_auth: ^5.0.0\n  cloud_firestore: ^5.0.0\n",
                encoding="utf-8",
            )
            (root / "lib").mkdir()
            (root / "lib" / "main.dart").write_text("void main() {}", encoding="utf-8")
            (root / "firestore.rules").write_text("rules_version = '2';", encoding="utf-8")

            info = detect_stacks(root)
            self.assertIn("flutter_dart", info["detected_stacks"])
            self.assertIn("firebase_auth", info["detected_stacks"])
            self.assertIn("firebase_firestore", info["detected_stacks"])

            validators = discover_validators(root)
            self.assertTrue(any(v["id"] == "flutter:analyze" for v in validators))

    def test_detects_nextjs_react_and_python(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text(
                json.dumps(
                    {
                        "name": "web-app",
                        "dependencies": {"react": "^19.0.0", "next": "^15.0.0"},
                        "scripts": {"test": "vitest run", "lint": "eslint ."},
                    }
                ),
                encoding="utf-8",
            )
            (root / "app.py").write_text("from fastapi import FastAPI\napp = FastAPI()\n@app.get('/health')\ndef health(): return {}\n", encoding="utf-8")

            info = detect_stacks(root)
            self.assertIn("react", info["detected_stacks"])
            self.assertIn("nextjs", info["detected_stacks"])
            self.assertIn("python", info["detected_stacks"])
            self.assertIn("rest_api", info["detected_stacks"])

            validators = discover_validators(root)
            ids = {v["id"] for v in validators}
            self.assertIn("npm:test", ids)
            self.assertIn("npm:lint", ids)

    def test_detects_android_kotlin_and_java(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AndroidManifest.xml").write_text("<manifest package='com.example'></manifest>", encoding="utf-8")
            (root / "MainActivity.kt").write_text("class MainActivity {}", encoding="utf-8")
            (root / "Helper.java").write_text("public class Helper {}", encoding="utf-8")

            info = detect_stacks(root)
            self.assertIn("android_kotlin", info["detected_stacks"])
            self.assertIn("java", info["detected_stacks"])


if __name__ == "__main__":
    unittest.main()
