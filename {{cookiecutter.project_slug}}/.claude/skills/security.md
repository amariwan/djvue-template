# Skill: Security Checklist

Security review procedure for {{ cookiecutter.project_name }}.
Run this before every PR that touches authentication, permissions, or user data.

## When to Use
- Adding a new API endpoint
- Changing authentication or permissions
- Handling file uploads
- Processing payments or sensitive data
- Any change touching user data

---

## Backend Security Checklist

### Authentication & Authorization
- [ ] Every view has explicit `permission_classes` (no reliance on global defaults)
- [ ] Unauthenticated requests return 401, not 403 or 200
- [ ] Object-level permissions checked: does this user own this resource?
  ```python
  if order.user != request.user:
      raise PermissionDenied
  ```
- [ ] Admin-only endpoints use `IsAdminUser`, not just `IsAuthenticated`
{% if cookiecutter.api_authentication == 'jwt' %}
- [ ] JWT tokens not stored in localStorage (XSS risk) — use HttpOnly cookies
- [ ] Token refresh endpoint has rate limiting
{% endif %}

### Input Validation
- [ ] All user input validated by a serializer (`is_valid(raise_exception=True)`)
- [ ] File uploads: check MIME type AND extension (not just extension)
- [ ] File uploads: max size enforced
- [ ] Integer IDs from URL validated — attacker can send any integer
- [ ] No dynamic command execution with user-controlled input

### SQL & ORM
- [ ] No raw SQL with string formatting — use parameterized queries
  - Unsafe: `f"WHERE id = {user_input}"`
  - Safe: `cursor.execute("WHERE id = %s", [user_id])`
- [ ] ORM used by default; raw SQL only with explicit justification comment

### Secrets & Config
- [ ] No API keys, tokens, or passwords in code
- [ ] No `DEBUG=True` reachable in production path
- [ ] Sensitive data not logged (`password`, `token`, `secret`, `key` fields)

### CORS & Headers
- [ ] `CORS_ALLOWED_ORIGINS` set explicitly (not `CORS_ALLOW_ALL_ORIGINS = True`)
- [ ] `SECURE_BROWSER_XSS_FILTER = True` in production settings
- [ ] `X_FRAME_OPTIONS = 'DENY'` set

---

## Frontend Security Checklist

### XSS Prevention
- [ ] No `v-html` with user-controlled content — use `{{ "{{ value }}" }}` instead (Vue escapes automatically)
- [ ] Dynamic URLs validated before use (no `javascript:` protocol injection)
{% if cookiecutter.api_authentication == 'jwt' %}
- [ ] JWT not stored in `localStorage` or `sessionStorage`
{% endif %}

### API Calls
- [ ] Auth tokens sent in headers, not URL query parameters
- [ ] CSRF token included on state-changing requests (if session auth)
- [ ] Error responses don't leak stack traces or internal details to users

### Dependencies
- [ ] `npm audit` run: `cd frontend && npm audit`
- [ ] No packages with known critical vulnerabilities

---

## Quick Security Scan Commands

```bash
# Python security scan
cd backend && python -m bandit -r apps/ -ll

# Dependency vulnerabilities (Python)
pip-audit

# Dependency vulnerabilities (Node)
cd frontend && npm audit

# Check for hardcoded secrets
grep -rn 'password\s*=\s*[' backend/apps/ --include="*.py"
```

---

## OWASP Top 10 Quick Reference

| Risk | Django mitigation | Vue mitigation |
|---|---|---|
| Injection | ORM + parameterized queries | N/A |
| Broken Auth | Explicit `permission_classes` | No tokens in localStorage |
| XSS | `mark_safe` only on trusted content | Avoid `v-html` with user data |
| IDOR | Object-level permission checks | Validate IDs server-side |
| Security Misconfiguration | Split settings + env vars | No secrets in frontend code |
| Sensitive Data Exposure | Don't log secrets, enforce HTTPS | HTTPS only in production |
