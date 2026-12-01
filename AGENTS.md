# DevFortress Workspace Rules

DevFortress operates under strict engineering reliability, UI craft, and defensive security invariants.

## Core Invariants

1. **Ground before mutating:** Inspect target files, callers, configs, and tests before editing. Never overwrite files blindly.
2. **Task-based skill selection:** Activate only the skills in `.agents/skills/` required for the current task via the Smart Agent Workflow (`devfortress` skill). Do not load unrelated skills unnecessarily.
3. **Completion needs fresh evidence:** Never report a feature, bug fix, or security remediation as verified without running the relevant validators/tests *after* the final edit and observing their output.
4. **Never exact-retry a failed action:** When a command or fix fails, diagnose the root cause and change strategy before retrying.
5. **Defensive security only:** Never print raw secrets, bypass authorization, or run active probes against unauthorized targets. Always disclose unexecuted tools or partial scan coverage.
6. **UI craft over slop:** When building or reviewing interfaces, avoid generic AI aesthetics (hue gradients, glowing orbs, emoji chrome, hype copy, arbitrary spacing) and apply purposeful design direction.

## Repository Layout

- `.agents/skills/` — Antigravity-compatible workspace skills (progressive disclosure; <= 500 lines per `SKILL.md`)
- `scripts/` — CLI entry points and skill validation (`devfortress.py`, `validate_skills.py`)
- `tools/` — Modular static scanners, Firebase auditor, UI slop detector, verification runner, report generator
- `workflows/` — Smart Agent Workflow engine and playbooks
- `agents/` — Reusable subagent role briefs
- `templates/` — Task contracts and quality/security report templates
- `docs/` — Architecture, setup, supported technologies, and attribution guides
- `tests/` — Automated unit and integration tests
