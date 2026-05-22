---
description: Self-review checklist before opening a PR
argument-hint: "[optional: area to focus on]"
---

# Self-Review: $ARGUMENTS

Check every changed file against this list before running `/pr`.

## Code Quality

- [ ] No copy-paste code (DRY — extract shared logic)
- [ ] Logic is as simple as possible (KISS — no over-engineering)
- [ ] No commented-out dead code left behind
- [ ] No debug artifacts (`console.log`, `print(`, `pdb.set_trace`, `debugger`)

## TypeScript / Frontend
{% if cookiecutter.use_typescript == 'y' %}
- [ ] Zero `any` types — verify: `grep -rn ": any\b" frontend/src/`
- [ ] All composables have explicit return type annotations
- [ ] All API response shapes typed in `frontend/src/types/`
- [ ] No implicit `any` from untyped third-party calls
{% else %}
- [ ] JSDoc on all exported functions
- [ ] No accidental globals
{% endif %}
- [ ] Vue Composition API used (no Options API)
- [ ] No raw `axios` calls in components — all API calls go through `frontend/src/services/`
- [ ] Pinia store used for cross-component state (no prop-drilling beyond 2 levels)

## Django / Backend

- [ ] No N+1 queries — check with `select_related` / `prefetch_related` where needed
- [ ] New model fields have a migration
- [ ] Serializers validate all user-provided input
- [ ] New endpoints have permission classes set
- [ ] No raw SQL without an explanatory comment

## Tests

- [ ] New code has tests (TDD — no feature without tests)
- [ ] `make test-backend` passes
- [ ] `make test-frontend` passes
- [ ] Edge cases covered (empty inputs, auth failures, 404s)

## Security

- [ ] No secrets, tokens, or credentials in code
- [ ] User input validated server-side (not only frontend)
- [ ] Authorization checked on all new API endpoints
- [ ] No `DEBUG=True` or dev-only settings leaked to production path

## Documentation

- [ ] Complex logic has a short inline comment explaining WHY (not WHAT)
{% if cookiecutter.use_drf_spectacular == 'y' %}
- [ ] New API endpoints have DRF Spectacular schema annotations
{% endif %}
- [ ] `ARCHITECTURE.md` updated if architecture changed

---

All checked? Run `/pr` to open the pull request.
