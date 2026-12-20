---
name: hst-cleanup
description: Safely release registered task-owned temporary resources after a Harnester task, or retry cleanup for an existing task.
---

# Cleanup

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions.

## Preconditions

Run independently for an existing task or as part of the workflow. Load and
read the current project's `.harnester/tasks/<task-id>/task-state.json`
using the shared task state instructions. Inspect task status, artifacts, resources, and ownership
metadata. If the task or state is ambiguous or invalid, stop without removal
and report it. Preserve resources needed to resume interrupted or blocked work.

Before cleaning up successful development work, verify that all completed task-related changes are committed and the task commits are reachable from the final HEAD. Preserve the logical history under the shared [Git commit policy](../../AGENTS.md#git-commits). If task changes remain uncommitted, report them and preserve recovery artifacts for `hst-dev`.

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

For every state change, update `updated_at` and write atomically. Persist each release for idempotent recovery. If persistence
fails, stop further releases and report the resource and failure for retry.

## Safety

- Never remove unrelated, shared, or ownership-uncertain resources. Follow
  applicable permissions and obtain required authorization.
- Never discard uncommitted changes or unintegrated results, including on
  cancellation, or force-delete branches or worktrees.
- Do not mark inaccessible or ambiguous resources as absent.


## Backlog-bound completion

Inspect the optional workflow-state backlog binding before releasing resources or deleting the task directory. For a bound execution load its original provider using the shared [adapter contract](../../backlog/README.md), verify the backlog, ticket, current execution ID and runner ownership. Durable backlog files are never disposable task resources. This protocol applies to independent cleanup calls too.

- For successful implementation, the runner persists the verify event with final verification and reachable commit evidence before cleanup starts. Confirm the verified checkpoint. Reconcile interruptions against Git and per-resource records, resuming only unfinished releases.
- After all releases succeed, persist cleanup success in task state, report results, and check directory ownership and contents. Persist receipt for that exact execution before removing the directory. A failed receipt write retains the directory.
- Remove only the confirmed disposable directory, then persist complete. On restart after a receipt, check actual presence and ownership. Finish pending removal if safe or finalize from confirmed absence. An absent directory alone never proves success. Keep the durable checkpoint and report any uncertainty for recovery.
- Cancellation uses its own outcome and preserves cancelled status. An interrupted or unsuccessful cleanup retains recovery evidence. Never convert cancellation or failed cleanup to successful ticket completion.

## Task Directory Cleanup

- Remove the task directory, including its state and artifacts, after successful implementation, verification, commits, and resource cleanup. For successful development tasks, confirm that verification evidence meets the shared [automated testing policy](../../AGENTS.md#automated-testing) before removing the directory.
- Preserve task state and artifacts for interrupted, blocked, failed, or approval-pending tasks to support recovery.
- Preserve the task directory if cleanup fails.
- Never delete artifacts or resources belonging to other tasks.
- Present final findings, verification results, and cleanup results before removing the task directory.
- Verify the task directory belongs to the current task and contains no unrelated or uncommitted user work before removal. If safe removal is uncertain or fails, stop and report the remaining directory and retry action.
