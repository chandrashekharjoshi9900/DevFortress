"""Technology stack, validator, and tool availability detector for DevFortress.

Adapted in part from GRAVITAS (udaysharmadev/Gravitas, MIT License) validator
discovery concepts, extended across DevFortress's supported stacks.
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

from tools.common import iter_project_files, read_text_safe, relative_posix

SUPPORTED_STACKS = [
    "flutter_dart",
    "android_kotlin",
    "java",
    "react",
    "nextjs",
    "web_frontend",
    "nodejs",
    "python",
    "firebase_auth",
    "firebase_firestore",
    "firebase_rtdb",
    "rest_api",
    "sql_nosql",
]


def _read_json_safe(path: Path) -> dict[str, Any]:
    text = read_text_safe(path)
    if not text:
        return {}
    try:
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}


def detect_stacks(root: Path) -> dict[str, Any]:
    """Inspect a repository and return detected technology stacks and evidence."""
    root = root.resolve()
    files = list(iter_project_files(root, include_dotfiles=True))
    rel_paths = [relative_posix(p, root) for p in files]
    ext_counts: dict[str, int] = {}
    for p in files:
        ext = p.suffix.lower() or p.name.lower()
        ext_counts[ext] = ext_counts.get(ext, 0) + 1

    evidence: dict[str, list[str]] = {s: [] for s in SUPPORTED_STACKS}

    pkg_path = root / "package.json"
    pkg_json = _read_json_safe(pkg_path) if pkg_path.exists() else {}
    all_js_deps = {
        **pkg_json.get("dependencies", {}),
        **pkg_json.get("devDependencies", {}),
    }

    # Flutter & Dart
    pubspec = root / "pubspec.yaml"
    if pubspec.exists():
        pub_text = read_text_safe(pubspec) or ""
        evidence["flutter_dart"].append("pubspec.yaml")
        if "firebase_auth" in pub_text:
            evidence["firebase_auth"].append("pubspec.yaml:firebase_auth")
        if "cloud_firestore" in pub_text:
            evidence["firebase_firestore"].append("pubspec.yaml:cloud_firestore")
        if "firebase_database" in pub_text:
            evidence["firebase_rtdb"].append("pubspec.yaml:firebase_database")
    if ext_counts.get(".dart", 0) > 0:
        evidence["flutter_dart"].append(f"{ext_counts['.dart']} .dart file(s)")

    # Android & Kotlin
    if ext_counts.get(".kt", 0) > 0 or ext_counts.get(".kts", 0) > 0:
        evidence["android_kotlin"].append(
            f"{ext_counts.get('.kt', 0) + ext_counts.get('.kts', 0)} Kotlin file(s)"
        )
    for marker in ("AndroidManifest.xml", "build.gradle", "build.gradle.kts"):
        matches = [rp for rp in rel_paths if rp.endswith(marker)]
        for m in matches[:3]:
            text = read_text_safe(root / m) or ""
            if "com.android" in text or "<manifest" in text or "kotlin" in text:
                evidence["android_kotlin"].append(m)
            if "firebase-auth" in text:
                evidence["firebase_auth"].append(f"{m}:firebase-auth")
            if "firebase-firestore" in text:
                evidence["firebase_firestore"].append(f"{m}:firebase-firestore")
            if "firebase-database" in text:
                evidence["firebase_rtdb"].append(f"{m}:firebase-database")

    # Java
    if ext_counts.get(".java", 0) > 0:
        evidence["java"].append(f"{ext_counts['.java']} .java file(s)")
    if (root / "pom.xml").exists():
        evidence["java"].append("pom.xml")

    # React, Next.js, Node.js, HTML/CSS/JS
    if "react" in all_js_deps or "react-dom" in all_js_deps:
        evidence["react"].append("package.json:react")
    if "next" in all_js_deps or any(
        (root / cfg).exists() for cfg in ("next.config.js", "next.config.mjs", "next.config.ts")
    ):
        evidence["nextjs"].append("next dependency/config")

    web_exts = (".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte")
    web_count = sum(ext_counts.get(e, 0) for e in web_exts)
    if web_count > 0:
        evidence["web_frontend"].append(f"{web_count} web frontend file(s)")

    if pkg_path.exists():
        backend_deps = {"express", "fastify", "koa", "hono", "@nestjs/core", "firebase-admin", "pg", "mysql2", "mongoose"}
        matched_backend = sorted(backend_deps.intersection(all_js_deps))
        if matched_backend:
            evidence["nodejs"].append(f"package.json:{','.join(matched_backend)}")
        elif "start" in pkg_json.get("scripts", {}) and not evidence["react"] and not evidence["nextjs"]:
            evidence["nodejs"].append("package.json:scripts.start")

    # Python
    for marker in ("pyproject.toml", "requirements.txt", "setup.py", "Pipfile"):
        if (root / marker).exists():
            evidence["python"].append(marker)
    if ext_counts.get(".py", 0) > 0:
        evidence["python"].append(f"{ext_counts['.py']} .py file(s)")

    # Firebase configs & JS SDKs
    for fb_file, target in (
        ("firestore.rules", "firebase_firestore"),
        ("database.rules.json", "firebase_rtdb"),
    ):
        if any(rp.endswith(fb_file) for rp in rel_paths):
            evidence[target].append(fb_file)
    if "firebase" in all_js_deps or "firebase-admin" in all_js_deps:
        evidence["firebase_auth"].append("package.json:firebase")
        evidence["firebase_firestore"].append("package.json:firebase")
    if (root / "firebase.json").exists():
        fb_json = _read_json_safe(root / "firebase.json")
        if "firestore" in fb_json:
            evidence["firebase_firestore"].append("firebase.json:firestore")
        if "database" in fb_json:
            evidence["firebase_rtdb"].append("firebase.json:database")
        if "auth" in fb_json or "hosting" in fb_json:
            evidence["firebase_auth"].append("firebase.json")

    # REST API & SQL/NoSQL
    for rp in rel_paths:
        if rp.endswith(("openapi.yaml", "openapi.yml", "openapi.json", "swagger.json", "swagger.yaml")):
            evidence["rest_api"].append(rp)
        if rp.endswith(".sql") or rp.endswith("schema.prisma"):
            evidence["sql_nosql"].append(rp)

    for rp in rel_paths[:200]:
        if rp.startswith(("tests/", "test/", "__tests__/")):
            continue
        p = root / rp
        if p.suffix.lower() not in {".py", ".js", ".ts", ".java", ".kt", ".dart"}:
            continue
        if p.name in {"project_detector.py", "firebase_auditor.py", "security_scanner.py", "workflow_engine.py"}:
            continue
        text = read_text_safe(p)
        if not text:
            continue
        if re.search(r"@(Get|Post|Put|Delete|RequestMapping)|@(app|router)\.(get|post|put|delete)|app\.(get|post|put|delete)\(", text):
            if rp not in evidence["rest_api"]:
                evidence["rest_api"].append(rp)
        if re.search(r"(SELECT\s+.+\s+FROM|sqlite3|psycopg|sqlalchemy|mongoose|prisma|firestore|RoomDatabase)", text, re.IGNORECASE):
            if rp not in evidence["sql_nosql"]:
                evidence["sql_nosql"].append(rp)
        if re.search(r"firebase[_.]?auth|FirebaseAuth|getAuth\(", text):
            if rp not in evidence["firebase_auth"]:
                evidence["firebase_auth"].append(rp)

    detected = [stack for stack, ev in evidence.items() if ev]
    has_tests = any(
        (root / d).exists() for d in ("tests", "test", "spec", "__tests__")
    ) or any("_test." in rp or ".test." in rp or ".spec." in rp for rp in rel_paths)

    return {
        "root": str(root),
        "detected_stacks": detected,
        "evidence": {k: v[:5] for k, v in evidence.items() if v},
        "total_files": len(files),
        "has_tests": has_tests,
    }


def discover_validators(root: Path) -> list[dict[str, Any]]:
    """Discover project-declared test, lint, and build validators."""
    root = root.resolve()
    validators: list[dict[str, Any]] = []

    pkg_path = root / "package.json"
    if pkg_path.exists():
        pkg = _read_json_safe(pkg_path)
        scripts = pkg.get("scripts", {})
        if isinstance(scripts, dict):
            for name in ("test", "lint", "typecheck", "build"):
                if name in scripts and isinstance(scripts[name], str):
                    kind = "test" if name == "test" else ("build" if name == "build" else "lint")
                    validators.append(
                        {
                            "id": f"npm:{name}",
                            "kind": kind,
                            "command": ["npm", "run", name] if name != "test" else ["npm", "test"],
                            "source": "package.json",
                        }
                    )

    if (root / "pyproject.toml").exists() or (root / "tests").exists():
        py_exec = sys.executable
        if (root / "tests").exists():
            validators.append(
                {
                    "id": "python:unittest",
                    "kind": "test",
                    "command": [py_exec, "-m", "unittest", "discover", "-s", "tests", "-v"],
                    "source": "tests/",
                }
            )
        pyproject_text = read_text_safe(root / "pyproject.toml") or ""
        if "[tool.pytest" in pyproject_text and shutil.which("pytest"):
            validators.append(
                {
                    "id": "python:pytest",
                    "kind": "test",
                    "command": [py_exec, "-m", "pytest", "-q"],
                    "source": "pyproject.toml",
                }
            )
        if "[tool.ruff" in pyproject_text and shutil.which("ruff"):
            validators.append(
                {
                    "id": "python:ruff",
                    "kind": "lint",
                    "command": ["ruff", "check", "."],
                    "source": "pyproject.toml",
                }
            )

    if (root / "pubspec.yaml").exists():
        validators.append(
            {
                "id": "flutter:analyze",
                "kind": "lint",
                "command": ["flutter", "analyze"],
                "source": "pubspec.yaml",
            }
        )
        if (root / "test").exists():
            validators.append(
                {
                    "id": "flutter:test",
                    "kind": "test",
                    "command": ["flutter", "test"],
                    "source": "pubspec.yaml",
                }
            )

    if (root / "gradlew").exists() or (root / "gradlew.bat").exists():
        cmd = ["gradlew.bat", "test"] if sys.platform.startswith("win") else ["./gradlew", "test"]
        validators.append(
            {
                "id": "gradle:test",
                "kind": "test",
                "command": cmd,
                "source": "gradlew",
            }
        )

    if (root / "pom.xml").exists():
        validators.append(
            {
                "id": "maven:test",
                "kind": "test",
                "command": ["mvn", "test"],
                "source": "pom.xml",
            }
        )

    return validators


def probe_available_tools() -> dict[str, bool]:
    """Report which external engineering and security binaries exist on PATH."""
    tools = [
        "git",
        "python",
        "node",
        "npm",
        "flutter",
        "dart",
        "java",
        "gradle",
        "mvn",
        "semgrep",
        "codeql",
        "apktool",
        "pip-audit",
        "ruff",
    ]
    return {t: shutil.which(t) is not None for t in tools}


def inspect_project(root: Path) -> dict[str, Any]:
    """Run full project reconnaissance without modifying any files."""
    stack_info = detect_stacks(root)
    validators = discover_validators(root)
    tools = probe_available_tools()

    total_files = stack_info["total_files"]
    if total_files < 15:
        budget = "eco"
    elif total_files < 150:
        budget = "balanced"
    else:
        budget = "deep"

    return {
        **stack_info,
        "validators": validators,
        "available_tools": tools,
        "suggested_profile": budget,
    }
