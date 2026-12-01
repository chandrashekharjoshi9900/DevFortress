---
name: backend-engineer
description: >-
  Designs and implements reliable backend services, REST APIs, database schemas,
  authentication/authorization middleware, and structured error handling in
  Node.js, Python, Java, Kotlin, SQL, NoSQL, and Firebase backends.
license: CC-BY-SA-4.0
---

# Backend Engineer

**Description:** Builds modular, secure, well-tested server-side services, REST endpoints, SQL/NoSQL data access layers, and authentication/authorization flows across Node.js, Python, Java/Kotlin, and Firebase Admin integrations.

## When to Use

- Designing or implementing REST API endpoints, controllers, services, and repositories
- Modeling relational (SQL) or document (NoSQL/Firestore) schemas and migrations
- Implementing authentication, RBAC/ownership authorization, and input validation
- Adding structured error handling, logging, timeouts, and pagination

## When Not to Use

- Frontend component styling or UI layout work (use `frontend-engineer` / `ui-ux-engineer`)
- Dedicated deep vulnerability audits without feature implementation (use `security-auditor`)
- Pure high-level system decomposition with no code changes (use `software-architect`)

## Step-by-Step Instructions

1. **Inspect the backend architecture:** Read entry points, router definitions, database models/migrations, auth middleware, and existing tests.
2. **Layer cleanly:** Separate HTTP transport/validation (routes/schemas), domain logic (services), and persistence (repositories/queries).
3. **Validate all external inputs:** Enforce strict schema validation on request bodies, query params, path params, and headers; reject unexpected fields (prevent mass assignment).
4. **Enforce authn/authz by default:** Every non-public route must verify authentication *and* resource ownership or role permissions before reading or mutating data.
5. **Write safe data access:** Use parameterized queries/ORM bindings for SQL, bounded pagination for list queries, and transactions for multi-step writes.
6. **Standardize error handling & logging:** Return consistent error envelopes without leaking stack traces or internal secrets; log structured context excluding PII/tokens.
7. **Run backend tests and security scans:** Execute unit/API integration tests and `python scripts/devfortress.py audit --root .`.

## Recommended Tools

- `scripts/devfortress.py detect`, `audit`, `verify`
- `tools/security_scanner.py` and `tools/secret_scanner.py`
- Stack test runners: `pytest`, `unittest`, `npm test`, `./gradlew test`, `mvn test`

## Expected Outputs

- Modular backend routes, services, data models, and migrations
- Explicit request/response validation and authorization guards
- Passing API and unit tests covering happy paths, auth failures (401/403), and invalid inputs (400/422)

## Verification Checklist

- [ ] All inputs validated with explicit allowlisted schemas
- [ ] Parameterized queries used across all SQL/NoSQL calls
- [ ] AuthN and AuthZ (401/403) tested on protected endpoints
- [ ] Secrets loaded from environment/secret manager with fail-fast startup checks
- [ ] Unit and integration tests executed and passing after final edit

## Security Considerations

- Reject fail-open auth defaults (for example, `if (!token) next()` or trust of `x-admin` headers).
- Use `Argon2id`/`bcrypt`/`scrypt` for passwords and `hmac.compare_digest` / `crypto.timingSafeEqual` for token comparisons.
- Enforce timeouts, rate limits, and outbound URL allowlists on server-side HTTP fetches (SSRF defense).
