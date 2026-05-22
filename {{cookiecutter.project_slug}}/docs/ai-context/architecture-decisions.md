# Architecture Decisions — {{ cookiecutter.project_name }}

AI agents: read this before proposing architectural changes.
Every decision here has a reason. Don't revert without understanding why.

---

## Backend

### Django REST Framework over FastAPI
Django was chosen for its mature ORM, admin panel, and ecosystem.
FastAPI is not used — do not propose migrating to it.

### Authentication: {{ cookiecutter.api_authentication | upper }}
{% if cookiecutter.api_authentication == 'jwt' %}
JWT (via `djangorestframework-simplejwt`). Tokens are stateless.
- Access token: short-lived (5 min default)
- Refresh token: longer-lived, stored in HttpOnly cookie
- Do not store JWT in localStorage (XSS risk)
{% elif cookiecutter.api_authentication == 'token' %}
DRF Token auth. Simple per-user tokens stored in the database.
- Tokens do not expire by default — add expiry if needed for production
{% elif cookiecutter.api_authentication == 'session' %}
Session-based auth. Requires CSRF protection on all state-changing endpoints.
- Django's built-in session middleware handles this
{% endif %}

### App Structure: `backend/apps/<name>/`
Each feature is a Django app. Apps are small and focused.
- `users/` — authentication and user profile
- `api/` — shared API utilities and base views
- `core/` — middleware and cross-cutting concerns
- New features get their own app, not added to existing ones

### Settings Split
`config/settings/{base,development,production,testing}.py`
- Never put secrets in settings files — use environment variables
- `testing.py` uses SQLite in-memory for speed

### Database: {{ cookiecutter.database }}
{% if cookiecutter.database == 'postgresql' %}
PostgreSQL {{ cookiecutter.postgres_version }}.
- Use `select_related` and `prefetch_related` aggressively — N+1 queries are a bug
- Add `db_index=True` on all fields used in `.filter()` or `.order_by()`
- Avoid `.values()` and `.values_list()` in views — use serializers
{% elif cookiecutter.database == 'mysql' %}
MySQL. Use InnoDB engine. Use `select_related`/`prefetch_related` to avoid N+1.
{% elif cookiecutter.database == 'sqlite' %}
SQLite (development only). Switch to PostgreSQL before production.
{% endif %}
{% if cookiecutter.use_redis == 'y' %}
### Redis
Used for: caching{% if cookiecutter.use_celery == 'y' %}, Celery broker/backend{% endif %}{% if cookiecutter.use_channels == 'y' %}, Channels layer{% endif %}.
Cache keys follow pattern: `<app>:<model>:<id>:<field>`.
{% endif %}
{% if cookiecutter.use_celery == 'y' %}
### Celery
Async tasks in `backend/apps/*/tasks.py`.
- Use `@shared_task` decorator (not `@app.task`)
- Always set `max_retries` and `default_retry_delay`
- Tasks must be idempotent — they may run more than once
{% endif %}

---

## Frontend

### Vue.js 3 Composition API
Options API is not used. Do not introduce it.

### Service Layer (`frontend/src/services/`)
All API calls go through service functions. Components never call axios directly.
Reason: single place to add auth headers, error normalization, and retry logic.

### Pinia over Vuex
Pinia is the official Vue 3 state manager. Vuex is not used.
{% if cookiecutter.use_typescript == 'y' %}
### TypeScript Strict Mode
`strict: true` in `tsconfig.json`. `any` is forbidden — it defeats the type system.
Use `unknown` with type narrowing when the type is genuinely unknown.
{% endif %}

### Module Structure (`frontend/src/modules/`)
Features are grouped by module (auth, dashboard, home).
Each module owns its router, views, and module-specific components.
Shared components go in `frontend/src/components/`.

---

## Infrastructure
{% if cookiecutter.use_docker == 'y' %}
### Docker-First
Development runs entirely in Docker. No local Python/Node required.
`docker-compose.yml` is the source of truth for the dev environment.
Production uses separate Dockerfiles (`docker/*/prod/`).
{% endif %}

### Environment Variables
All configuration via environment variables.
`.env.example` is the source of truth for required variables.
Never commit `.env` files.
{% if cookiecutter.ci_tool == 'github' %}
### CI/CD (GitHub Actions)
Workflows in `.github/workflows/`:
- `backend.yml` — lint + test on every push
- `frontend.yml` — lint + build + test on every push
- `deploy.yml` — triggered manually or on tag
{% endif %}
