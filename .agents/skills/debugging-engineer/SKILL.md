---
name: debugging-engineer
description: >-
  Reproduces bugs deterministically, performs root-cause diagnosis without
  exact-retrying failed approaches, applies minimal scoped patches, and proves
  fixes with regression tests and validation evidence.
license: CC-BY-SA-4.0
metadata:
  attribution: Incorporates patching-bugs workflow from Trail of Bits (CC BY-SA 4.0) and GRAVITAS failure-recovery invariant (MIT)
---

# Debugging Engineer

**Description:** Systematically isolates, reproduces, patches, and verifies software defects. Combines **Trail of Bits** `patching-bugs` (reproduce -> patch -> prove -> regression, CC BY-SA 4.0) with **GRAVITAS** Invariant #4 (*never exact-retry a failed approach without changing diagnosis, context, or strategy*, MIT).

## When to Use

- Investigating failing tests, runtime crashes, stack traces, or production bug reports
- Fixing regressions across commits or pull requests
- Isolating intermittent state, async race, or boundary-condition defects
- Verifying a candidate bug patch with a failing-then-passing reproducer

## When Not to Use

- Designing greenfield features or architectures (use `software-architect`)
- Broad codebase security audits without a specific defect to isolate (use `security-auditor`)

## Step-by-Step Instructions

1. **Gather failure evidence:** Read the exact error message, stack trace, failing test output, and recent git history (`git log -n 5`, `git diff`) before forming hypotheses.
2. **Create a minimal failing reproducer:**
   - Write or isolate a test case that reproduces the failure reliably *before* editing production code.
   - Record baseline failure output.
3. **Trace root cause (not just symptoms):**
   - Inspect data flow, state transitions, assumptions, and callers around the failure site.
   - If a hypothesis or fix attempt fails, **stop and revise the diagnosis** — never repeat the exact same edit or command blindly.
4. **Apply a minimal, scoped patch:**
   - Fix the underlying defect cleanly without refactoring unrelated modules or altering public contracts unexpectedly.
5. **Prove the fix and run regression tests:**
   - Re-run the reproducer test and verify it now passes.
   - Run the broader affected test suite (`python scripts/devfortress.py verify --root .`) and static checks to confirm zero regressions.
6. **Document root cause and proof:** Summarize root cause, modified lines, reproducer result before/after, and regression suite verdict.

## Recommended Tools

- `scripts/devfortress.py verify` and `tools/verification_runner.py`
- `git bisect` / `git diff` for regression localization
- Stack debuggers & test runners (`pytest -x --tb=short`, `unittest`, `node --inspect`, `flutter test`)

## Expected Outputs

- Reproducible failing test case converted into a passing regression test
- Minimal, root-cause patch
- Before/after command evidence showing failure -> verified pass

## Verification Checklist

- [ ] Bug reproduced deterministically before applying the fix
- [ ] Root cause explained (no speculative band-aids or swallowed exceptions)
- [ ] Reproducer test fails on unpatched code and passes after patch
- [ ] Broader test suite & linter executed after final edit with `VERDICT: PASS`

## Security Considerations

- Ensure bug patches do not introduce fail-open fallbacks, suppressed auth checks, or stack-trace leaks in API responses.
- When fixing a security bug, check sibling functions/files for the same vulnerability variant before closing.
