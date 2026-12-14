# Production readiness checklist

## Product and safety
- [ ] FWB is the only relationship category across backend, web, mobile and marketing.
- [ ] Independent legal review of India and target-market obligations.
- [ ] Age assurance provider approved and integrated.
- [ ] Trust & Safety staff, escalation rota and response SLAs operational.
- [ ] Reporting, blocking, unmatching, appeals and account deletion tested.
- [ ] Non-consensual imagery and harassment workflows operational.
- [ ] Clear community standards and consent education.

## Engineering
- [ ] Replace development secrets and configure a secrets manager.
- [ ] Commit reviewed migrations; no runtime migration generation.
- [ ] Configure production PostgreSQL, Redis, object storage and CDN.
- [ ] JWT WebSocket auth and per-event authorization.
- [ ] Add full object-level authorization and automated IDOR tests.
- [ ] Add payment provider integration, signed webhooks and idempotency.
- [ ] Add push notification credentials and delivery handling.
- [ ] Add provider-based audio/video calling; do not build custom media infrastructure prematurely.
- [ ] Add AI moderation with human review and appeal.
- [ ] Load, soak, backup/restore and disaster-recovery tests.
- [ ] Sentry, metrics, logs, alerts and incident runbooks.
- [ ] OWASP ASVS/mobile security review and penetration test.

## Legal and app stores
- [ ] India DPDP/IT/intermediary/consumer/payment review as applicable.
- [ ] Privacy notice, terms, consent records and retention schedule.
- [ ] Grievance/contact details and law-enforcement request process.
- [ ] Apple and Google policy review for UGC, dating/sexual-content positioning and age rating.
- [ ] App privacy disclosures and deletion flows.
- [ ] Store assets, support URL and review account prepared.

## Launch
- [ ] Closed beta and abuse simulation.
- [ ] Moderation training and escalation testing.
- [ ] Payment sandbox and refund tests.
- [ ] Monitoring and on-call schedule.
- [ ] Rollback and feature-flag plan.
