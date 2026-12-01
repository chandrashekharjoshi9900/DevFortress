"""Redacted hardcoded secrets and credentials scanner for DevFortress."""

from __future__ import annotations

import re
from pathlib import Path

from tools.common import (
    TEXT_EXTENSIONS,
    Finding,
    iter_project_files,
    read_text_safe,
    redact_secret,
    relative_posix,
)

SECRET_RULES: list[dict[str, str]] = [
    {
        "id": "SEC-AWS-KEY",
        "severity": "Critical",
        "title": "Hardcoded AWS Access Key ID",
        "pattern": r"\b(AKIA[0-9A-Z]{16})\b",
        "explanation": "AWS access key IDs embedded in source or configuration can grant unauthorized cloud access.",
        "fix": "Revoke and rotate the AWS key, then load credentials from environment variables or an IAM role.",
    },
    {
        "id": "SEC-PRIVATE-KEY",
        "severity": "Critical",
        "title": "Embedded private cryptographic key",
        "pattern": r"(-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----)",
        "explanation": "Private keys committed to a repository compromise authentication and TLS/signing integrity.",
        "fix": "Remove the private key from version control, rotate the keypair, and mount keys via a secret manager.",
    },
    {
        "id": "SEC-GITHUB-TOKEN",
        "severity": "Critical",
        "title": "Hardcoded GitHub personal access token",
        "pattern": r"\b(gh[pousr]_[A-Za-z0-9_]{20,})\b",
        "explanation": "GitHub tokens embedded in source code expose repository and CI/CD access.",
        "fix": "Revoke the token immediately and inject CI tokens via encrypted repository secrets.",
    },
    {
        "id": "SEC-GOOGLE-API-KEY",
        "severity": "High",
        "title": "Hardcoded Google/Firebase API key literal",
        "pattern": r"\b(AIza[0-9A-Za-z\-_]{35})\b",
        "explanation": "Google API keys found in source files should be restricted by app/domain and audited for sensitive service access.",
        "fix": "Restrict the API key in Google Cloud Console (HTTP referrer / Android SHA-1 / iOS bundle) and avoid embedding unrestricted keys in server code.",
    },
    {
        "id": "SEC-GENERIC-CREDENTIAL",
        "severity": "High",
        "title": "Potential hardcoded secret or password literal",
        "pattern": r"""(?i)\b(?:password|passwd|api_secret|client_secret|jwt_secret|db_password|private_key|auth_token)\b\s*[:=]\s*["']([^"'\n]{8,})["']""",
        "explanation": "Literal secret or password assignments in source code risk credential leakage across clones and builds.",
        "fix": "Move secrets to environment variables or a dedicated secrets manager and fail fast if unset.",
    },
]

PLACEHOLDER_HINTS = (
    "example",
    "placeholder",
    "changeme",
    "your_",
    "replace_me",
    "dummy",
    "sample",
    "<your",
    "process.env",
    "os.environ",
)


def scan_secrets(root: Path, exclude_paths: set[str] | None = None) -> list[Finding]:
    """Scan a repository for hardcoded secrets and return redacted findings."""
    root = root.resolve()
    findings: list[Finding] = []
    excluded = exclude_paths or set()
    compiled = [(rule, re.compile(rule["pattern"])) for rule in SECRET_RULES]

    for path in iter_project_files(root, extensions=TEXT_EXTENSIONS, include_dotfiles=True):
        rel = relative_posix(path, root)
        if rel in excluded or rel.endswith(".example"):
            continue
        text = read_text_safe(path)
        if text is None:
            continue

        for lineno, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith(("#", "//", "/*", "*")):
                continue
            for rule, regex in compiled:
                match = regex.search(line)
                if not match:
                    continue
                captured = match.group(1) if match.lastindex else match.group(0)
                if any(hint in captured.lower() for hint in PLACEHOLDER_HINTS):
                    continue
                findings.append(
                    Finding(
                        id=rule["id"],
                        category="Secrets",
                        severity=rule["severity"],
                        file=rel,
                        line=lineno,
                        title=rule["title"],
                        explanation=rule["explanation"],
                        recommended_fix=rule["fix"],
                        evidence=f"Matched redacted value: {redact_secret(captured)}",
                        tool="secret_scanner",
                        tags=["owasp-a02", "secrets"],
                    )
                )

    return findings
