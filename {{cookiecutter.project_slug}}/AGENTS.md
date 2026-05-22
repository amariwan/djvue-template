# {{ cookiecutter.project_name }} — Agent Instructions (Codex / OpenAI)

## Project Context

- **Stack**: Django {{ cookiecutter.django_version }} + Vue.js {{ cookiecutter.vue_version }}
- **Python**: {{ cookiecutter.python_version }} | **Node**: {{ cookiecutter.node_version }}
- **Database**: {{ cookiecutter.database }} | **Auth**: {{ cookiecutter.api_authentication }}{% if cookiecutter.use_typescript == 'y' %}
- **TypeScript**: enabled (strict mode){% endif %}{% if cookiecutter.use_celery == 'y' %}
- **Async tasks**: Celery + Redis{% endif %}

## Allowed Operations

```
READ   all source files
WRITE  backend/apps/**  frontend/src/**  docs/**  tests/**
RUN    make test | make lint | make format | pytest | npm run test:unit | npm run build
```

## Forbidden Operations

```
NEVER  git commit
NEVER  git push
NEVER  git push --force
NEVER  write to  .env  backend/.env  *.pem  secrets/**
NEVER  DROP TABLE or DELETE FROM without a WHERE clause
NEVER  modify existing migrations — use makemigrations
```

## Mandatory Workflow

```
Plan → Spike (if unclear) → Implement → Self-Review → Tests → PR
```

Never skip steps. Never implement without a plan.

## Hard Coding Rules
{% if cookiecutter.use_typescript == 'y' %}
### TypeScript
- **No `any`** — use `unknown` with type narrowing, or define explicit interfaces
- Strict mode: all variables typed, no implicit returns, no implicit any
- Composables must declare return types explicitly
{% endif %}
### General
- **DRY**: extract repeated logic into utilities or composables
- **KISS**: simplest working solution — no premature abstractions
- **No debug artifacts**: no `console.log`, `print(`, `debugger`, `pdb.set_trace`
- Type hints required on all Python function signatures

## Test Requirements

Every implementation includes tests. No exceptions.

- **Backend**: `pytest` in `backend/apps/<name>/tests/`
  - Test happy path + auth failure + validation error per endpoint
  - Coverage target: ≥ 80%
- **Frontend**: `vitest` in `frontend/src/**/__tests__/`
  - Unit test all composables and Pinia stores
  - Component tests for complex UI logic

## PR Checklist

Before opening a PR, all of these must pass:

- [ ] `make test` — all tests green
- [ ] `make lint` — zero lint errors
{% if cookiecutter.use_typescript == 'y' %}
- [ ] `npx tsc --noEmit` — zero type errors
- [ ] `grep -rn ": any\b" frontend/src/` — no results
{% endif %}
- [ ] No debug artifacts
- [ ] No secrets in code

## Architecture Quick Reference

```
Backend API:  http://localhost:{{ cookiecutter.backend_port }}/api/v1/
Frontend:     http://localhost:{{ cookiecutter.frontend_port }}/
Django Admin: http://localhost:{{ cookiecutter.backend_port }}/admin/
```

Django apps: `backend/apps/`
Vue services: `frontend/src/services/` (all API calls go here)
Pinia stores: `frontend/src/stores/`
