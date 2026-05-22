# {{ cookiecutter.project_name }} — Claude Code Instructions

## Project Identity

| Key | Value |
|-----|-------|
| Project | {{ cookiecutter.project_name }} |
| Slug | {{ cookiecutter.project_slug }} |
| Backend | Django {{ cookiecutter.django_version }} (Python {{ cookiecutter.python_version }}) |
| Frontend | Vue.js {{ cookiecutter.vue_version }} (Node {{ cookiecutter.node_version }}) |
| Database | {{ cookiecutter.database }} |
| Auth | {{ cookiecutter.api_authentication }} |
| TypeScript | {{ cookiecutter.use_typescript }} |
| CSS | {{ cookiecutter.css_framework }} |{% if cookiecutter.use_celery == 'y' %}
| Async tasks | Celery + Redis |{% endif %}{% if cookiecutter.use_channels == 'y' %}
| WebSockets | Django Channels |{% endif %}{% if cookiecutter.use_graphql == 'y' %}
| GraphQL | Strawberry |{% endif %}

## Repository Layout

```
{{ cookiecutter.project_slug }}/
├── backend/           # Django REST API
│   ├── apps/          # Feature apps (users, api, core, ...)
│   ├── config/        # Settings (base, development, production, testing)
│   └── requirements/  # base.txt, development.txt, production.txt
├── frontend/          # Vue.js SPA
│   └── src/
│       ├── components/
│       ├── composables/
│       ├── modules/   # Feature modules (auth, dashboard, home)
│       ├── services/  # API service layer
│       ├── stores/    # Pinia stores
│       └── types/     # TypeScript types
├── docker/            # Dockerfiles (backend, frontend, nginx)
├── docs/              # Architecture and guides
└── .claude/           # Claude Code config (this file's directory)
    ├── commands/      # /plan, /review, /pr
    ├── hooks/         # pre_tool_use.py (git op blocker)
    └── settings.json  # permissions.deny rules
```

## Mandatory Workflow

Every change, no exceptions:

```
/plan → [Spike if unclear] → Implement → /review → /pr
```

1. **`/plan [task]`** — Write a plan before touching code. If requirements are unclear, stop and clarify.
2. **Spike** — If the approach is uncertain, prototype in a throwaway branch. Delete it after.
3. **Implement** — Write code following conventions below. Tests alongside implementation (TDD).
4. **`/review`** — Self-review checklist. Fix everything before PR.
5. **`/pr [title]`** — Run pre-flight checks and create the pull request.

## Commit Message Convention

