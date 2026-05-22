# Data Models — {{ cookiecutter.project_name }}

AI agents: reference this when designing new features, writing serializers, or adding migrations.
Keep this file updated when models change.

---

## Core Models

### User (`backend/apps/users/models.py`)
Custom user model extending `AbstractBaseUser`.

| Field | Type | Notes |
|---|---|---|
| `id` | UUID | Primary key |
| `email` | EmailField | Unique, used as username |
| `full_name` | CharField | Display name |
| `is_active` | BooleanField | Soft delete flag |
| `is_staff` | BooleanField | Django admin access |
| `date_joined` | DateTimeField | Auto-set on creation |

**Key behaviors:**
- Email is the login identifier (not username)
- `is_active=False` = soft-deleted user (do not hard delete)
- Always filter active users: `User.objects.filter(is_active=True)`

---

## Relationships Quick Reference

```
User
 └── (your models go here)
```

---

## Adding a New Model — Checklist

When adding a new model, document it here. Template:

```markdown
### ModelName (`backend/apps/<app>/models.py`)
<one-line description>

| Field | Type | Notes |
|---|---|---|
| `id` | AutoField / UUIDField | Primary key |
| `created_at` | DateTimeField | `auto_now_add=True` |
| `updated_at` | DateTimeField | `auto_now=True` |

**Key behaviors:**
- ...

**Relationships:**
- ForeignKey to `User` via `owner` field (cascade on delete)
```

## Migration Rules

1. **Never edit existing migrations** — create a new one
2. **Always review** the generated migration before applying: `make makemigrations && cat backend/apps/<app>/migrations/<latest>.py`
3. **Squash** only when explicitly agreed — run `/migrate` for the safe workflow
4. **Data migrations** need a reverse function or `atomic=False` justification

## Field Conventions

| Need | Use |
|---|---|
| Primary key | `UUIDField(default=uuid.uuid4, editable=False, primary_key=True)` |
| Timestamps | `created_at = DateTimeField(auto_now_add=True)`, `updated_at = DateTimeField(auto_now=True)` |
| Soft delete | `is_deleted = BooleanField(default=False)` + custom manager |
| Optional FK | `ForeignKey(..., null=True, blank=True, on_delete=SET_NULL)` |
| Required FK | `ForeignKey(..., on_delete=CASCADE)` — be sure cascade is correct |
| Text | `CharField` for short strings, `TextField` for long/unlimited |
| Money | `DecimalField(max_digits=10, decimal_places=2)` — never `FloatField` |
