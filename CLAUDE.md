# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Django REST Framework backend ("Green Citizen | Make Your Life Healthier") with JWT auth, Celery task queue, Redis caching, and PostgreSQL. Time zone is Asia/Tashkent.

## Commands

```bash
# Install dependencies
pip install -r requirements-dev.txt

# Run development server
python manage.py runserver

# Migrations
python manage.py makemigrations
python manage.py migrate

# Celery worker (required for verification code sending)
celery -A core worker -l info

# Celery beat scheduler
celery -A core beat -l info --scheduler django_celery_beat.schedulers:DatabaseScheduler

# Run tests
python manage.py test apps.<app_name>
python manage.py test apps.users.tests.test_views  # single test module
```

## Settings & Environment

Settings are split into `core/settings/base.py`, `dev.py`, and `prod.py`. The active module is controlled by `DJANGO_SETTINGS_MODULE` in `core/.env`.

Key env vars in `core/.env`:
- `DJANGO_SETTINGS_MODULE` — `core.settings.dev` or `core.settings.prod`
- `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` — PostgreSQL connection
- `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHANNEL_ID` — optional; enables error alerts via Telegram bot

Redis databases: 1 = cache, 2 = Celery broker, 3 = Celery results.

## Architecture

### App Layout

All business logic lives under `apps/`:
- **users** — custom User model, auth flow (phone+email+username), roles, permissions, devices
- **shared** — base model, media uploads, custom exception handler, i18n messages, `CustomResponse`
- **notifications** — placeholder (models registered, no endpoints yet)
- **integrations** — placeholder (models registered, no endpoints yet)

API versioning is at `apps/urls/v1.py` → imported into `core/urls.py`.

### Key Patterns

**Base model:** All models extend `apps.shared.models.BaseModel` which provides UUID primary key and `created_at`/`updated_at` timestamps.

**Responses:** All views return `apps.shared.utils.CustomResponse`, never plain DRF `Response`. This wrapper handles i18n message translation and consistent response shape.

**i18n messages:** Error/success strings are defined in `apps/shared/messages/` and looked up by key. The `Accept-Language` header (EN, RU, UZ, CRL) controls which translation is returned.

**Permission system:** Three-tier RBAC — `Permission` → `Role` → `User`. The `EndpointPermissionMiddleware` checks each request against the `Endpoint` model. Access types: `public`, `authenticated`, `permission-required`.

**Exception handling:** `core/settings/base.py` registers a custom `EXCEPTION_HANDLER` in DRF settings. It translates exceptions to the correct language and optionally fires Telegram alerts (skipped for exception types in `SKIP_TELEGRAM_EXCEPTIONS`).

**Celery tasks:** Defined per-app (e.g., `apps/users/tasks.py`). `send_verification_code` is the primary async task. Results stored in DB via `django-celery-results`.

### Authentication Flow

1. Register with phone/email → receives SMS/email verification code (Celery task)
2. Verify code → set password
3. Login → returns JWT access (10 days) + refresh (30 days) tokens
4. Authenticated requests use `Authorization: Bearer <token>`
5. Token blacklisting is enabled (`rest_framework_simplejwt.token_blacklist`)

### Media Uploads

`apps/shared/models.Media` is a unified model for all file types (image, video, audio, document). Files upload to `uploads/{type}/YYYY/MM/{uuid}_{filename}`. Use the `/media/upload/` endpoint rather than embedding files directly in resource models.

## API Documentation

Swagger UI available at `/api/schema/swagger-ui/` and ReDoc at `/api/schema/redoc/` (served by drf-spectacular). Schema endpoint: `/api/schema/`.