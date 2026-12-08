---
name: hst-workflow
description: Execute a development task sequentially using Harnester's discovery, planning, critique, development, review, resolution, and cleanup skills.
---

# Workflow

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions.

Execute a development task using Harnester skills sequentially.

## Preflight

Before creating or resuming task state, resolve both roots and read `hst-init`.
Check its prerequisites, including installed files, settings, instruction
references, runtime directory, Git exclusions where applicable, and profile.
Invoke `hst-init` if setup is incomplete. Stop if prerequisites remain unmet.

## Steps

1. **`hst-discover`.** Use the project profile ensured by preflight.
2. **`hst-plan`.** Produce and save an implementation plan.
3. **`hst-critique`.** Assess the plan. Return actionable findings to `hst-plan` for revision. Repeat until approved.
4. **`hst-dev`.** Read the approved plan, implement and verify.
5. **`hst-review`.** Assess the implementation.
6. **`hst-resolve`.** Evaluate review findings. Return accepted findings to `hst-dev` for implementation. Repeat review until no actionable findings remain.
7. **Final verification.** Run the relevant checks and inspect the final changes after review and resolution.
8. **Commit check.** Ensure all task-related implementation changes are committed before cleanup.
9. **`hst-cleanup`.** After successful execution, release eligible task-owned resources, report cleanup results, and remove the task directory.

## Rules

- Read each skill before execution.
- Pass relevant artifacts and findings between steps.
- Keep `critique.md` and `review.md` as histories in the task directory. Append each round with its verdict, current counts, and new or updated findings. Preserve earlier entries and IDs, including resolved findings. Resume the next ID after the highest recorded ID in each history.
- After plan revisions, record the disposition and rationale for each critique ID and have critique verify the resolution. After implementation review, append resolve's per-ID decisions and evidence to `review.md`. Reassess open findings in the next round and retain their IDs.
- Complete each stage before proceeding.
- Load shared `settings.yaml` and apply project overrides per the shared instructions.
- Respect `max_plan_revisions` and `max_review_revisions`.
- Default to 3 revisions per loop if not configured.
- Stop and report unresolved findings when a limit is reached.
- Require relevant verification after implementation and every implementation revision.
- On explicit task cancellation, invoke `hst-cleanup` and preserve the cancelled status. Preserve resources needed to resume interrupted or blocked tasks. Cleanup can be retried independently.
- Report final results.

## State Management

Read `schemas/task-state.json` from the Harnester root.
Use it as the source of truth for state structure and semantics.

Store state and artifacts in the current project's `.harnester/tasks/<task-id>/`. Pass that directory to each step and use it for recovery and cleanup.

### Initialization

- For a new task, generate a unique task ID and initialize state.
- For an existing task, load its state.
- Handle state read errors and invalid fields as described in the shared instructions.
- Reconcile saved state with actual repository state before resuming.
- Continue from the interrupted or next unfinished step.

### Persistence

- Persist state before and after each workflow step.
- Record the current step, completed steps, and revision counters.
- Register artifacts immediately after creation.
- Register resource allocation intent before creation.
- Update resource status after allocation or release.
- Record blockers and failures, including failed or unexecuted required verification, in `workflow.blockers`.
- Update `updated_at` on every write.
- Write state atomically as described in the shared instructions.
- Preserve state on interruption or failure.

### Completion

- Mark the task completed only after all required verification passes, task changes are committed, and resource cleanup succeeds; failed or unexecuted required checks prevent completion.
- Record and report cleanup results before removing the successful task directory as directed by `hst-cleanup`. Preserve it if cleanup fails.
