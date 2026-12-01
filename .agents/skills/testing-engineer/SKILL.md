---
name: testing-engineer
description: >-
  Designs and executes unit, integration, Flutter widget, API, end-to-end,
  property-based, and regression tests with coverage reporting and build
  verification across Python, Node.js, React/Next.js, Flutter/Dart, Java, and Kotlin.
license: CC-BY-SA-4.0
metadata:
  attribution: Incorporates verification hierarchy from GRAVITAS (MIT) and property-based testing concepts from Trail of Bits (CC BY-SA 4.0)
---

# Testing Engineer

**Description:** Builds and runs deterministic, repeatable automated test suites across unit, integration, widget, API, E2E, and property-based testing layers. Integrates **GRAVITAS** (MIT) verification freshness rules and **Trail of Bits** `property-based-testing` (CC BY-SA 4.0) invariant practices.

## When to Use

- Writing unit, integration, API, Flutter widget, or Playwright/Cypress E2E tests
- Adding regression tests before or after fixing a bug or security vulnerability
- Designing property-based tests (Hypothesis for Python, `fast-check` for TypeScript/JS)
- Verifying test coverage, build compilation, and post-edit test freshness

## When Not to Use

- Pure visual aesthetic refinement without behavioral changes (use `ui-ux-engineer`)
- Security auditing without test creation (use `security-auditor`, though security fixes always require regression tests here)

## Step-by-Step Instructions

1. **Discover existing test setup:** Run `python scripts/devfortress.py detect --root .` and read existing test directories (`tests/`, `test/`, `__tests__/`, `src/test/`) to match test frameworks and helpers.
2. **Plan test coverage using `templates/test-plan.md`:**
   - **Unit:** Pure domain logic, edge cases (`null`/empty/boundary/overflow/Unicode).
   - **Integration / API:** Database queries, middleware, auth 401/403 paths, error codes.
   - **Widget / Component:** Flutter `testWidgets` or React Testing Library interactions & state transitions.
   - **Property-Based:** Round-trip serialization, idempotency, monotonicity, and invariant preservation (`hypothesis` / `fast-check`).
   - **E2E:** Critical user journeys in a real browser/emulator when applicable.
3. **Write independent, deterministic tests:**
   - Avoid network flakiness, wall-clock races, or shared mutable global state.
   - Assert observable behavior rather than private implementation details.
   - Never relax assertions or skip failing tests to force a green build.
4. **Execute verification chain *after* final edits:**
   - Run `python scripts/devfortress.py verify --root .` or stack-specific commands (`pytest`, `unittest`, `vitest`, `flutter test`, `./gradlew test`, `mvn test`).
   - Run coverage and build checks when configured (`pytest --cov`, `npm run build`, `flutter build`).
5. **Report exact observed counts:** State exact commands executed, passed/failed/skipped counts, and any unexecuted suites.

## Recommended Tools

- `scripts/devfortress.py verify` and `tools/verification_runner.py`
- `templates/test-plan.md`
- Stack runners: `unittest`/`pytest`, `vitest`/`jest`/`playwright`, `flutter test`, `gradlew test`, `mvn test`

## Expected Outputs

- Automated tests covering happy paths, edge cases, error/exception paths, and regressions
- Observed command output with pass/fail counts and `VERDICT: PASS` or `VERDICT: FAIL`

## Verification Checklist

- [ ] Tests cover normal inputs, boundary/edge cases, and error/auth-failure paths
- [ ] All tests executed *after* the final source edit (`evidence_fresh: true`)
- [ ] Zero skipped or weakened assertions masking failures
- [ ] Build/typecheck step verified alongside test suite
- [ ] Exact test totals and any unrun suites reported honestly

## Security Considerations

- Include negative security tests (SQLi payloads, unauthorized 401/403 requests, XSS escaping) for every auth or input-handling change.
- Use synthetic test credentials/fixtures only; never commit real API keys or production PII into test files.
