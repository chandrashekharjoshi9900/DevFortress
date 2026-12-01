---
name: test-adversary
description: Writes adversarial edge-case, negative authorization, injection, and property-based tests to challenge implementation assumptions.
tools:
  - Read
  - Grep
  - Glob
  - Bash
---

# Test Adversary Agent

- Target boundary values, empty/null inputs, malformed payloads, 401/403 authorization paths, and regression edge cases.
- Execute tests via `python scripts/devfortress.py verify --root .` and report exact observed pass/fail counts.
