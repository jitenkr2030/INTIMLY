# Data model

- User: UUID identity, email, DOB, age assurance and account status.
- UserProfile: public profile fields, interests, city and visibility.
- FWBPreference: one-to-one preferences; relationship category is fixed.
- UserLike / UserPass: directional discovery decisions.
- Match: mutual like relationship.
- Conversation / Message: match-bound private communication.
- UserBlock: directional block; blocks close active match access.
- UserReport / ModerationCase: report intake and moderation queue.
- PrivacySetting: user-controlled visibility preferences.
- SubscriptionPlan / Subscription / Payment / ProfileBoost: monetization records.

Production additions: OTP attempt history, explicit consent versioning, identity-provider references, media metadata and malware scan state, message attachments, message receipts, audit events, data export/deletion jobs, payment webhook ledger, refunds, entitlements, trusted contacts, check-ins, moderation evidence, appeals, notification delivery, referral records and analytics events.
