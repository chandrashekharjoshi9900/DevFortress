"""Firebase security rules and configuration auditor for DevFortress.

Audits Firestore rules, Realtime Database rules, Storage rules, and Firebase
configuration files locally without sending unauthorized network probes.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from tools.common import Finding, iter_project_files, read_text_safe, relative_posix


def _audit_firestore_or_storage_rules(rel: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    lines = text.splitlines()

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("//"):
            continue

        if re.search(r"allow\s+[^;]*\b(?:read|write|create|update|delete)\b[^;]*:\s*if\s+true\b", stripped):
            findings.append(
                Finding(
                    id="FB-OPEN-RULE",
                    category="Firebase Security",
                    severity="Critical",
                    file=rel,
                    line=idx,
                    title="Unauthenticated allow-all Firebase rule (`if true`)",
                    explanation="Any unauthenticated caller on the internet can read or modify matched documents/objects.",
                    recommended_fix="Require authentication and enforce document ownership or role-based checks (`request.auth != null && request.auth.uid == ...`).",
                    evidence=stripped[:140],
                    tool="firebase_auditor",
                    tags=["firebase", "owasp-a01"],
                )
            )
        elif re.search(r"allow\s+[^;]*\b(?:read|write|update|delete)\b[^;]*:\s*if\s+request\.auth\s*!=\s*null\s*;", stripped):
            findings.append(
                Finding(
                    id="FB-AUTH-ONLY-RULE",
                    category="Firebase Security",
                    severity="High",
                    file=rel,
                    line=idx,
                    title="Coarse Firebase rule grants access to any signed-in user (`request.auth != null`)",
                    explanation="Any authenticated user (including anonymous auth if enabled) can access or modify all paths covered by this match block.",
                    recommended_fix="Scope access to resource ownership (`request.auth.uid == userId` / `resource.data.ownerId`) or verified custom claims.",
                    evidence=stripped[:140],
                    tool="firebase_auditor",
                    tags=["firebase", "owasp-a01"],
                )
            )

        if re.search(r"timestamp\.date\s*\(", stripped):
            findings.append(
                Finding(
                    id="FB-TIME-EXPIRING-RULE",
                    category="Firebase Security",
                    severity="Medium",
                    file=rel,
                    line=idx,
                    title="Time-based test mode rule detected in Firebase rules",
                    explanation="Temporary test-mode expiration dates often ship to production or leave databases open until expiry.",
                    recommended_fix="Replace test-mode deadline rules with explicit authentication and authorization predicates.",
                    evidence=stripped[:140],
                    tool="firebase_auditor",
                    tags=["firebase", "insecure-defaults"],
                )
            )

    return findings


def _audit_rtdb_rules(rel: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        findings.append(
            Finding(
                id="FB-RTDB-INVALID-JSON",
                category="Firebase Security",
                severity="High",
                file=rel,
                line=1,
                title="Invalid JSON in Firebase Realtime Database rules",
                explanation=f"Rules file could not be parsed as JSON ({exc}); invalid rules cannot be deployed or verified.",
                recommended_fix="Fix JSON syntax and validate with Firebase Emulator Suite.",
                evidence=str(exc),
                tool="firebase_auditor",
                tags=["firebase"],
            )
        )
        return findings

    def walk(node: object, path_parts: list[str]) -> None:
        if not isinstance(node, dict):
            return
        joined = "/" + "/".join(path_parts) if path_parts else "/"
        for key in (".read", ".write"):
            if key not in node:
                continue
            val = node[key]
            if val is True or (isinstance(val, str) and val.strip() == "true"):
                findings.append(
                    Finding(
                        id="FB-RTDB-PUBLIC",
                        category="Firebase Security",
                        severity="Critical",
                        file=rel,
                        line=1,
                        title=f"Unauthenticated Realtime Database `{key}: true` at `{joined}`",
                        explanation="Setting `.read` or `.write` to `true` exposes the Realtime Database path to any anonymous caller.",
                        recommended_fix="Restrict access using `auth != null` combined with `$uid === auth.uid` or admin claims.",
                        evidence=f"{joined} -> {key}: {val!r}",
                        tool="firebase_auditor",
                        tags=["firebase", "owasp-a01"],
                    )
                )
            elif isinstance(val, str) and "auth != null" in val and "auth.uid" not in val and "auth.token" not in val:
                findings.append(
                    Finding(
                        id="FB-RTDB-AUTH-ANY",
                        category="Firebase Security",
                        severity="High",
                        file=rel,
                        line=1,
                        title=f"Realtime Database `{key}` allows any authenticated user at `{joined}`",
                        explanation="Any signed-in or anonymous Firebase user can read/write across this path without ownership scoping.",
                        recommended_fix="Bind the path to `$uid === auth.uid` or check custom auth claims.",
                        evidence=f"{joined} -> {key}: {val}",
                        tool="firebase_auditor",
                        tags=["firebase", "owasp-a01"],
                    )
                )
        for child_key, child_val in node.items():
            if not child_key.startswith("."):
                walk(child_val, [*path_parts, child_key])

    walk(data, [])
    return findings


def _audit_google_services(rel: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return findings

    proj = data.get("project_info", {})
    if isinstance(proj, dict) and proj.get("firebase_url"):
        findings.append(
            Finding(
                id="FB-CONFIG-INVENTORY",
                category="Firebase Security",
                severity="Low",
                file=rel,
                line=1,
                title="Firebase client configuration (`google-services.json`) present in repository",
                explanation="Client Firebase configs are embedded in mobile binaries; ensure server-side Firestore/RTDB/Storage rules and API key restrictions are enforced.",
                recommended_fix="Verify Firebase Security Rules are non-public, disable unused Anonymous Auth, and restrict API keys in Google Cloud Console.",
                evidence=f"project_id={proj.get('project_id', 'unknown')}",
                tool="firebase_auditor",
                tags=["firebase", "inventory"],
            )
        )
    return findings


def audit_firebase(root: Path) -> list[Finding]:
    """Audit Firebase security rules and configuration files under root."""
    root = root.resolve()
    findings: list[Finding] = []

    for path in iter_project_files(root, include_dotfiles=False):
        rel = relative_posix(path, root)
        name = path.name
        text = read_text_safe(path)
        if text is None:
            continue

        if name in {"firestore.rules", "storage.rules"} or name.endswith(".rules"):
            findings.extend(_audit_firestore_or_storage_rules(rel, text))
        elif name == "database.rules.json":
            findings.extend(_audit_rtdb_rules(rel, text))
        elif name == "google-services.json":
            findings.extend(_audit_google_services(rel, text))

    return findings
