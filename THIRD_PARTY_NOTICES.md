# Third-Party Notices and Attribution

DevFortress stands on the shoulders of three open-source projects. Original authorship, copyright notices, and licenses are preserved below.

---

## 1. unslop

- **Author:** Damir Sokolovsky ([@heydamir](https://x.com/heydamir))
- **Source Repository:** <https://github.com/heydamir/unslop>
- **Website:** <https://heydamir.design/unslop>
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **How DevFortress Uses It:**
  - The 9-pass UI/UX refinement methodology (Spacing, Color, Icons, Copy, Type, Layout, Details, Visuals, Motion), slop sign catalog, design token principles, and RTL checklist inform `.agents/skills/ui-ux-engineer/` and `tools/ui_slop_auditor.py`.
  - Original credit to Damir Sokolovsky (`@heydamir`) is preserved in the UI/UX skill and reference files as required by CC BY 4.0.

---

## 2. GRAVITAS

- **Authors:** Uday Sharma and GRAVITAS Contributors
- **Source Repository:** <https://github.com/udaysharmadev/Gravitas>
- **License:** MIT License
- **Copyright:** Copyright (c) 2026 GRAVITAS Contributors
- **How DevFortress Uses It:**
  - The Six Invariants (ground before mutating, stay in scope, completion needs evidence, never exact-retry a failure, satisfy the contract, mark uncertainty), Verification Hierarchy, Policy/Decision Records, task contract schemas, project/validator discovery pattern, and skill validation approach inform `.agents/skills/software-architect/`, `.agents/skills/devfortress/`, `.agents/skills/performance-engineer/`, `scripts/detect_project.py`, `tools/verification_runner.py`, and `templates/task-contract.schema.json`.

---

## 3. Trail of Bits Skills

- **Author:** Trail of Bits (<https://www.trailofbits.com/>)
- **Source Repository:** <https://github.com/trailofbits/skills>
- **License:** Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)
- **How DevFortress Uses It:**
  - Security auditing, verification, and debugging concepts are adapted into `.agents/skills/security-auditor/`, `.agents/skills/firebase-security/`, `.agents/skills/android-security/`, `.agents/skills/code-reviewer/`, `.agents/skills/testing-engineer/`, and `.agents/skills/debugging-engineer/`, including:
    - `sharp-edges` ("pit of success" API/config auditing)
    - `insecure-defaults` (fail-open, fallback secrets, default credentials auditing)
    - `static-analysis` (Semgrep/CodeQL/SARIF workflow principles)
    - `supply-chain-risk-auditor` (evidence-bounded dependency coverage reporting)
    - `firebase-apk-scanner` (Android APK & Firebase misconfiguration patterns)
    - `fp-check` (false-positive verification gates)
    - `differential-review` & `audit-context-building` (context-first code review)
    - `property-based-testing` (invariant/property testing workflows)
    - `patching-bugs` (reproduce, scoped patch, proof, regression verification)
  - In accordance with CC BY-SA 4.0, all adapted skill documentation in DevFortress is shared under CC BY-SA 4.0 with explicit attribution to Trail of Bits.
