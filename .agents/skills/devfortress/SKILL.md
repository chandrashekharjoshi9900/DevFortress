---
name: devfortress
description: >-
  Master orchestration skill for DevFortress. Coordinates the 13-step Smart
  Agent Workflow across UI/UX design, software architecture, development,
  testing, code review, and defensive security auditing using task-based skill
  selection and evidence-backed verification.
license: CC-BY-SA-4.0
---

# DevFortress — Master Engineering Orchestrator

**Description:** Coordinates end-to-end software design, implementation, testing, code review, UI/UX polish, and defensive security verification by selecting only the DevFortress skills required for the task. Integrates reliability invariants from GRAVITAS (MIT).

## When to Use

- Multi-step feature implementation, architecture, or full-stack refactoring
- End-to-end engineering tasks combining development, UI/UX, testing, and security review
- Auditing an unfamiliar repository to produce a structured Quality Control report
- Coordinating multiple specialized DevFortress skills cleanly without overlap

## When Not to Use

- Single-concern questions or quick one-line lookups where direct inspection suffices
- Running a single specialized skill directly (for example, invoking `firebase-security` alone on `firestore.rules`)
- Tasks requesting unauthorized security testing or destructive operations without approval

## Step-by-Step Instructions

Execute the **13-Step Smart Agent Workflow** proportionally to task risk:

1. **Analyze the user's request:** Extract concrete goals, acceptance criteria, and risk level (`direct`, `compact`, `deep`).
2. **Inspect the existing project:** Read target files, configs, and tests before modifying anything. Never overwrite uninspected files.
3. **Identify the technology stack:** Run `python scripts/devfortress.py detect --root .` to detect stacks, declared validators, and available binaries.
4. **Prepare an implementation plan:** Define scope, impacted modules, and rollback/verification criteria (instantiate `templates/task-contract.json` for `compact`/`deep` work).
5. **Select the appropriate skills:** Run `python scripts/devfortress.py plan --root . --task "<summary>"` or select skills from the routing table below. Never load unrelated skills.
   - UI/visual craft -> `ui-ux-engineer`
   - React / Next.js / HTML-CSS-JS / Flutter UI -> `frontend-engineer`
   - Node.js / Python / REST API / SQL & NoSQL -> `backend-engineer`
   - Architecture / schema / modularization -> `software-architect`
   - OWASP / secrets / static analysis / dependencies -> `security-auditor`
   - Firebase Auth / Firestore / RTDB / Storage -> `firebase-security`
   - Android / Kotlin / Java mobile & APK -> `android-security`
   - Unit / integration / widget / E2E / PBT -> `testing-engineer`
   - Differential / context-first review -> `code-reviewer`
   - Latency / memory / query optimization -> `performance-engineer`
   - Root-cause reproduction & scoped bug patching -> `debugging-engineer`
6. **Implement the requested functionality:** Apply modular, scoped changes preserving existing behavior and user data.
7. **Run code formatting and static analysis:** Execute project linters/typecheckers (`ruff`, `eslint`, `tsc --noEmit`, `flutter analyze`) and `python scripts/devfortress.py audit --root .`.
8. **Execute relevant automated tests:** Run `python scripts/devfortress.py verify --root .` or targeted test suites via `testing-engineer`.
9. **Perform a security audit:** Run `security-auditor` (plus `firebase-security` or `android-security` when applicable).
10. **Review UI/UX quality where applicable:** Run `ui-ux-engineer` if frontend/UI files exist or changed.
11. **Fix verified issues:** Remediate confirmed defects without altering unrelated functionality; never auto-mark security issues resolved without retesting.
12. **Run regression tests:** Re-run full relevant tests and static checks *after* the final edit.
13. **Generate a final engineering report:** Run `python scripts/devfortress.py report --root .` and present findings, test evidence, and remaining risks.

## Recommended Tools

- `scripts/devfortress.py` (`detect`, `plan`, `audit`, `verify`, `report`)
- `workflows/workflow_engine.py`
- `tools/quality_report.py`
- `templates/task-contract.json` and `templates/engineering-report.md`

## Expected Outputs

- Task plan and selected skill roster
- Scoped code/configuration changes with preserved existing behavior
- Structured Quality Control report (`devfortress-report.json` and `devfortress-report.md`) with `VERDICT: PASS` or `VERDICT: FAIL`

## Verification Checklist

- [ ] Project stack and declared validators inspected before editing
- [ ] Only task-relevant skills activated
- [ ] Static analysis, tests, and security/UI checks executed *after* the last mutation
- [ ] Unexecuted external tools explicitly listed as coverage gaps
- [ ] Final Quality Control report includes severities, locations, fix status, test counts, and remaining risks

## Security Considerations

- Enforce defensive-only checks; redact all discovered secret literals before writing reports.
- Never bypass user approval for destructive migrations, deletions, or production config rewrites.
- Never mark a security finding `fixed_verified` unless the fix was retested and observed passing.
