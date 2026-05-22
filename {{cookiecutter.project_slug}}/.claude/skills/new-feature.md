# Skill: New Feature (End-to-End)

Full workflow for adding a feature to {{ cookiecutter.project_name }}.
Covers backend (Django REST) + frontend (Vue.js) from plan to PR.

## When to Use
When the user asks to add, build, or implement a new feature that spans both backend and frontend.

## Procedure

### Step 1 — Plan
Before touching code, answer:
- What data model changes are needed?
- What API endpoints are needed? (method, path, request/response shape)
- What frontend routes/views are needed?
- What state management changes are needed?

If anything is unclear, ask the user before continuing.

### Step 2 — Backend: Data Layer
1. Create/update model in `backend/apps/<name>/models.py`
2. Generate migration: `make makemigrations`
3. Register in `backend/apps/<name>/admin.py`

### Step 3 — Backend: API Layer
1. Serializer in `backend/apps/<name>/serializers/` — validate all user input
2. View in `backend/apps/<name>/views/` — set `permission_classes` explicitly
3. Register URL in `backend/apps/<name>/urls.py`

### Step 4 — Backend: Tests
```
backend/apps/<name>/tests/test_<feature>.py
```
Cover: happy path, 401 (auth), 403 (permission), 400 (validation), 404 (missing)

### Step 5 — Frontend: Service Layer
Add API calls to `frontend/src/services/`:
{% if cookiecutter.use_typescript == 'y' %}
- Define response types first in `frontend/src/types/`
- Explicit return types on all service functions
{% endif %}
Never use `axios` directly in components — only through services.

### Step 6 — Frontend: State (if needed)
Create Pinia store at `frontend/src/stores/<feature>.{% if cookiecutter.use_typescript == 'y' %}ts{% else %}js{% endif %}`:
- Composition API style (`defineStore` with `setup`)
- One concern per store

### Step 7 — Frontend: Component/View
- Composition API only (`<script setup>`)
- Props validated{% if cookiecutter.use_typescript == 'y' %} with TypeScript types{% endif %}
- Loading + error states handled
- Register route in `frontend/src/modules/<feature>/router.{% if cookiecutter.use_typescript == 'y' %}ts{% else %}js{% endif %}`

### Step 8 — Frontend: Tests
```
frontend/src/modules/<feature>/__tests__/<Component>.test.{% if cookiecutter.use_typescript == 'y' %}ts{% else %}js{% endif %}
```

### Step 9 — PR
Run `/review` → fix all items → run `/pr [feature name]`

## Hard Rules
{% if cookiecutter.use_typescript == 'y' %}- No `any` type anywhere
{% endif %}- No API calls in components — service layer only
- Every endpoint has `permission_classes` set
- `make test` must pass before `/pr`
