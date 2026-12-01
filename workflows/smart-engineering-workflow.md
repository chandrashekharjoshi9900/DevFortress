# Smart Engineering Workflow (13 Steps)

This is DevFortress's canonical task-execution pipeline implemented in `workflows/workflow_engine.py` and `.agents/skills/devfortress/SKILL.md`.

1. **Analyze the user's request** — Clarify objective, constraints, and risk profile (`direct`, `compact`, `deep`).
2. **Inspect the existing project** — Read relevant files, configs, and tests before touching anything.
3. **Identify the technology stack** — Run `python scripts/devfortress.py detect --root .`.
4. **Prepare an implementation plan** — Define scope, architecture, and verification targets (`templates/task-contract.json` for non-trivial changes).
5. **Select the appropriate skills** — Run `python scripts/devfortress.py plan --root . --task "<task>"` so only relevant skills run.
6. **Implement the requested functionality** — Write clean, modular, scoped code preserving existing data and behavior.
7. **Run code formatting and static analysis** — Run project formatters/linters/typecheckers and `python scripts/devfortress.py audit --root .`.
8. **Execute relevant automated tests** — Run unit, integration, widget, API, or E2E tests.
9. **Perform a security audit** — Audit OWASP Top 10, secrets, dependencies, Firebase rules, or Android security as applicable.
10. **Review UI/UX quality where applicable** — Run UI slop & accessibility checks when frontend/UI files exist or changed.
11. **Fix verified issues** — Remediate confirmed defects without introducing regressions.
12. **Run regression tests** — Re-execute tests and scanners *after* the last edit to ensure fresh evidence.
13. **Generate a final engineering report** — Produce `devfortress-report.json` and `devfortress-report.md` with explicit verdicts and remaining risks.
