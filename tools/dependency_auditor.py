"""Dependency manifest hygiene and audit capability checker for DevFortress.

Follows Trail of Bits supply-chain-risk-auditor principles: never claim CVE
cleanliness when lockfiles or vulnerability databases were not checked.
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any

from tools.common import Finding, read_text_safe, relative_posix


def audit_dependencies(root: Path) -> dict[str, Any]:
    """Inspect dependency manifests for pinning, install-script risk, and scanner readiness."""
    root = root.resolve()
    findings: list[Finding] = []
    manifests_found: list[str] = []

    pkg_path = root / "package.json"
    if pkg_path.exists():
        manifests_found.append("package.json")
        text = read_text_safe(pkg_path) or ""
        try:
            pkg = json.loads(text)
        except json.JSONDecodeError:
            pkg = {}
        if isinstance(pkg, dict):
            has_lock = any(
                (root / lf).exists()
                for lf in ("package-lock.json", "npm-shrinkwrap.json", "pnpm-lock.yaml", "yarn.lock")
            )
            if not has_lock and (pkg.get("dependencies") or pkg.get("devDependencies")):
                findings.append(
                    Finding(
                        id="DEP-NPM-NO-LOCKFILE",
                        category="Supply Chain",
                        severity="Medium",
                        file="package.json",
                        line=1,
                        title="Node.js project has dependencies without a lockfile",
                        explanation="Without a lockfile, installs can pull unreviewed transitive dependency updates.",
                        recommended_fix="Generate and commit `package-lock.json` (or `pnpm-lock.yaml`/`yarn.lock`) and use `npm ci` in CI.",
                        tool="dependency_auditor",
                        tags=["supply-chain"],
                    )
                )

            for section in ("dependencies", "devDependencies"):
                deps = pkg.get(section, {})
                if not isinstance(deps, dict):
                    continue
                for dep_name, version in deps.items():
                    if isinstance(version, str) and version.strip() in {"*", "latest", ""}:
                        findings.append(
                            Finding(
                                id="DEP-UNPINNED-VERSION",
                                category="Supply Chain",
                                severity="High",
                                file="package.json",
                                line=1,
                                title=f"Unpinned wildcard dependency `{dep_name}: {version}`",
                                explanation="Floating `*` or `latest` version specs allow arbitrary breaking or malicious releases.",
                                recommended_fix=f"Pin `{dep_name}` to an explicit semver range backed by a lockfile.",
                                evidence=f"{dep_name}: {version}",
                                tool="dependency_auditor",
                                tags=["supply-chain", "owasp-a06"],
                            )
                        )

            scripts = pkg.get("scripts", {})
            if isinstance(scripts, dict):
                for hook in ("preinstall", "install", "postinstall"):
                    if hook in scripts:
                        findings.append(
                            Finding(
                                id="DEP-INSTALL-SCRIPT",
                                category="Supply Chain",
                                severity="Low",
                                file="package.json",
                                line=1,
                                title=f"Lifecycle install hook `{hook}` defined in package.json",
                                explanation="Install-time hooks run automatically during `npm install` and should be reviewed for safety.",
                                recommended_fix="Verify the script is strictly necessary and audit its commands.",
                                evidence=f"{hook}: {str(scripts[hook])[:100]}",
                                tool="dependency_auditor",
                                tags=["supply-chain"],
                            )
                        )

    for req_file in root.glob("requirements*.txt"):
        rel = relative_posix(req_file, root)
        manifests_found.append(rel)
        text = read_text_safe(req_file) or ""
        for idx, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith(("#", "-r", "--")):
                continue
            if not re.search(r"(==|@|===)", stripped):
                findings.append(
                    Finding(
                        id="DEP-PY-UNPINNED",
                        category="Supply Chain",
                        severity="Low",
                        file=rel,
                        line=idx,
                        title=f"Unpinned Python requirement `{stripped}`",
                        explanation="Unpinned requirements may resolve differently across environments and mask vulnerable transitive updates.",
                        recommended_fix="Pin exact versions (`==`) or maintain a hash-verified lockfile (`uv.lock` / `pip-compile`).",
                        evidence=stripped,
                        tool="dependency_auditor",
                        tags=["supply-chain"],
                    )
                )

    pubspec = root / "pubspec.yaml"
    if pubspec.exists():
        manifests_found.append("pubspec.yaml")
        if not (root / "pubspec.lock").exists():
            findings.append(
                Finding(
                    id="DEP-DART-NO-LOCKFILE",
                    category="Supply Chain",
                    severity="Low",
                    file="pubspec.yaml",
                    line=1,
                    title="Dart/Flutter project missing `pubspec.lock`",
                    explanation="Application packages should commit `pubspec.lock` for reproducible dependency resolution.",
                    recommended_fix="Run `flutter pub get` (or `dart pub get`) and commit `pubspec.lock` for applications.",
                    tool="dependency_auditor",
                    tags=["supply-chain"],
                )
            )

    for gradle_file in list(root.glob("build.gradle*")) + list(root.glob("app/build.gradle*")):
        manifests_found.append(relative_posix(gradle_file, root))
        text = read_text_safe(gradle_file) or ""
        for idx, line in enumerate(text.splitlines(), start=1):
            if re.search(r"""implementation\s*\(?["'][^"']+:\+["']\)?""", line):
                findings.append(
                    Finding(
                        id="DEP-GRADLE-DYNAMIC",
                        category="Supply Chain",
                        severity="High",
                        file=relative_posix(gradle_file, root),
                        line=idx,
                        title="Dynamic `+` version specifier in Gradle dependency",
                        explanation="Dynamic `+` versions break build reproducibility and expose builds to unexpected upstream changes.",
                        recommended_fix="Pin explicit dependency versions and enable Gradle dependency verification.",
                        evidence=line.strip()[:120],
                        tool="dependency_auditor",
                        tags=["supply-chain"],
                    )
                )

    cve_scanners = {
        "npm_audit": shutil.which("npm") is not None and pkg_path.exists(),
        "pip_audit": shutil.which("pip-audit") is not None,
        "flutter_pub": shutil.which("flutter") is not None and pubspec.exists(),
    }

    return {
        "manifests_found": manifests_found,
        "findings": findings,
        "cve_scanners_available": cve_scanners,
        "cve_scan_executed": False,
        "coverage_note": (
            "Static manifest hygiene checked. Live CVE database lookup was not executed by this offline analyzer; "
            "run `npm audit` / `pip-audit` / `flutter pub outdated` when network & scanners are available."
        ),
    }
