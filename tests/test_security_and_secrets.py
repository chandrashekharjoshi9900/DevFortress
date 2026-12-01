import tempfile
import unittest
from pathlib import Path

from tools.secret_scanner import scan_secrets
from tools.security_scanner import scan_security


class SecurityAndSecretScannerTests(unittest.TestCase):
    def test_secret_scanner_redacts_raw_secret(self) -> None:
        fake_aws = "AKIA" + "9999888877776666"
        fake_pw = "SuperSecretValue123!"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "config.py").write_text(
                f'AWS_KEY = "{fake_aws}"\ndb_password = "{fake_pw}"\n',
                encoding="utf-8",
            )
            findings = scan_secrets(root)
            self.assertGreaterEqual(len(findings), 2)
            for finding in findings:
                self.assertNotIn(fake_aws, finding.evidence)
                self.assertNotIn(fake_pw, finding.evidence)
                self.assertIn("REDACTED", finding.evidence)

    def test_security_scanner_detects_sqli_xss_tls_and_android_flags(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sqli_line = 'cursor.execute(' + 'f"SELECT * FROM users WHERE id = {user_id}")\n'
            tls_line = "requests.get(url, " + "verify" + "=False)\n"
            (root / "api.py").write_text(sqli_line + tls_line, encoding="utf-8")
            (root / "view.tsx").write_text(
                '<div dangerouslySetInnerHTML={{ __html: userBio }} />\n',
                encoding="utf-8",
            )
            (root / "AndroidManifest.xml").write_text(
                '<application android:usesCleartextTraffic="true" android:allowBackup="true" />\n',
                encoding="utf-8",
            )

            findings = scan_security(root)
            ids = {f.id for f in findings}
            self.assertIn("OWASP-SQLI-INTERP", ids)
            self.assertIn("INSEC-TLS-BYPASS", ids)
            self.assertIn("OWASP-XSS-DOM", ids)
            self.assertIn("ANDROID-CLEARTEXT", ids)
            self.assertIn("ANDROID-ALLOW-BACKUP", ids)

    def test_clean_code_produces_no_security_findings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "safe.py").write_text(
                'import os\nSECRET = os.environ["APP_SECRET"]\ncursor.execute("SELECT * FROM users WHERE id = ?", (uid,))\n',
                encoding="utf-8",
            )
            self.assertEqual(scan_secrets(root), [])
            self.assertEqual(scan_security(root), [])


if __name__ == "__main__":
    unittest.main()
