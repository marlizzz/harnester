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
3. **Implement.** Use the `hst-dev` skill to address accepted findings. Apply the testing guidance below and the shared [Git commit policy](../../AGENTS.md#git-commits) to review fixes. If a finding calls for changing existing history, preserve the finding and obtain explicit authorization before rewriting it.
4. **Verify.** Confirm each accepted finding is resolved and rerun affected tests and relevant regression checks. Keep unresolved required testing gaps or failures recorded as blockers.

## Testing review fixes

Apply the shared [automated testing policy](../../AGENTS.md#automated-testing). For behavioral corrections, reproduce the defect with a regression test before fixing it wherever technically applicable and use the Red → Green → Refactor cycle in `hst-dev`. For missing or ineffective tests, improve the scenario or assertions and verify that the improved test detects the relevant incorrect behavior. If the current implementation is already correct, use a prior defective revision or a controlled check in a disposable copy where feasible. Preserve valid assertions and regression coverage. Document technical exceptions for non-behavioral fixes and checks that cannot reasonably be performed.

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

Record each finding by ID in the review history. Include its disposition (Accepted, Rejected, or Deferred), evidence and rationale, changes made, verification commands and results, any justified TDD exceptions, resolution status, and remaining blockers. Reference the development report for detailed cycle evidence when available. Preserve the original finding. Acceptance alone does not resolve a finding. Record a fix as resolved only after verification.
