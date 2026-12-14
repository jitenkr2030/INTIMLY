# INTIMLY — Full-stack application starter

Premium, private, adults-only Friends-with-Benefits platform. The product has exactly one relationship category: **Friends with Benefits (FWB)**.

This repository contains a runnable modular Django/DRF backend, PostgreSQL + Redis Docker setup, Next.js web starter, Expo React Native mobile starter, API documentation, tests, and deployment/security checklists.

## Important implementation status
This is a substantial runnable foundation, not a claim that every production dependency is already integrated or legally approved. OTP delivery, third-party age/identity verification, payment-provider credentials, push credentials, AI moderation models, and production video calling require provider accounts and configuration. The code uses safe development adapters and clearly marked integration seams. Do not launch publicly until the security, moderation, age-assurance, legal, app-store and operational launch gates in `docs/PRODUCTION_CHECKLIST.md` are completed.

## Stack
- Backend: Python 3.12+, Django 5.2, Django REST Framework, PostgreSQL
- Realtime: Django Channels + Redis
- Async jobs: Celery + Redis
- Web: Next.js + TypeScript
- Mobile: Expo React Native + TypeScript
- API: `/api/v1/`

## Quick start (Docker)
1. Copy `.env.example` to `.env`.
2. Run `docker compose up --build`.
3. In another terminal: `docker compose exec backend python manage.py createsuperuser`.
4. Backend API: http://localhost:8000/api/v1/health/
5. Django admin: http://localhost:8000/admin/
6. Web: http://localhost:3000 (run separately; see below).

Docker starts PostgreSQL, Redis and Django. The initial migration is generated on startup for this starter; for production, commit reviewed migrations and remove automatic migration generation from the container command.

## Local backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp ../.env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Web
```bash
cd web
npm install
cp .env.example .env.local
npm run dev
```

## Mobile
```bash
cd mobile
npm install
npx expo start
```

## Core product rules
- 18+ only. A client-supplied age flag is never treated as verification.
- FWB is the only relationship category.
- A match requires mutual likes.
- Only matched conversation participants can read/send messages.
- Blocking prevents discovery and communication.
- Premium cannot bypass consent, matching, blocks or safety restrictions.
- Approximate city/distance only; never expose precise coordinates.
- Verification provider adapters are not enabled by default.

See `docs/` for architecture, API contracts, data model, security, deployment, moderation and production readiness.
