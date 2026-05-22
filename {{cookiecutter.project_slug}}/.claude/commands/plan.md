---
description: Structured planning before any implementation
argument-hint: "[feature or task description]"
---

# Plan: $ARGUMENTS

Before writing any code, answer every section below. Do NOT start implementing until this is complete.

## 1. Understand the Requirement

- What exactly needs to change or be built?
- Which files and modules are affected?
- Are there any unclear requirements? (if yes — stop and clarify with the user before continuing)

## 2. Spike (if needed)

If the approach is uncertain, describe a minimal throwaway experiment to validate the approach.
Skip if the implementation path is clear.

## 3. Design

Describe the approach in 3–5 sentences:
- Data model changes (if any)
- API/backend changes (if any)
- Frontend changes (if any)
- State management changes (if any)

## 4. Task Breakdown

List concrete implementation tasks in dependency order:

1. [ ]
2. [ ]
3. [ ]

## 5. Test Plan

- Backend tests (pytest): what to test, which files
- Frontend tests (vitest): what to test, which files
- Edge cases to cover:

## 6. Risk Assessment

- What could go wrong?
- Any performance implications?
- Any security implications (auth, input validation, SQL)?

---

**Next step after planning:** Implement → then run `/review` → then run `/pr`
