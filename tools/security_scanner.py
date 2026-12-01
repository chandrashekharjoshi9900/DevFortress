"""Multi-language static security scanner for DevFortress.

Incorporates defensive vulnerability and insecure-default checks inspired by
Trail of Bits (trailofbits/skills, CC BY-SA 4.0) and GRAVITAS (MIT).
"""

from __future__ import annotations

import re
from pathlib import Path

from tools.common import Finding, iter_project_files, read_text_safe, relative_posix

SECURITY_PATTERNS: list[dict[str, object]] = [
    {
        "id": "OWASP-SQLI-INTERP",
        "severity": "Critical",
        "category": "SQL Injection",
        "extensions": {".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".kt", ".dart"},
        "pattern": r"""(?i)(?:\bquery|\bexecute|\brawQuery|\braw)\s*\(\s*(?:f["']|`[^`]*\$\{|["'][^"']*["']\s*\+)""",
        "title": "Potential SQL injection via string interpolation or concatenation",
        "explanation": "Constructing SQL queries with template interpolation or string concatenation allows untrusted input to alter query logic.",
        "fix": "Use parameterized queries or prepared statements with bound parameters.",
        "tags": ["owasp-a03", "sqli"],
    },
    {
        "id": "OWASP-XSS-DOM",
        "severity": "High",
        "category": "XSS",
        "extensions": {".js", ".jsx", ".ts", ".tsx", ".html", ".htm", ".vue", ".svelte"},
        "pattern": r"(?:\.innerHTML\s*=|\.outerHTML\s*=|document\.write\(|dangerouslySetInnerHTML)",
        "title": "Unsafe HTML/DOM sink may enable Cross-Site Scripting (XSS)",
        "explanation": "Writing unescaped HTML directly into the DOM executes attacker-controlled scripts if user input reaches the sink.",
        "fix": "Use textContent or framework-escaped bindings, or sanitize with a vetted library such as DOMPurify before rendering.",
        "tags": ["owasp-a03", "xss"],
    },
    {
        "id": "OWASP-CMDI-SHELL",
        "severity": "Critical",
        "category": "Command Injection",
        "extensions": {".py", ".js", ".ts", ".java", ".kt"},
        "pattern": r"(?:subprocess\.[a-zA-Z_]+\([^)]*shell\s*=\s*True|\bos\.system\s*\(|\beval\s*\(|new\s+Function\s*\(|Runtime\.getRuntime\(\)\.exec\()",
        "title": "Dangerous shell or dynamic code execution API",
        "explanation": "Invoking a shell interpreter or dynamic code evaluation with untrusted inputs leads to arbitrary command or code execution.",
        "fix": "Pass argument arrays directly with shell=False and avoid eval/Function on dynamic input.",
        "tags": ["owasp-a03", "sharp-edges"],
    },
    {
        "id": "INSEC-TLS-BYPASS",
        "severity": "Critical",
        "category": "Network Security",
        "extensions": {".py", ".js", ".ts", ".java", ".kt", ".dart"},
        "pattern": r"(?:verify\s*=\s*False|rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]0['\"]|badCertificateCallback\s*:\s*\([^)]*\)\s*=>\s*true)",
        "title": "TLS certificate verification disabled",
        "explanation": "Disabling TLS certificate validation exposes traffic to active man-in-the-middle interception.",
        "fix": "Remove certificate verification bypasses and configure proper CA trust stores.",
        "tags": ["owasp-a02", "insecure-defaults", "network"],
    },
    {
        "id": "INSEC-WEAK-HASH",
        "severity": "Medium",
        "category": "Cryptography",
        "extensions": {".py", ".js", ".ts", ".java", ".kt", ".dart"},
        "pattern": r"(?i)(?:hashlib\.(?:md5|sha1)\(|createHash\(\s*['\"](?:md5|sha1)['\"]\)|MessageDigest\.getInstance\(\s*['\"](?:MD5|SHA-1)['\"]\))",
        "title": "Weak hash algorithm (MD5/SHA-1) detected",
        "explanation": "MD5 and SHA-1 are collision-vulnerable and unsuitable for security integrity or credential hashing.",
        "fix": "Use SHA-256/SHA-512 for integrity checks and Argon2id, bcrypt, or scrypt for password hashing.",
        "tags": ["owasp-a02", "crypto"],
    },
    {
        "id": "INSEC-UNSAFE-DESER",
        "severity": "High",
        "category": "Deserialization",
        "extensions": {".py"},
        "pattern": r"(?:pickle\.loads?\(|yaml\.load\([^)]*\)(?!.*SafeLoader))",
        "title": "Unsafe Python deserialization (pickle or unguarded yaml.load)",
        "explanation": "Deserializing untrusted data with pickle or yaml.load without SafeLoader can execute arbitrary Python objects.",
        "fix": "Use json or yaml.safe_load for untrusted inputs.",
        "tags": ["owasp-a08", "sharp-edges"],
    },
    {
        "id": "INSEC-STORAGE-TOKEN",
        "severity": "Medium",
        "category": "Insecure Storage",
        "extensions": {".js", ".jsx", ".ts", ".tsx"},
        "pattern": r"""(?i)localStorage\.setItem\(\s*['"][^'"]*(?:token|jwt|auth|password|secret)[^'"]*['"]""",
        "title": "Sensitive token or credential stored in browser localStorage",
        "explanation": "Data in localStorage is accessible to any JavaScript running on the origin, amplifying XSS impact.",
        "fix": "Store session identifiers in HttpOnly, Secure, SameSite cookies instead of localStorage.",
        "tags": ["owasp-a04", "storage"],
    },
    {
        "id": "ANDROID-CLEARTEXT",
        "severity": "High",
        "category": "Android Security",
        "extensions": {".xml"},
        "pattern": r"""android:usesCleartextTraffic\s*=\s*["']true["']""",
        "title": "Android manifest permits cleartext HTTP traffic",
        "explanation": "Allowing cleartext traffic exposes mobile network calls to passive eavesdropping and tampering.",
        "fix": "Set android:usesCleartextTraffic=\"false\" and enforce HTTPS in network_security_config.xml.",
        "tags": ["android", "network"],
    },
    {
        "id": "ANDROID-ALLOW-BACKUP",
        "severity": "Medium",
        "category": "Android Security",
        "extensions": {".xml"},
        "pattern": r"""android:allowBackup\s*=\s*["']true["']""",
        "title": "Android allowBackup enabled",
        "explanation": "Backup extraction via ADB or cloud backups can expose local app preferences and cached credentials.",
        "fix": "Set android:allowBackup=\"false\" or define strict dataExtractionRules excluding sensitive files.",
        "tags": ["android", "storage"],
    },
    {
        "id": "ANDROID-WEBVIEW-JS",
        "severity": "Medium",
        "category": "Android Security",
        "extensions": {".kt", ".java"},
        "pattern": r"setJavaScriptEnabled\(\s*true\s*\)|javaScriptEnabled\s*=\s*true",
        "title": "Android WebView JavaScript enabled — verify origin & bridge restrictions",
        "explanation": "Enabling JavaScript in WebView paired with @JavascriptInterface or untrusted URLs can lead to RCE or data theft.",
        "fix": "Restrict loaded origins to trusted HTTPS domains and avoid exposing privileged JavascriptInterface bridges.",
        "tags": ["android", "webview"],
    },
]


def scan_security(root: Path, exclude_paths: set[str] | None = None) -> list[Finding]:
    """Run static security pattern checks across supported languages."""
    root = root.resolve()
    findings: list[Finding] = []
    excluded = exclude_paths or set()
    all_exts = set().union(*(rule["extensions"] for rule in SECURITY_PATTERNS))
    compiled = [(rule, re.compile(str(rule["pattern"]))) for rule in SECURITY_PATTERNS]

    for path in iter_project_files(root, extensions=all_exts):
        rel = relative_posix(path, root)
        if rel in excluded:
            continue
        text = read_text_safe(path)
        if text is None:
            continue
        ext = path.suffix.lower()

        for lineno, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith(("#", "//", "/*", "*")):
                continue
            for rule, regex in compiled:
                if ext not in rule["extensions"]:
                    continue
                if regex.search(line):
                    findings.append(
                        Finding(
                            id=str(rule["id"]),
                            category=str(rule["category"]),
                            severity=str(rule["severity"]),
                            file=rel,
                            line=lineno,
                            title=str(rule["title"]),
                            explanation=str(rule["explanation"]),
                            recommended_fix=str(rule["fix"]),
                            evidence=stripped[:140],
                            tool="security_scanner",
                            tags=list(rule["tags"]),
                        )
                    )

    return findings
