# Changelog

All notable changes to **DevFortress** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-01

### Added
- **Unified Repository & Governance:** Added `LICENSE`, `THIRD_PARTY_NOTICES.md`, `LICENSES/`, `SECURITY.md`, `CONTRIBUTING.md`, `AGENTS.md`, and `GEMINI.md`.
- **Antigravity-Compatible Skills (`.agents/skills/`):**
  - `devfortress` master orchestration skill implementing the 13-step Smart Agent Workflow.
  - `ui-ux-engineer` integrating unslop's 9-pass UI/UX audit and refinement system.
  - `frontend-engineer`, `backend-engineer`, and `software-architect` integrating Gravitas invariants, contracts, and multi-stack engineering standards.
  - `security-auditor`, `firebase-security`, and `android-security` integrating Trail of Bits security auditing patterns, OWASP Top 10 checks, Firebase rules/config auditing, and APK inspection workflows.
  - `testing-engineer`, `code-reviewer`, `performance-engineer`, and `debugging-engineer` integrating property-based testing, differential/context-first review, baseline-first profiling, and reproduce-patch-prove debugging.
- **Modular Python CLI & Tooling (`scripts/`, `tools/`, `workflows/`):**
  - `scripts/devfortress.py` unified CLI (`detect`, `plan`, `audit`, `verify`, `report`, `validate-skills`).
  - `scripts/validate_skills.py` validator for Antigravity frontmatter, required sections, line budget, and relative references.
  - `tools/project_detector.py` technology stack & declared validator detector.
  - `tools/secret_scanner.py` redacted hardcoded credential & secret scanner.
  - `tools/security_scanner.py` multi-language static pattern scanner (SQLi, XSS, insecure defaults, dangerous APIs).
  - `tools/firebase_auditor.py` Firestore, Realtime DB, Storage rules & Firebase config auditor.
  - `tools/ui_slop_auditor.py` automated detector for generic AI-generated UI tells.
  - `tools/dependency_auditor.py` manifest hygiene & external audit availability checker.
  - `tools/verification_runner.py` evidence-tracked test/lint/build verification runner.
  - `tools/quality_report.py` structured Quality Control report builder (JSON + Markdown).
  - `workflows/workflow_engine.py` task-based skill selector and Smart Agent Workflow planner.
- **Agents, Templates, Docs, Integrations, and Tests:**
  - Subagent role specs in `agents/`, schemas & report templates in `templates/`, full guides in `docs/`, Antigravity install scripts & GitHub Actions CI in `integrations/`, and comprehensive `unittest` suite in `tests/`.
