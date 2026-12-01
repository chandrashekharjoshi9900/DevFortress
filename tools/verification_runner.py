"""Evidence-tracked verification runner for DevFortress.

Adapted from GRAVITAS (udaysharmadev/Gravitas, MIT License) verification
and evidence freshness concepts. Never reports unexecuted checks as passing.
"""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from tools.common import iter_project_files, relative_posix
from tools.project_detector import discover_validators


@dataclass
class ValidatorResult:
    """Result of a single validator command execution."""

    id: str
    kind: str
    command: list[str]
    executed: bool
    passed: bool
    exit_code: int | None
    duration_sec: float
    output: str
    note: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def compute_workspace_digest(root: Path) -> str:
    """Compute a deterministic SHA-256 digest of project source files for evidence freshness."""
    root = root.resolve()
    hasher = hashlib.sha256()
    for path in iter_project_files(root, include_dotfiles=False):
        rel = relative_posix(path, root)
        try:
            stat = path.stat()
        except OSError:
            continue
        hasher.update(f"{rel}:{stat.st_size}:{stat.st_mtime_ns}\n".encode("utf-8"))
    return hasher.hexdigest()


def run_validator(command: list[str], cwd: Path, validator_id: str = "custom", kind: str = "test", timeout: int = 300) -> ValidatorResult:
    """Execute one validator command safely without shell=True and capture structured evidence."""
    exe = command[0]
    if not Path(exe).exists() and shutil.which(exe) is None:
        return ValidatorResult(
            id=validator_id,
            kind=kind,
            command=command,
            executed=False,
            passed=False,
            exit_code=None,
            duration_sec=0.0,
            output="",
            note=f"Executable not found on PATH: {exe}",
        )

    started = time.monotonic()
    try:
        proc = subprocess.run(
            command,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout,
            shell=False,
        )
        duration = round(time.monotonic() - started, 3)
        combined = (proc.stdout or "") + (proc.stderr or "")
        return ValidatorResult(
            id=validator_id,
            kind=kind,
            command=command,
            executed=True,
            passed=proc.returncode == 0,
            exit_code=proc.returncode,
            duration_sec=duration,
            output=combined.strip(),
        )
    except subprocess.TimeoutExpired:
        duration = round(time.monotonic() - started, 3)
        return ValidatorResult(
            id=validator_id,
            kind=kind,
            command=command,
            executed=True,
            passed=False,
            exit_code=None,
            duration_sec=duration,
            output="",
            note=f"Timed out after {timeout}s",
        )
    except OSError as exc:
        duration = round(time.monotonic() - started, 3)
        return ValidatorResult(
            id=validator_id,
            kind=kind,
            command=command,
            executed=False,
            passed=False,
            exit_code=None,
            duration_sec=duration,
            output="",
            note=str(exc),
        )


def verify_project(
    root: Path,
    custom_commands: list[list[str]] | None = None,
    kinds: set[str] | None = None,
) -> dict[str, Any]:
    """Run discovered or custom validators and return a structured verification verdict."""
    root = root.resolve()
    digest_before = compute_workspace_digest(root)
    results: list[ValidatorResult] = []

    if custom_commands:
        for idx, cmd in enumerate(custom_commands, start=1):
            results.append(run_validator(cmd, root, validator_id=f"custom:{idx}", kind="custom"))
    else:
        validators = discover_validators(root)
        if kinds:
            validators = [v for v in validators if v["kind"] in kinds]
        for v in validators:
            results.append(
                run_validator(
                    list(v["command"]),
                    root,
                    validator_id=str(v["id"]),
                    kind=str(v["kind"]),
                )
            )

    executed = [r for r in results if r.executed]
    passed = [r for r in executed if r.passed]
    failed = [r for r in executed if not r.passed]
    skipped = [r for r in results if not r.executed]

    if not executed:
        verdict = "FAIL -- no validators executed"
    elif failed:
        verdict = f"FAIL -- {len(failed)} validator(s) failed"
    else:
        verdict = "PASS"

    digest_after = compute_workspace_digest(root)

    return {
        "root": str(root),
        "workspace_digest": digest_after,
        "evidence_fresh": digest_before == digest_after,
        "verdict": verdict,
        "summary": {
            "total": len(results),
            "executed": len(executed),
            "passed": len(passed),
            "failed": len(failed),
            "not_executed": len(skipped),
        },
        "results": [r.to_dict() for r in results],
    }
