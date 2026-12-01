#!/usr/bin/env python3
"""Validate all DevFortress skills against Antigravity and quality requirements."""

from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## When to Use",
    "## When Not to Use",
    "## Step-by-Step Instructions",
    "## Recommended Tools",
    "## Expected Outputs",
    "## Verification Checklist",
    "## Security Considerations",
]

MAX_SKILL_LINES = 500


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    """Parse simple YAML frontmatter key/value pairs from SKILL.md."""
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return None
    frontmatter_raw, sep, body = normalized[4:].partition("\n---\n")
    if not sep or not body.strip():
        return None

    fields: dict[str, str] = {}
    current_key: str | None = None
    for line in frontmatter_raw.splitlines():
        if not line.strip():
            continue
        if not line.startswith((" ", "\t")) and ":" in line:
            key, val = line.split(":", 1)
            current_key = key.strip()
            fields[current_key] = val.strip().strip('"').strip("'")
        elif current_key is not None:
            fields[current_key] = (fields[current_key] + " " + line.strip()).strip()
    return fields, body


def validate_skill_dir(skill_dir: Path) -> list[str]:
    """Return a list of validation errors for a single skill directory."""
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"{skill_dir.name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > MAX_SKILL_LINES:
        errors.append(f"{skill_dir.name}: SKILL.md has {len(lines)} lines (max {MAX_SKILL_LINES})")

    parsed = parse_frontmatter(text)
    if parsed is None:
        return [f"{skill_dir.name}: invalid or unclosed YAML frontmatter"]

    fields, body = parsed
    name = fields.get("name", "")
    description = fields.get("description", "")

    if not name:
        errors.append(f"{skill_dir.name}: frontmatter missing 'name'")
    elif not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append(f"{skill_dir.name}: skill name '{name}' must be lowercase kebab-case")
    elif name != skill_dir.name:
        errors.append(f"{skill_dir.name}: frontmatter name '{name}' does not match directory name")

    if not description or len(description) < 20:
        errors.append(f"{skill_dir.name}: frontmatter 'description' must be descriptive (>= 20 chars)")

    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"{skill_dir.name}: missing required section '{section}'")

    # Validate markdown relative links inside SKILL.md
    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", body):
        target = match.group(1).split("#", 1)[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (skill_dir / target).resolve()
        if not resolved.exists():
            errors.append(f"{skill_dir.name}: broken relative link '{target}'")

    return errors


def validate_all_skills(skills_root: Path) -> tuple[int, list[str]]:
    """Validate every skill folder under skills_root."""
    if not skills_root.exists():
        return 0, [f"Skills root not found: {skills_root}"]

    skill_dirs = sorted([p for p in skills_root.iterdir() if p.is_dir()])
    if not skill_dirs:
        return 0, [f"No skill directories found in {skills_root}"]

    all_errors: list[str] = []
    for skill_dir in skill_dirs:
        all_errors.extend(validate_skill_dir(skill_dir))
    return len(skill_dirs), all_errors


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    skills_root = Path(sys.argv[1]) if len(sys.argv) > 1 else repo_root / ".agents" / "skills"
    count, errors = validate_all_skills(skills_root)
    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        print(f"Validated {count} skill(s) with {len(errors)} error(s).")
        return 1
    print(f"PASS: Validated {count} skill(s) in {skills_root} with 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
