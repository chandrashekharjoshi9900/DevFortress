"""Shared data structures, file traversal, and redaction utilities for DevFortress."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterable, Iterator

SEVERITY_ORDER = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}

DEFAULT_EXCLUDED_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".venv",
    "venv",
    "env",
    "dist",
    "build",
    "target",
    ".dart_tool",
    ".gradle",
    ".idea",
    ".next",
    "coverage",
    "Pods",
}

TEXT_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".mjs",
    ".cjs",
    ".html",
    ".htm",
    ".css",
    ".scss",
    ".sass",
    ".vue",
    ".svelte",
    ".dart",
    ".kt",
    ".kts",
    ".java",
    ".xml",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".sql",
    ".rules",
    ".gradle",
    ".properties",
    ".env",
    ".sh",
    ".ps1",
    ".md",
}


@dataclass
class Finding:
    """Structured engineering, security, or UI/UX finding."""

    id: str
    category: str
    severity: str
    file: str
    line: int
    title: str
    explanation: str
    recommended_fix: str
    status: str = "open"
    evidence: str = ""
    tool: str = "devfortress"
    tags: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        """Return a JSON-serializable representation of the finding."""
        return asdict(self)


def normalize_severity(severity: str) -> str:
    """Normalize severity string to Critical/High/Medium/Low."""
    mapping = {
        "critical": "Critical",
        "high": "High",
        "medium": "Medium",
        "low": "Low",
    }
    return mapping.get(severity.strip().lower(), "Medium")


def redact_secret(value: str, visible_prefix: int = 4) -> str:
    """Redact a sensitive string so raw credentials never appear in logs or reports."""
    cleaned = value.strip()
    if len(cleaned) <= visible_prefix:
        return "***"
    return f"{cleaned[:visible_prefix]}***[REDACTED:{len(cleaned)}chars]"


def iter_project_files(
    root: Path,
    extensions: Iterable[str] | None = None,
    max_size_bytes: int = 1_000_000,
    include_dotfiles: bool = False,
) -> Iterator[Path]:
    """Yield source and configuration files under root while skipping vendor/build dirs."""
    root = root.resolve()
    allowed_exts = {ext.lower() for ext in extensions} if extensions is not None else None

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(root).parts
        if any(part in DEFAULT_EXCLUDED_DIRS for part in rel_parts):
            continue
        if not include_dotfiles and any(
            part.startswith(".") and part not in {".env", ".env.example", ".agents"}
            for part in rel_parts
        ):
            continue
        if allowed_exts is not None:
            if path.suffix.lower() not in allowed_exts and path.name.lower() not in allowed_exts:
                continue
        try:
            if path.stat().st_size > max_size_bytes:
                continue
        except OSError:
            continue
        yield path


def read_text_safe(path: Path) -> str | None:
    """Read UTF-8 text from a file, returning None on binary or unreadable files."""
    try:
        return path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None


def relative_posix(path: Path, root: Path) -> str:
    """Return a POSIX-style relative path when possible."""
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()
