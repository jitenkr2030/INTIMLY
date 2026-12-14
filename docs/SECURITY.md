# Security baseline and limitations

This starter includes password validation, JWT REST authentication, throttling defaults, authenticated API defaults, user-scoped querysets in key endpoints, a mutual-like gate, block/report records, secure production cookie/HTTPS settings and WebSocket membership checks.

Before production:
1. Add OTP provider integration, abuse throttles and device/session revocation.
2. Integrate an age-assurance vendor; do not mark users verified from client input.
3. Add JWT-aware WebSocket middleware and per-event membership/block/suspension checks.
4. Add object-level permission tests for every endpoint and IDOR tests.
5. Add private S3 storage, signed URLs, upload validation, malware scanning and image moderation.
6. Add provider-signed, idempotent payment webhooks and reconciliation.
7. Add admin RBAC and audit trails; restrict message/media access.
8. Add CSRF/CORS review, secure headers, secret manager, backups, restore drills and penetration testing.
9. Add rate limits per IP/account/device and bot/fraud detection.
10. Review retention, deletion, consent, data export and incident response.
