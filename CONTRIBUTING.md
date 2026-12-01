# Contributing to DevFortress

Thank you for helping make **DevFortress** a reliable, secure, and well-crafted AI engineering toolkit.

## Contribution Principles

1. **Inspect before modifying:** Always read existing skills, scripts, and tests before making changes.
2. **Evidence-backed changes:** Every code or validator change must include automated tests in `tests/`.
3. **Skill compliance:** Every skill in `.agents/skills/<skill-name>/SKILL.md` must pass `python scripts/validate_skills.py`.
4. **No unverified claims:** Never document a supported technology, scanner check, or capability unless it is actually implemented and tested.
5. **Respect attribution & licenses:** Preserve upstream credits in `THIRD_PARTY_NOTICES.md` and follow the dual-clarity licensing in `LICENSE`.

## Local Validation Checklist

Run the full local validation suite before opening a pull request:

```bash
python scripts/validate_skills.py
python -m unittest discover -s tests -v
python scripts/devfortress.py detect --root .
```

## Authoring a New Skill

1. Create `.agents/skills/<kebab-case-name>/SKILL.md`.
2. Include valid YAML frontmatter with `name` (matching folder name) and third-person `description`.
3. Include all required sections:
   - Skill heading & description
   - `## When to Use`
   - `## When Not to Use`
   - `## Step-by-Step Instructions`
   - `## Recommended Tools`
   - `## Expected Outputs`
   - `## Verification Checklist`
   - `## Security Considerations`
4. Keep `SKILL.md` concise (<= 500 lines); place detailed catalogs or examples in `references/`.
5. Run `python scripts/validate_skills.py` to confirm compliance.

## Pull Request Process

- Summarize what changed and why.
- Paste actual test & validator output in your PR description.
- Tag security-sensitive changes so maintainers can review static checks and trust boundaries.
