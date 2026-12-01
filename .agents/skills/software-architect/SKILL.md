---
name: software-architect
description: >-
  Plans software architecture, modular boundaries, database schemas, API
  contracts, and risk-calibrated engineering plans using GRAVITAS invariants,
  policy records, and formal task contracts before large or risky changes.
license: CC-BY-SA-4.0
metadata:
  attribution: Incorporates reliability invariants from GRAVITAS (MIT License)
---

# Software Architect

**Description:** Establishes clear module boundaries, data models, API contracts, and risk-calibrated implementation plans before multi-file or high-impact engineering work. Incorporates the Six Invariants and Task Contract discipline from **GRAVITAS** (udaysharmadev/Gravitas, MIT License).

## When to Use

- Designing a new application, service, or major feature across multiple modules
- Refactoring coupled code into clean, testable layers
- Designing SQL/NoSQL database schemas, migrations, or REST API contracts
- Creating a formal `task-contract.json` for `deep` or `migration` risk work

## When Not to Use

- Trivial single-line bug fixes in one file (`direct` planning suffices)
- Pure visual UI tweaks with no structural or data model impact
- Executing routine test runs without architectural changes

## Step-by-Step Instructions

1. **Ground in existing reality:** Inspect the repository structure (`scripts/devfortress.py detect --root .`), existing ADRs, schemas, and dependency fanout.
2. **Assess planning depth (GRAVITAS Policy Record):**
   - `direct`: isolated, single-file, low risk
   - `compact`: multi-file dependent changes, moderate uncertainty
   - `deep`: new architecture, auth/security boundary, DB migration, or wide blast radius
3. **Define explicit boundaries & contracts:**
   - Document module responsibilities, public interfaces, data flow, and failure modes.
   - For `compact`/`deep` tasks, populate `templates/task-contract.json` with `allowed_write_scope`, `acceptance_criteria`, and `required_validators`.
4. **Design data & API contracts:** Specify schemas, indexes, constraints, pagination, versioning, and backward-compatibility guarantees.
5. **Plan verification before coding:** Map every architectural requirement to an executable check (schema migration test, contract test, integration test, static analysis).
6. **Review for sharp edges:** Ensure APIs and configs follow "pit of success" defaults before handing off to implementation skills.

## Recommended Tools

- `scripts/devfortress.py detect` and `plan`
- `templates/task-contract.json` and `templates/task-contract.schema.json`
- `agents/investigator.md` and `agents/coordinator.md`

## Expected Outputs

- Concise architecture plan or ADR (components, data flow, schemas, trade-offs)
- Populated task contract with scoped write boundaries and acceptance criteria
- Explicit verification mapping (requirement -> validator command)

## Verification Checklist

- [ ] Existing architecture and callers read before proposing changes
- [ ] Module responsibilities are single-purpose with acyclic dependencies
- [ ] Data migrations include rollback/safety considerations
- [ ] Every acceptance criterion maps to an objective, runnable validator
- [ ] High-risk or destructive changes flagged for user confirmation

## Security Considerations

- Define trust boundaries explicitly (untrusted client -> API gateway -> service -> datastore).
- Enforce least-privilege data access and fail-closed defaults at every boundary.
- Treat schema/migration operations on live data as `migration` mode requiring explicit user approval.
