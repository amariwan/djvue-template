# DjVue Cookiecutter Template — Agent Instructions (Codex / OpenAI)

## What This Repository Is

A cookiecutter template that generates Django + Vue.js full-stack projects.
Files under `{{cookiecutter.project_slug}}/` are **Jinja2 templates** — not real Python or JavaScript.

## Allowed Operations

```
READ   all files
WRITE  {{cookiecutter.project_slug}}/**  hooks/**  cookiecutter.json  tests/**
RUN    cookiecutter . --no-input --overwrite-if-exists
RUN    pytest tests/
RUN    python3 -m json.tool <path>  (JSON validation)
```

## Forbidden Operations

```
NEVER  git commit
NEVER  git push
NEVER  evaluate {{ }} Jinja2 syntax as Python or JavaScript
NEVER  break existing {% if %} conditional blocks without testing generation
```

## Critical Constraints

### Jinja2 Template Syntax
Files under `{{cookiecutter.project_slug}}/` use `{{ cookiecutter.variable }}` and `{% if %}` syntax.
Do NOT evaluate these as code — they are rendered by cookiecutter at generation time.

### JSON Files Must Stay Valid
`{{cookiecutter.project_slug}}/.claude/settings.json` must be valid JSON at all times.
Cookiecutter variables may only appear in **string values**, never in keys or structural JSON.
After any change to this file: `python3 -m json.tool {{cookiecutter.project_slug}}/.claude/settings.json`

### Testing Every Change
After modifying template files:
```bash
cookiecutter . --no-input --overwrite-if-exists
python3 -m json.tool my_django_vue_project/.claude/settings.json
pytest tests/
```

## Workflow

```
Plan → Spike (if unclear) → Implement → Self-Review → Tests → PR
```

Never commit or push directly. Use the PR workflow.

## Template Variable Reference

Key variables available in template files:

```
{{ cookiecutter.project_name }}       Human-readable project name
{{ cookiecutter.project_slug }}       Python module name / directory name
{{ cookiecutter.django_version }}     e.g. "5.1"
{{ cookiecutter.vue_version }}        e.g. "3"
{{ cookiecutter.python_version }}     e.g. "3.12"
{{ cookiecutter.node_version }}       e.g. "20"
{{ cookiecutter.use_typescript }}     "y" or "n"
{{ cookiecutter.use_celery }}         "y" or "n"
{{ cookiecutter.database }}           "postgresql", "mysql", "sqlite"
{{ cookiecutter.api_authentication }} "jwt", "token", "session"
{{ cookiecutter.css_framework }}      "tailwindcss", "bootstrap-vue-3", "none"
```
