# DevFortress Architecture

DevFortress unifies three complementary capabilities into one modular repository:

1. **Craft (Unslop Engine):** Systematic 9-pass UI/UX audit and refinement + automated slop detection (`tools/ui_slop_auditor.py`, `.agents/skills/ui-ux-engineer/`).
2. **Reliability (GRAVITAS Runtime Principles):** Inspect-before-edit, task contracts, policy scaling (`eco` / `balanced` / `deep`), and evidence-freshness verification (`tools/verification_runner.py`, `.agents/skills/software-architect/`, `.agents/skills/devfortress/`).
3. **Security & Verification (Trail of Bits Methodologies):** Defensive static analysis, secrets scanning, insecure-default detection, Firebase rules auditing, Android/APK checks, false-positive gating, and reproduce-patch-prove debugging (`tools/secret_scanner.py`, `tools/security_scanner.py`, `tools/firebase_auditor.py`, `tools/dependency_auditor.py`).

## Architectural Layers

```text
+-------------------------------------------------------------------+
|                   Master Orchestrator (.agents/skills/devfortress)|
+-------------------------------------------------------------------+
          |                    |                     |
          v                    v                     v
+-------------------+ +------------------+ +------------------------+
| Workflow Engine   | | Specialized      | | Quality Control        |
| workflows/        | | Skills (11)      | | tools/quality_report   |
| workflow_engine.py| | .agents/skills/* | | verification_runner.py |
+-------------------+ +------------------+ +------------------------+
          |                                          |
          v                                          v
+-------------------------------------------------------------------+
| Static Analyzers & Detectors (tools/)                             |
| project_detector | secret_scanner | security_scanner              |
| firebase_auditor | ui_slop_auditor | dependency_auditor           |
+-------------------------------------------------------------------+
```
