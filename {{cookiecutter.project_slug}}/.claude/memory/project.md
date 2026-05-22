---
name: project-context
description: Stack, ports, env setup, and key decisions for {{ cookiecutter.project_name }}
metadata:
  type: project
---

# {{ cookiecutter.project_name }} — Project Context

## Stack

- **Backend**: Django {{ cookiecutter.django_version }} + Django REST Framework (Python {{ cookiecutter.python_version }})
- **Frontend**: Vue.js {{ cookiecutter.vue_version }} + Vite (Node {{ cookiecutter.node_version }})
- **Database**: {{ cookiecutter.database }}{% if cookiecutter.use_redis == 'y' %} + Redis{% endif %}
- **Auth**: {{ cookiecutter.api_authentication }}{% if cookiecutter.use_typescript == 'y' %}
- **TypeScript**: strict mode, no `any`{% endif %}{% if cookiecutter.css_framework != 'none' %}
- **CSS**: {{ cookiecutter.css_framework }}{% endif %}{% if cookiecutter.use_celery == 'y' %}
- **Tasks**: Celery{% endif %}{% if cookiecutter.use_docker == 'y' %}
- **Dev**: Docker Compose{% endif %}

## Ports

| Service | URL |
|---|---|
| Frontend | http://localhost:{{ cookiecutter.frontend_port }} |
| Backend API | http://localhost:{{ cookiecutter.backend_port }}/api/v1/ |
| Django Admin | http://localhost:{{ cookiecutter.backend_port }}/admin/ |{% if cookiecutter.use_drf_spectacular == 'y' %}
| API Docs | http://localhost:{{ cookiecutter.backend_port }}/api/docs/ |{% endif %}{% if cookiecutter.use_mailhog == 'y' %}
| MailHog | http://localhost:8025 |{% endif %}

## Key Commands

```bash
make dev        # start all services
make test       # run all tests
make lint       # run all linters
make format     # auto-format
make migrate    # apply DB migrations
make shell      # Django shell
```

## Environment

- `.env` → backend environment (copy from `backend/.env.example`)
- `.env` → frontend environment (copy from `frontend/.env.example`)
- Never commit `.env` files

## AI Workflow

```
/plan → [/spike if unclear] → implement → /review → /pr
```

Blocked operations: `git commit`, `git push` (use `/pr` workflow)

## Reference Docs

- Architecture decisions: `docs/ai-context/architecture-decisions.md`
- Anti-patterns: `docs/ai-context/anti-patterns.md`
- Data models: `docs/ai-context/data-models.md`
