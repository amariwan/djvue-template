# Skill: Systematic Debugging

Debugging procedure for {{ cookiecutter.project_name }}.
Covers Django backend and Vue.js frontend issues.

## When to Use
When there is a bug, unexpected behavior, failing test, or error that needs diagnosis.

## Universal Rule: Understand Before Fixing

1. **Reproduce** — confirm you can trigger the bug reliably
2. **Locate** — find the exact line/function where behavior diverges from expectation
3. **Hypothesize** — form one specific hypothesis about the cause
4. **Verify** — test the hypothesis with the minimum change
5. **Fix** — apply the correct fix (not a workaround)
6. **Confirm** — verify the bug is gone AND nothing else broke

Never skip to step 5. A fix without diagnosis is a guess.

---

## Backend Debugging (Django)

### Step 1 — Read the Full Traceback
- What is the exception type?
- What is the exact file and line number?
- Is it in our code or a third-party library?

### Step 2 — Check Logs
```bash
make logs                     # Docker logs
docker-compose logs backend   # Backend only
```
{% if cookiecutter.use_debug_toolbar == 'y' %}
### Step 3 — Django Debug Toolbar
- Available at http://localhost:{{ cookiecutter.backend_port }} in dev mode
- Check: SQL queries (N+1?), request/response, templates
{% endif %}
### Step 4 — Reproduce in Shell
```bash
make shell   # Django shell
```
```python
from apps.<name>.models import MyModel
obj = MyModel.objects.get(id=<failing_id>)
# test the failing logic directly
```

### Step 5 — Test Isolation
Write a failing test first, then fix:
```python
def test_bug_reproduction():
    # This test SHOULD fail before the fix
    result = the_broken_function(bad_input)
    assert result == expected_value
```

### Step 6 — Common Django Issues

| Symptom | Likely Cause |
|---|---|
| Slow queries | N+1: add `select_related`/`prefetch_related` |
| 403 on valid request | Missing `permission_classes` or wrong auth |
| 400 with no detail | Serializer validation — check `is_valid(raise_exception=True)` |
| Migration error | Model change without `makemigrations` |
| Import error | Missing app in `INSTALLED_APPS` |
| CORS error | Check `CORS_ALLOWED_ORIGINS` in settings |

---

## Frontend Debugging (Vue.js)

### Step 1 — Browser Console
- Read the full error message and stack trace
- Is it a Vue warning, a JS error, or a network error?
- Network tab: check the failing API request (status, request body, response body)

### Step 2 — Narrow the Source
- Is the bug in a component, a composable, a store, or a service?
- Add `console.log` temporarily to trace the data flow (remove before commit)

### Step 3 — Vue DevTools
- Inspect component state and props
- Check Pinia store values
- Verify event emissions
{% if cookiecutter.use_typescript == 'y' %}
### Step 4 — TypeScript Check
```bash
cd frontend && npx tsc --noEmit
```
TypeScript errors often reveal the root cause of runtime bugs.
{% endif %}
### Step 5 — Common Vue Issues

| Symptom | Likely Cause |
|---|---|
| Component doesn't update | Mutating props directly instead of emitting |
| Store change not reflected | Not using `storeToRefs` — accessing store.value wrong |
| API call in wrong order | Missing `await` or wrong lifecycle hook |
| Composable returns stale data | Not using `ref`/`reactive` — plain variable |
| Auth redirect loop | `requiresAuth` meta + `isAuthenticated` computed mismatch |
{% if cookiecutter.use_typescript == 'y' %}| Type error at runtime | `any` type hiding a null/undefined value |{% endif %}

---

## Network / API Debugging

When frontend gets unexpected API responses:

1. Open browser Network tab → find the request → copy as cURL
2. Replay in terminal:
   ```bash
   curl -X POST http://localhost:{{ cookiecutter.backend_port }}/api/v1/... \
     -H "Authorization: Bearer <token>" \
     -H "Content-Type: application/json" \
     -d '{"field": "value"}'
   ```
3. Check the raw response — is the error from Django or Nginx?
4. If 500: check backend logs immediately (`make logs`)

---

## After Fixing

1. The fix must have a test that proves it works
2. Run `make test` — confirm nothing else broke
3. Remove all debug `console.log` / `print` statements
4. Run `/review` then `/pr`