All commits follow [Conventional Commits](https://www.conventionalcommits.org/). Enforced by pre-commit `commit-msg` hook.

Format: `<type>(<optional scope>): <description>`

| Type | When |
|---|---|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `refactor` | Code change, no feature/fix |
| `test` | Adding/updating tests |
| `chore` | Tooling, deps, config |
| `perf` | Performance improvement |
| `ci` | CI/CD changes |

Examples: `feat(auth): add JWT refresh endpoint` · `fix(orders): prevent duplicate submissions`

Note: `git commit` is blocked by hooks. Use `/pr` to open a pull request — commits are created through that workflow.

## Hard Rules — Non-Negotiable

These are enforced by hooks and ESLint. Violations block the workflow.

### Blocked Operations
- **NEVER** run `git commit` — blocked by `.claude/settings.json`
- **NEVER** run `git push` — blocked by `.claude/settings.json`
- All commits go through the `/pr` workflow

### Code Quality
{% if cookiecutter.use_typescript == 'y' %}
- **No `any` in TypeScript** — use `unknown` with narrowing, or define explicit types. ESLint is set to `error`.
- All composables must have explicit return type annotations
- All API response shapes must be typed in `frontend/src/types/`
{% endif %}
- **DRY** — extract repeated logic. If you write the same thing twice, abstract it.
- **KISS** — simplest solution that works. No premature abstraction.
- **No debug artifacts** — no `console.log`, `debugger`, `pdb.set_trace`, `breakpoint()` in commits

### TDD — Tests are Mandatory
- Write tests before or alongside every implementation
- No feature merged without test coverage
- Backend: `pytest` — target ≥ 80% coverage
- Frontend: `vitest` — unit tests for all composables and stores

## Development Commands

```bash
make dev              # Start all services (Docker)
make test             # Run all tests
make test-backend     # pytest only
make test-frontend    # vitest only
make lint             # All linters
make lint-backend     # ruff check
make lint-frontend    # eslint
make format           # Auto-format everything
make migrate          # Run Django migrations
make shell            # Django shell
```

Claude Commands:
- `/plan [task]` — structured planning before any implementation
- `/review` — self-review checklist (runs against all changed files)
- `/pr [title]` — pre-flight checks + PR creation

Development Skills:
- `/new-feature [description]` — end-to-end feature: Django API + Vue frontend
- `/new-api-endpoint [endpoint]` — Django REST endpoint (model → serializer → view → tests)
- `/new-vue-component [description]` — Vue component, composable, or Pinia store
- `/debug [bug description]` — systematic debugging: reproduce → locate → fix → verify
- `/migrate [change description]` — safe Django migration workflow
- `/security [what changed]` — security checklist for endpoints/auth/uploads

Skill procedures: `.claude/skills/`
Project context for AI: `docs/ai-context/` (architecture decisions, anti-patterns, data models)
Session memory: `.claude/memory/` (project context, coding patterns)

## Ports

| Service | URL |
|---------|-----|
| Frontend | http://localhost:{{ cookiecutter.frontend_port }} |
| Backend API | http://localhost:{{ cookiecutter.backend_port }}/api/v1/ |
| Django Admin | http://localhost:{{ cookiecutter.backend_port }}/admin/ |{% if cookiecutter.use_drf_spectacular == 'y' %}
| API Docs | http://localhost:{{ cookiecutter.backend_port }}/api/docs/ |{% endif %}{% if cookiecutter.use_mailhog == 'y' %}
| MailHog | http://localhost:8025 |{% endif %}

## Backend Conventions (Django)

### Structure
- Apps live in `backend/apps/<name>/`
- Settings split: `backend/config/settings/{base,development,production,testing}.py`
- Never put business logic in views — views orchestrate, models own data, services handle complexity

### Code Style
- Linter: `ruff check` (line length 88, double quotes)
- Formatter: `ruff format`
- Type hints required on all function signatures
- Django ORM only — no raw SQL without an inline comment explaining why ORM is insufficient

### API Patterns
- Class-Based Views for CRUD resources
- Function views for one-off endpoints
- Serializers validate ALL user input server-side
- Always set explicit `permission_classes` on new views{% if cookiecutter.api_authentication == 'jwt' %}
- JWT auth: use `rest_framework_simplejwt` decorators/mixins{% endif %}

### Testing (pytest)
- Test files: `backend/apps/<name>/tests/test_<module>.py`
- Use pytest fixtures, not `setUp`/`tearDown`
- Test happy path + auth failure + validation failure for every endpoint

## Frontend Conventions (Vue.js)

### Composition API — Always
- **No Options API** — Composition API only
- Component files: PascalCase (`.vue`); composables: `camelCase` prefixed with `use`

### Service Layer — Mandatory
- All API calls go through `frontend/src/services/`
- **Never** call `axios` directly in components or stores
- API errors must be handled in the service layer
{% if cookiecutter.use_typescript == 'y' %}
### TypeScript — Strict
- `strict: true` in `tsconfig.json`
- **No `any`** — this is an ESLint `error`, not a warning
- Define response types in `frontend/src/types/index.ts`
- Explicit return types on all composables: `function useX(): { ... }`
{% endif %}
### State Management (Pinia)
- Stores in `frontend/src/stores/`
- Use `defineStore` with Composition API style
- Cross-component state → store; component-local state → `ref`/`reactive`

### Testing (Vitest)
- Test files co-located: `__tests__/<Component>.test.ts` or `.spec.ts`
- Unit test all composables and stores
- Use `@vue/test-utils` for component tests
{% if cookiecutter.css_framework == 'tailwindcss' %}
### CSS (Tailwind)
- Utility-first, no custom CSS unless absolutely necessary
- Dark mode: use `dark:` variant (Tailwind class-based)
- Component styles in `frontend/src/styles/components.css` (Tailwind `@apply`)
{% endif %}
## Security Rules

- Never hardcode secrets — use environment variables
- Never commit `.env` files — only `.env.example`
- Validate all user input server-side, even if also validated frontend
- Check authorization on every API endpoint (not just authentication)
{% if cookiecutter.use_docker == 'y' %}
## Environment Setup

```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
make dev
```

First run: `make createsuperuser` to create an admin account.
{% endif %}
