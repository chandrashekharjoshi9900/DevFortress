---
name: frontend-engineer
description: >-
  Builds modular, accessible, responsive frontend applications across React,
  Next.js, HTML/CSS/JavaScript, and Flutter/Dart with clean state management,
  component reusability, and build/test verification.
license: CC-BY-SA-4.0
---

# Frontend Engineer

**Description:** Implements production frontend features, component libraries, client routing, state management, and form validation for React, Next.js, HTML/CSS/JS, and Flutter/Dart applications.

## When to Use

- Building or refactoring UI components, pages, hooks, or Flutter widgets
- Implementing client-side state management, data fetching, loading/error/empty states
- Optimizing frontend responsiveness, accessibility (ARIA, keyboard nav), and bundle hygiene
- Integrating frontend clients with REST APIs or Firebase client SDKs

## When Not to Use

- Pure visual direction or aesthetic redesign without functional changes (use `ui-ux-engineer`)
- Backend API/database implementation (use `backend-engineer`)
- Deep security rules or APK binary auditing (use `firebase-security` / `android-security`)

## Step-by-Step Instructions

1. **Inspect project conventions:** Check `package.json`, `tsconfig.json`, `next.config.*`, or `pubspec.yaml`, existing design tokens, state patterns, and routing structure before writing code.
2. **Design modular component boundaries:** Separate presentational UI components from data-fetching/state hooks or Flutter controllers/notifiers. Avoid monolithic page components.
3. **Implement resilient UI states:** Every async view must handle loading, empty, error (with recovery action), and success states cleanly.
4. **Enforce accessibility and responsiveness:**
   - Use semantic HTML (`button`, `nav`, `main`, `label` + `for`) or Flutter `Semantics`.
   - Ensure keyboard navigation, visible focus states, and mobile-first responsive layouts.
5. **Validate forms and client boundaries:** Validate user input at the UI boundary (e.g., Zod/FormState) while remembering client validation is never a security boundary.
6. **Verify build, types, lint, and UI tests:** Run project typecheck (`tsc --noEmit`), lint (`eslint`), unit/widget tests (`vitest`, `jest`, `flutter test`), and `ui_slop_auditor` checks.

## Recommended Tools

- `scripts/devfortress.py detect` and `scripts/devfortress.py verify`
- `tools/ui_slop_auditor.py`
- Stack validators: `npm run lint`, `npx tsc --noEmit`, `npm test`, `flutter analyze`, `flutter test`

## Expected Outputs

- Reusable, typed frontend components/widgets with clean state separation
- Updated unit/component/widget tests covering interactions and edge cases
- Passing lint, typecheck, and build verification output

## Verification Checklist

- [ ] Existing conventions, theme tokens, and folder layout respected
- [ ] Loading, empty, error, and success states implemented for all async flows
- [ ] Accessible semantic elements and keyboard focus states present
- [ ] Zero TypeScript/Dart analyzer errors and zero new UI slop tells
- [ ] Component/widget tests executed and passing after final edit

## Security Considerations

- Never store JWTs, session secrets, or private keys in `localStorage` or hardcoded client constants.
- Never render untrusted user/API strings via `dangerouslySetInnerHTML` or `innerHTML` without strict sanitization.
- Treat client-side route guards and form checks as UX only; enforce authorization on the backend or in Firebase Security Rules.
