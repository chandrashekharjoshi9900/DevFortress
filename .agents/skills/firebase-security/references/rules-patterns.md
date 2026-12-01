# Firebase Security Rules Patterns Reference

*Adapted from Trail of Bits `firebase-apk-scanner` vulnerability patterns (CC BY-SA 4.0).*

## Common Rationalizations to Reject

- *"It's read-only (`allow read: if true`), so it's fine"* — Exposes PII, internal IDs, and business records to unauthenticated scraping.
- *"We require login (`request.auth != null`)"* — If Anonymous Auth or open signup is enabled, any attacker can obtain a valid token and read/write every document lacking ownership checks.
- *"Our app only queries the user's own docs"* — Attackers query the Firebase REST/SDK endpoints directly, bypassing your client UI filters.

## Firestore Secure Pattern

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if false; // Fail-closed default
    }

    match /users/{userId} {
      allow read: if request.auth != null && request.auth.uid == userId;
      allow create: if request.auth != null
                    && request.auth.uid == userId
                    && !('role' in request.resource.data);
      allow update: if request.auth != null
                    && request.auth.uid == userId
                    && request.resource.data.role == resource.data.role;
    }
  }
}
```

## Realtime Database Secure Pattern

```json
{
  "rules": {
    ".read": false,
    ".write": false,
    "users": {
      "$uid": {
        ".read": "auth != null && auth.uid === $uid",
        ".write": "auth != null && auth.uid === $uid",
        ".validate": "newData.hasChildren(['displayName'])"
      }
    }
  }
}
```
