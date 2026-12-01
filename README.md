<div align="center">

# DevFortress

**Unified AI Software Engineering, UI/UX Craft, Defensive Security & Quality Assurance Toolkit**

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-1f6feb?style=flat-square)](https://www.python.org/)
[![Dependencies: Zero](https://img.shields.io/badge/dependencies-zero%20stdlib-0e8a16?style=flat-square)](#installation)
[![Skills: 12 Antigravity](https://img.shields.io/badge/antigravity%20skills-12%20validated-2563eb?style=flat-square)](#skill-descriptions)
[![License: MIT & CC BY-SA 4.0](https://img.shields.io/badge/license-MIT%20%26%20CC%20BY--SA%204.0-475569?style=flat-square)](LICENSE)

*Design intentional interfaces. Architect reliable systems. Audit defensively. Prove every fix with fresh test evidence.*

[Quick Start](#quick-start) · [Antigravity Setup](#antigravity-setup) · [Smart Workflow](#smart-agent-workflow) · [Skills](#skill-descriptions) · [CLI Reference](#usage-examples) · [Security](#security-capabilities)

</div>

---

## Why DevFortress

AI coding agents move fast, but speed without discipline produces three recurring failures: generic template UIs ("AI slop"), unverified edits that break adjacent code, and shipped security misconfigurations.

**DevFortress** unifies three open-source engineering disciplines into one Antigravity-compatible skill suite and zero-dependency Python CLI:

| Pillar | Upstream Inspiration | What DevFortress Enforces |
|---|---|---|
| **UI/UX Craft** | [**unslop**](https://github.com/heydamir/unslop) by `@heydamir` (CC BY 4.0) | 5-line Product Direction, 9 ordered refinement passes, 4px grid, WCAG contrast, and automated slop detection |
| **Engineering Reliability** | [**GRAVITAS**](https://github.com/udaysharmadev/Gravitas) (MIT) | Inspect-before-edit, task contracts, risk-scaled planning, and fresh-evidence verification gates |
| **Defensive Security** | [**Trail of Bits Skills**](https://github.com/trailofbits/skills) (CC BY-SA 4.0) | OWASP Top 10 checks, insecure-default & sharp-edge auditing, Firebase/Android checks, and false-positive gating |

---

## Core Engines

- **UI/UX Engine** — Audits components and stylesheets for purple gradients, colored glows, decorative UI emojis, arbitrary off-grid spacing, and hype copy; enforces neutral ramps, `tabular-nums`, and mobile-first layouts.
- **Development Engine** — Plans modular architectures, database schemas, REST APIs, authentication/authorization boundaries, error handling, and baseline-measured performance optimizations.
- **Security Engine** — Scans for redacted secrets, SQL injection, XSS, command injection, TLS verification bypasses, insecure browser/mobile storage, Firebase `firestore.rules` / `database.rules.json` / `storage.rules` exposure, Android manifest flags, and dependency manifest risks.
- **Testing Engine** — Guides and runs unit, integration, Flutter widget, API, E2E, property-based, and regression test suites with workspace snapshot freshness tracking.
- **Code Review Engine** — Context-first differential reviews checking bugs, duplicated logic, architectural drift, naming, unused dependencies, and security regressions.

---

## Smart Agent Workflow

DevFortress uses task-based skill selection (`workflows/workflow_engine.py`) so agents activate **only** the skills required for the task and detected stack:

```mermaid
flowchart LR
  A[1-3. Analyze Request & Detect Stack] --> B[4-5. Plan & Select Skills]
  B --> C[6. Scoped Implementation]
  C --> D[7-8. Static Analysis & Tests]
  D --> E[9-10. Security & UI/UX Audit]
  E --> F[11-12. Fix & Re-Run Regression]
  F --> G[13. Quality Control Report]
```

1. Analyze the user's request (`direct`, `compact`, or `deep` risk).
2. Inspect existing files, callers, configs, and tests before mutating.
3. Identify technology stacks and declared validators (`devfortress.py detect`).
4. Prepare an implementation plan (`templates/task-contract.json` for non-trivial work).
5. Select only task-relevant skills (`devfortress.py plan`).
6. Implement scoped, modular changes preserving existing behavior and user data.
7. Run code formatting, static analysis, and `devfortress.py audit`.
8. Execute relevant automated tests (`devfortress.py verify`).
9. Perform a defensive security audit (`security-auditor`, `firebase-security`, `android-security`).
10. Review UI/UX quality where applicable (`ui-ux-engineer`).
11. Fix verified issues without altering unrelated behavior.
12. Re-run regression tests *after* the final edit.
13. Generate a structured JSON + Markdown Quality Control report (`devfortress.py report`).

---

## Architecture

```text
DevFortress/
├── .agents/skills/          # 12 Antigravity-compatible skills (orchestrator + 11 specialists)
├── agents/                  # Subagent role briefs (coordinator, investigator, security-verifier, ui-auditor, test-adversary, code-reviewer)
├── workflows/               # Smart Agent Workflow engine (workflow_engine.py) & markdown playbooks
├── scripts/                 # Unified CLI (devfortress.py) & SKILL.md validator (validate_skills.py)
├── tools/                   # Project detector, secret/security/Firebase/UI/dependency auditors, verifier, QC reporter
├── templates/               # Task contract JSON + schema, engineering/security/UI/test report templates
├── docs/                    # Architecture, Antigravity setup, supported tech, QC rules, skill catalog
├── tests/                   # Automated unittest suite covering skills, scanners, workflow, and CLI
├── integrations/            # Antigravity install scripts (ps1/sh) & GitHub Actions CI workflow
├── LICENSE & LICENSES/      # MIT + CC BY-SA 4.0 + preserved upstream licenses
└── THIRD_PARTY_NOTICES.md   # Full upstream attribution
```

See [docs/architecture.md](docs/architecture.md) for module responsibilities.

---

## Quick Start

### Prerequisites

- **Python 3.10+** (core DevFortress CLI, analyzers, and tests use the Python standard library only)
- **Git**
- Optional stack/security binaries when auditing target projects: `semgrep`, `apktool`, `npm`, `pip-audit`, `flutter`, `ruff`

### Installation & Local Verification

```bash
git clone https://github.com/chandrashekharjoshi9900/DevFortress.git
cd DevFortress

# 1. Validate all 12 Antigravity SKILL.md definitions
python scripts/validate_skills.py

# 2. Run the automated test suite
python -m unittest discover -s tests -v

# 3. Inspect this repository's stack and validators
python scripts/devfortress.py detect --root .
```

---

## Antigravity Setup

DevFortress follows the Google Antigravity workspace customization layout (`.agents/skills/`, `AGENTS.md`, `GEMINI.md`).

- **Use directly in this repository:** Open `DevFortress` in Antigravity; workspace rules and all 12 skills are discovered automatically.
- **Install into an existing project:**
  - Windows (PowerShell):
    ```powershell
    .\integrations\antigravity\install.ps1 -TargetProject "C:\path\to\your-project"
    ```
  - macOS / Linux (Bash):
    ```bash
    bash integrations/antigravity/install.sh /path/to/your-project
    ```
- **Install globally across all projects (`~/.gemini/config/skills`):**
  - Windows: `.\integrations\antigravity\install.ps1 -Global`
  - macOS / Linux: `bash integrations/antigravity/install.sh --global`

See [docs/antigravity-setup.md](docs/antigravity-setup.md) for details.

---

## Skill Descriptions

| Skill | Engine | Purpose |
|---|---|---|
| [`devfortress`](.agents/skills/devfortress/SKILL.md) | Master Orchestrator | Coordinates the 13-step Smart Agent Workflow and task-based skill routing |
| [`ui-ux-engineer`](.agents/skills/ui-ux-engineer/SKILL.md) | UI/UX Engine | Audits AI slop, sets Product Direction, executes 9 ordered refinement passes |
| [`frontend-engineer`](.agents/skills/frontend-engineer/SKILL.md) | Development Engine | Builds React, Next.js, HTML/CSS/JS, and Flutter/Dart UI components |
| [`backend-engineer`](.agents/skills/backend-engineer/SKILL.md) | Development Engine | Builds Node.js, Python, Java, REST APIs, SQL/NoSQL, and auth layers |
| [`software-architect`](.agents/skills/software-architect/SKILL.md) | Development Engine | Plans modular architecture, schemas, policies, and task contracts |
| [`security-auditor`](.agents/skills/security-auditor/SKILL.md) | Security Engine | Runs OWASP Top 10, redacted secrets, insecure-defaults, sharp-edges, and dependency checks |
| [`firebase-security`](.agents/skills/firebase-security/SKILL.md) | Security Engine | Audits Firebase Auth, Firestore, Realtime DB, Storage rules, and configs |
| [`android-security`](.agents/skills/android-security/SKILL.md) | Security Engine | Audits Android/Kotlin/Java manifests, network config, WebViews, storage, and APKs |
| [`testing-engineer`](.agents/skills/testing-engineer/SKILL.md) | Testing Engine | Writes and runs unit, integration, widget, API, E2E, and property-based tests |
| [`code-reviewer`](.agents/skills/code-reviewer/SKILL.md) | Code Review Engine | Performs context-first differential review for bugs, duplication, and security |
| [`performance-engineer`](.agents/skills/performance-engineer/SKILL.md) | Development Engine | Optimizes queries, concurrency, memory, and bundles using before/after baselines |
| [`debugging-engineer`](.agents/skills/debugging-engineer/SKILL.md) | Development Engine | Reproduces bugs, patches root causes cleanly, and proves fixes with regression tests |

See [docs/skills-catalog.md](docs/skills-catalog.md) for copy-ready example prompts for every skill.

---

## Usage Examples

```bash
# Detect technology stacks, declared validators, and available tools
python scripts/devfortress.py detect --root /path/to/app

# Generate a task-based skill selection & 13-step workflow plan
python scripts/devfortress.py plan --root /path/to/app --task "Audit Firestore rules and refine React dashboard UI"

# Run static security, secret (redacted), Firebase, dependency, and UI slop audits
python scripts/devfortress.py audit --root /path/to/app

# Execute discovered tests/linters/builds with freshness tracking
python scripts/devfortress.py verify --root /path/to/app

# Produce structured JSON + Markdown Quality Control reports
python scripts/devfortress.py report --root /path/to/app --out ./devfortress-reports
```

---

## Supported Technologies

DevFortress documents support only for stacks backed by implemented detection rules, skills, and automated checks:

- **Mobile & Cross-Platform:** Flutter & Dart, Android & Kotlin, Java
- **Frontend Web:** React, Next.js, HTML, CSS, JavaScript / TypeScript
- **Backend & APIs:** Node.js, Python, REST APIs
- **Data & Cloud:** SQL & NoSQL databases, Firebase Authentication, Firebase Firestore, Firebase Realtime Database

See [docs/supported-technologies.md](docs/supported-technologies.md) for the exact per-stack verification matrix.

---

## Security Capabilities & Quality Control

- **Defensive Auditing Only:** Hardcoded secrets (redacted automatically), SQLi, XSS, command injection, TLS verification bypasses, weak hashes, unsafe deserialization, insecure `localStorage` usage, Android manifest flags, Firebase security rules, and dependency hygiene.
- **No Unverified Closures:** Security findings cannot transition to `fixed_verified` without retest evidence (`tools/quality_report.py`).
- **Honest Coverage Reporting:** Uninstalled external scanners (`semgrep`, `apktool`, `pip-audit`, `npm audit`) are always surfaced under `unexecuted_checks` and `remaining_risks`.
- Read [SECURITY.md](SECURITY.md) and [docs/quality-control.md](docs/quality-control.md) for trust boundaries and report schemas.

---

## Testing Instructions

```bash
python scripts/validate_skills.py
python -m unittest discover -s tests -v
```

CI workflow configuration is included at [integrations/github-actions/devfortress-ci.yml](integrations/github-actions/devfortress-ci.yml).

---

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request and ensure all skill checks and automated tests pass.

---

## License & Attribution

- **CLI, Tools, Scripts, Tests & Templates:** [MIT License](LICENSES/MIT.txt) — Copyright (c) 2026 Chandra Shekhar Joshi (incorporating reliability patterns from **GRAVITAS**, `udaysharmadev/Gravitas`, Copyright (c) 2026 GRAVITAS Contributors).
- **Skills, Workflows, Agents & Documentation:** [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) (incorporating methodologies from **Trail of Bits Skills**, `trailofbits/skills`, CC BY-SA 4.0, and **unslop**, `heydamir/unslop`, by Damir Sokolovsky `@heydamir`, CC BY 4.0).

Complete upstream notices and citations are maintained in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
