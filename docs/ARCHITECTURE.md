# Architecture

## Runtime
- Django REST API is the source of truth for identity, preferences, matching, safety and entitlements.
- PostgreSQL stores relational product data.
- Redis backs Channels and Celery.
- Next.js is the responsive public/product web client.
- Expo Router is the Android/iOS client.
- Django Admin is the initial operations console; a dedicated role-aware dashboard is a follow-up implementation.

## Trust boundaries
- Never trust client-supplied verification or subscription state.
- Age assurance must be completed by a vetted provider or documented manual workflow before discovery.
- A match is created only after reciprocal likes.
- Conversation access is checked on every HTTP and WebSocket operation.
- Private media should be served through private object storage and expiring signed URLs.
- Provider webhook signatures and idempotency are mandatory before enabling real billing.

## FWB-only invariant
The relationship category is fixed to `friends_with_benefits` in the data model and is not exposed as a user-selectable category. Gender, orientation, age range, interests, boundaries and communication style are preference attributes.
