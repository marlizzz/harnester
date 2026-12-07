---
name: hst-cleanup
description: Safely release registered task-owned temporary resources after a Harnester task, or retry cleanup for an existing task.
---

# Cleanup

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions.

## Preconditions

Run independently for an existing task or as part of the workflow. Load and
validate the current project's `.harnester/tasks/<task-id>/task-state.json`
using the shared task state validation instructions. Inspect task status, artifacts, resources, and ownership
metadata. If the task or state is ambiguous or invalid, stop without removal
and report it. Preserve resources needed to resume interrupted or blocked work.

## Workflow

1. Persist `cleanup.status: in_progress`. Reconcile each registered resource's
   identity and actual state, including `allocating` and `released` entries.
   Registry membership alone does not establish ownership or disposability.
2. Verify ownership and release eligible task-owned temporary resources in
   dependency order using non-force operations. These may include files,
   processes, worktrees, branches, containers, databases, ports, and locks.
   Verify release or absence and immediately persist `released` for each. Never
   remove a different resource that reused a released identifier.
3. If identity, ownership, absence, or safe release is uncertain, preserve the
   resource and record its identifier, reason, and retry action in
   `cleanup.errors`. Continue other independently safe releases.
4. Reconcile required resources again. Set `cleanup.status` to `completed` only
   if all are confirmed released; otherwise set `failed` and retain unresolved
   errors. Remove resolved errors on retry. Report releases, unresolved resources,
   and blockers.

For every state change, update `updated_at`, validate against the schema, and
write atomically. Persist each release for idempotent recovery. If persistence
fails, stop further releases and report the resource and failure for retry.

## Safety

- Never remove unrelated, shared, or ownership-uncertain resources. Follow
  applicable permissions and obtain required authorization.
- Never discard uncommitted changes or unintegrated results, including on
  cancellation, or force-delete branches or worktrees.
- Preserve the task directory, state, plans, findings, and other persistent
  artifacts. Do not mark inaccessible or ambiguous resources as absent.
