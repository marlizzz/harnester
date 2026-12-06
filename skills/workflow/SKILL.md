---
name: workflow
description: Execute a development task sequentially using Harnester's discovery, planning, critique, development, review, and resolution skills.
---

# Workflow

Execute a development task using Harnester skills sequentially.

## Steps

1. **Discover.** Create the project profile if missing.
2. **Plan.** Produce and save an implementation plan.
3. **Critique.** Assess the plan. Return actionable findings to `plan` for revision. Repeat until approved.
4. **Dev.** Read the approved plan, implement and verify.
5. **Review.** Assess the implementation.
6. **Resolve.** Evaluate review findings. Return accepted findings to `dev` for implementation. Repeat review until no actionable findings remain.

## Rules

- Read each skill before execution.
- Pass relevant artifacts and findings between steps.
- Complete each stage before proceeding.
- Read `settings.yaml` from the Harnester root directory. If missing, use default settings.
- Respect `max_plan_revisions` and `max_review_revisions`.
- Default to 3 revisions per loop if not configured.
- Stop and report unresolved findings when a limit is reached.
- Report final results.
