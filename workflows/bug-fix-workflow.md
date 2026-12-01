# Bug Fix & Root-Cause Workflow

1. **Reproduce first** — Create a minimal failing test or deterministic reproducer before editing production code.
2. **Diagnose root cause** — Inspect callers, state, and recent commits (`git diff` / `git log`). Never exact-retry a failed fix.
3. **Apply minimal scoped patch** — Fix the root cause cleanly without breaking adjacent contracts.
4. **Prove & check variants** — Verify the reproducer now passes and inspect sibling code for the same defect class.
5. **Regression verification** — Run `python scripts/devfortress.py verify --root .` after the final edit.
