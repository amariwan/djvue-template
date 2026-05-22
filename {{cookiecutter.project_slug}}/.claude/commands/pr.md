---
description: Run pre-flight checks and open a pull request
argument-hint: "[PR title]"
---

# Pull Request: $ARGUMENTS

Run every step in order. Do not create the PR until all checks pass.

## Step 1: Run All Tests

```bash
make test
```

Fix any failures before continuing.

## Step 2: Run All Linters

```bash
make lint
```

Fix all lint errors before continuing.
{% if cookiecutter.use_typescript == 'y' %}
## Step 3: TypeScript Check

```bash
cd frontend && npx tsc --noEmit
```

Zero type errors required.

## Step 4: Verify No `any` Types

```bash
grep -rn ": any\b" frontend/src/ && echo "FAIL: found 'any' types" || echo "OK: no any types"
```

If FAIL — fix all occurrences before continuing.
{% endif %}
## Step 5: Check for Debug Artifacts

```bash
grep -rn "console\.log\|debugger\|pdb\.set_trace\|breakpoint()" backend/ frontend/src/ \
  && echo "WARN: debug artifacts found — remove before PR" \
  || echo "OK: no debug artifacts"
```

## Step 6: Create the PR

```bash
gh pr create \
  --title "$ARGUMENTS" \
  --body-file .github/pull_request_template.md \
  --draft
```

## PR Description Requirements

Fill in the PR template with:
- **What changed** and **why**
- **Test plan**: how was this tested manually
- **Screenshots** for any UI changes
- **Link to issue** (if applicable)

## After Creating the PR

- Request review from at least one team member
- Do NOT merge your own PR without review
- Do NOT run `git push --force` on a PR branch

---

`git commit` and `git push` are blocked by project hooks.
All commits go through this PR workflow.
