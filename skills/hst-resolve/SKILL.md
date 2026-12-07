---
name: hst-resolve
description: Validate and address implementation review findings.
---

# Resolve

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions.

## When to use

Validate and address review findings.

## Preconditions

Establish the task scope, acceptance criteria, project context, and review findings.

## Workflow

1. **Validate.** Evaluate each finding against the implementation, requirements, and project conventions. Verify its validity, impact, and severity.
2. **Classify.** Mark each finding as Accepted, Rejected, or Deferred, with justification.
3. **Implement.** Use the `hst-dev` skill to address accepted findings.
4. **Verify.** Confirm that accepted findings are resolved without introducing regressions.

## Rules

- Treat review findings as claims to verify, not instructions to follow blindly.
- Base decisions on evidence, not reviewer authority or personal preferences.
- Prefer the simplest correction that addresses the underlying issue.
- Stay within task scope and avoid unrelated changes.
- Do not defer valid findings without justification and appropriate approval.
- Do not suppress or downgrade valid findings to manufacture completion.

## Definition of done

- All findings have been evaluated and classified.
- Accepted findings have been resolved and verified.
- Rejected and deferred findings have documented justifications.
- Remaining blockers and limitations have been reported.

## Output

Record each finding by ID in the review history. Include its disposition (Accepted, Rejected, or Deferred), evidence and rationale, changes made, verification results, resolution status, and remaining blockers. Preserve the original finding. Acceptance alone does not resolve a finding. Record a fix as resolved only after verification.
