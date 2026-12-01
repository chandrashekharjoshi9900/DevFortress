---
name: code-reviewer
description: >-
  Conducts context-first and differential code reviews to detect bugs, duplicate
  logic, architectural drift, performance bottlenecks, unused dependencies,
  naming inconsistencies, and security issues, producing actionable severity-ranked reports.
license: CC-BY-SA-4.0
metadata:
  attribution: Incorporates differential-review, audit-context-building, and fp-check from Trail of Bits (CC BY-SA 4.0) and GRAVITAS review gates (MIT)
---

# Code Reviewer

**Description:** Evaluates pull requests, diffs, and modules systematically to uncover correctness bugs, security flaws, maintainability issues, and test gaps. Integrates `differential-review`, `audit-context-building`, and `fp-check` principles from **Trail of Bits Skills** (CC BY-SA 4.0) and **GRAVITAS** (MIT).

## When to Use

- Reviewing uncommitted changes, branch diffs, pull requests, or existing modules
- Identifying duplicate code, dead code, unused dependencies, or leaky abstractions
- Auditing code quality, error handling, naming conventions, and test adequacy
- Triaging static analysis output to eliminate false positives before reporting

## When Not to Use

- Implementing large new features from scratch (use `software-architect` + `frontend-engineer`/`backend-engineer`)
- Performing deep dedicated cryptographic/binary security audits alone (pair with `security-auditor`)

## Step-by-Step Instructions

1. **Build context before judging diffs:**
   - Read changed files in full alongside their callers, callees, schemas, and tests (`git diff` alone is insufficient for side-effect analysis).
2. **Run automated analyzers first:**
   - Run project linters/typecheckers and `python scripts/devfortress.py audit --root .`.
3. **Inspect across 6 review dimensions:**
   - **Correctness & Edge Cases:** Off-by-one errors, null/None handling, race conditions, swallowed exceptions, unclosed resources.
   - **Architecture & Modularity:** God functions, duplicated blocks that should share a helper, circular imports, violated layer boundaries.
   - **Security:** Input validation gaps, authz checks on new endpoints, secret handling, insecure defaults.
   - **Performance:** N+1 queries, blocking I/O in async loops, unbounded allocations.
   - **Maintainability & Hygiene:** Unused imports/dependencies, misleading names, missing docstrings on public APIs, inconsistent error formats.
   - **Tests:** Missing unit/regression tests for modified branches.
4. **Apply False-Positive Gate:** Verify every reported issue against actual surrounding code before including it in the report.
5. **Deliver an actionable Quality Control report:** Rank findings as `Critical`, `High`, `Medium`, or `Low` with exact `file:line`, rationale, and concrete fix recommendations.

## Recommended Tools

- `scripts/devfortress.py audit` and `verify`
- `git diff` / `git log` for differential history context
- `agents/code-reviewer.md` and `templates/engineering-report.md`

## Expected Outputs

- Severity-ranked review findings (`Critical` / `High` / `Medium` / `Low`) with exact file/line references
- Summary of architectural/test gaps and concrete refactoring suggestions
- Clear release recommendation (`Approve`, `Request Changes`, or `Blocked`)

## Verification Checklist

- [ ] Surrounding callers and tests read alongside every changed file
- [ ] All findings verified against actual code (no speculative claims)
- [ ] Duplicate code, error handling, naming, and unused dependency checks performed
- [ ] Relevant test/lint commands executed or explicitly marked unexecuted

## Security Considerations

- Treat missing authorization checks, injection paths, and hardcoded secrets as `Critical`/`High` blockers.
- Never approve changes whose security fixes lack corresponding regression tests.
