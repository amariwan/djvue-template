# GitHub Copilot Instructions — {{ cookiecutter.project_name }}

## Project Stack

- Django {{ cookiecutter.django_version }} REST API + Vue.js {{ cookiecutter.vue_version }} SPA
- Python {{ cookiecutter.python_version }} | Node {{ cookiecutter.node_version }}
- Database: {{ cookiecutter.database }} | Auth: {{ cookiecutter.api_authentication }}{% if cookiecutter.use_typescript == 'y' %}
- TypeScript strict mode{% endif %}

## Commit / Push Policy

**NEVER suggest `git commit` or `git push` commands.**
These operations are blocked by project hooks and managed through the PR review workflow.

## Mandatory Workflow

Every change: `Plan → Spike → Implement → Self-Review → Tests → PR`

## Python / Django Code Style

- Line length: 88 (ruff-compatible)
- Double quotes for strings
- Type hints required on all function signatures
- Django ORM only — no raw SQL without an inline explanatory comment
- Class-Based Views for CRUD; function views for one-offs
- Explicit `permission_classes` on every new API view
- Serializers must validate all user-provided input

## Vue.js / Frontend Code Style

- Composition API only — never suggest Options API
- All API calls through `frontend/src/services/` — never raw axios in components
- Pinia stores for cross-component state
- Composables prefixed with `use`, located in `frontend/src/composables/`
{% if cookiecutter.use_typescript == 'y' %}
## TypeScript — Strict

- **No `any` type** — ever. Use `unknown` with narrowing, or define interfaces.
- All composables must have explicit return type annotations
- API response types defined in `frontend/src/types/`
- `strict: true` in tsconfig — no implicit any, no implicit returns
{% endif %}
## Test Generation

Always generate test files alongside implementation files.

- **Backend**: `pytest` style in `backend/apps/<name>/tests/test_<module>.py`
  - Include: happy path, auth failure, validation error
- **Frontend**: `vitest` in `frontend/src/**/__tests__/<name>.test.ts`
  - Include: unit tests for composables, stores, and complex components

## Security

- No secrets or tokens in code — use environment variables
- Validate user input server-side always, even if frontend validates too
- Check authorization (not just authentication) on every endpoint
