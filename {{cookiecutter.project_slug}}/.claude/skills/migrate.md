# Skill: Safe Django Migration Workflow

Procedure for creating and applying Django migrations in {{ cookiecutter.project_name }}.

## When to Use
When adding/changing model fields, creating new models, or needing to squash migrations.

## Golden Rule
**Never edit existing migration files.** Always create new ones.
A migration that has been applied to any environment is immutable.

## Procedure

### Step 1 — Confirm Model Changes Are Ready
Before generating a migration, verify:
- Model changes are complete (don't generate partial migrations)
- Field defaults are set for any new NOT NULL fields
- `on_delete` is explicit on all ForeignKey/OneToOneField

### Step 2 — Generate Migration
```bash
make makemigrations
# or inside container:
docker-compose exec backend python manage.py makemigrations
```

### Step 3 — Review the Generated Migration
**Always read it before applying.** Check for:
```bash
cat backend/apps/<app>/migrations/<latest_migration>.py
```
- Is the operation correct? (AddField, AlterField, etc.)
- If adding a NOT NULL field to an existing table: is there a `default` or `AddField` with null first?
- Are there any unexpected operations? (accidental model rename = drop + create)
- Data migrations needed? (e.g., backfilling new field values)

### Step 4 — Test the Migration
```bash
# Apply
make migrate

# Verify it applies cleanly
docker-compose exec backend python manage.py migrate

# Verify it reverses cleanly (critical for production safety)
docker-compose exec backend python manage.py migrate <app> <previous_migration>
docker-compose exec backend python manage.py migrate <app> <new_migration>
```

### Step 5 — Run Tests
```bash
make test-backend
```
Tests run against a fresh database — if they pass, the migration is safe.

### Step 6 — Document in `docs/ai-context/data-models.md`
Update the data models reference file with the new/changed model.

---

## Adding a NOT NULL Field to an Existing Table

This is the most common migration mistake. If the table has existing rows:

**Option A — Add with default (simple)**
```python
new_field = models.CharField(max_length=100, default='')
```
The migration adds the column with the default for existing rows.

**Option B — Two-migration approach (production-safe)**
1. Migration 1: Add field as nullable (`null=True`)
2. Data migration: backfill existing rows
3. Migration 3: Remove null (`null=False`)

Use Option B when the default value is not meaningful for existing data.

---

## Squashing Migrations

Only squash when explicitly requested. Never squash migrations that are in production.

```bash
docker-compose exec backend python manage.py squashmigrations <app> <from> <to>
```
After squashing: keep the original migrations until all environments have run the squashed one.

---

## Common Migration Errors

| Error | Cause | Fix |
|---|---|---|
| `IntegrityError` | NOT NULL field without default | Use Option B above |
| `ProgrammingError: column does not exist` | Migration not applied | `make migrate` |
| `InconsistentMigrationHistory` | Migration applied out of order | Reset dev DB: `make migrate-reset` |
| Circular dependency | Two apps depending on each other | Use `swappable_dependency` or restructure |
