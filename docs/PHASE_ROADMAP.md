# Six-phase delivery mapping

| Phase | Included foundation | Additional work required before production |
|---|---|---|
| 1 Foundation | Django project, PostgreSQL, user model, adult DOB validation, profile, FWB preferences, Django admin | OTP, provider age assurance, identity verification, consent ledger, account recovery |
| 2 Discovery & matching | Profile feed, age preference, like/pass, mutual match, basic match API | Advanced bidirectional preferences, distance index, ranking, verified-provider integration, impression analytics |
| 3 Communication & safety | Match-bound conversation, Channels chat, block, report, moderation case, privacy settings | Media uploads, push provider, human moderation console, JWT WebSocket auth, safety check-in |
| 4 Monetization | Plans, subscription records, free plan enrollment, payment models | Razorpay/Cashfree/store billing SDKs, webhook verification, refunds, boosts checkout, revenue reports |
| 5 Web & advanced | Next.js responsive marketing/product shell, Expo mobile shell, admin via Django | Full authenticated web/mobile flows, AI model/provider, fraud rules, video/audio provider, i18n |
| 6 Production | Docker, settings, tests, docs, deployment checklist | Load/pen tests, legal review, store submissions, observability, beta ops and production deployment |

The project structure is complete enough to begin engineering and local integration. Provider-dependent and operational items are explicitly not represented as completed.
