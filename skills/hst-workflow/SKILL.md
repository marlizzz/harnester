---
name: hst-workflow
description: Execute a standalone development task or discover, run and resume approved backlogs sequentially through planning, critique, development, review, resolution, and cleanup.
---

# Workflow

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions and the [automated testing policy](../../AGENTS.md#automated-testing).

Execute a development task using Harnester skills sequentially.

## Invocation

Use the single-task pipeline below for a task description. A clear prose task goes straight to preflight and needs no backlog helper. With no argument, use adapter discovery before initializing anything. For an ID-shaped argument, discover exact backlog and ticket matches. Offer the available options when multiple backlogs or kinds of reference match. If an unknown argument could be a description or an ID, clarify intent. Report no available work for empty discovery. A specific backlog runs its loop. A specific ticket runs only that ticket and reports unmet prerequisites. Never treat a completed ticket as new work.

## Backlog loop

Read the physical shared [ticket adapter contract](../../backlog/README.md). Load the configured provider and use its commands from the target root. Each approved definition is immutable. Run a single ticket at a time.

1. Load show, validate the snapshots and reconcile the active attempt with the bound workflow state, repository and commits. Report selected backlog, total, all status counts, eligible tickets, unmet prerequisites, next selection and rationale. Distinguish pending tickets held by dependencies from recorded blocked attempts.
2. Resume active work before claiming new work. A different live owner or unclear ownership requires intervention. Transfer ownership only after confirming the old runner stopped. An outstanding approval suspends the entire backlog. For an explicit ticket selection, report a different active ticket as a blocker.
3. Select the first eligible ticket returned by progress, or the explicitly requested eligible ticket. The selector ranks by fewest outstanding advisory predecessors then approved index order. Call claim with the observed revision before creating task artifacts. Use the returned execution ID as the task directory ID. Retrieve context for the claimed ticket, use its full Markdown as the description, and bind the task state to provider, backlog_id and ticket_id. Exclusively create a fresh directory; reconcile a pre-existing directory only on confirmed matching identity. Start the bound execution via the adapter. Run the existing preflight and single-task steps below, with preflight before creation of task state.
4. Mirror each approval pause with await after persisting workflow state and before asking. On explicit approval persist workflow approval and mirror approve. If interrupted between writes, reconcile the exact plan, critique and persisted approval decision before advancing. Re-present the design if approval evidence is incomplete. A requested revision returns to plan and critique for fresh approval; keep the backlog suspended through revision. Preserve all stage output and revision limits.
5. On isolated failure persist the workflow outcome and mirror failed or blocked with its reason. Preserve recovery artifacts. An explicit cancellation follows the existing cancellation cleanup rules and records cancelled. Stop the loop for suspension, cancellation, required intervention or unrecoverable error. A safe independent pending ticket can proceed after an isolated failure. Do not retry failed, blocked or cancelled attempts automatically.
6. On success use the bound completion protocol in hst-cleanup. After each ticket reload show and report outcome, counts, newly eligible tickets, remaining blockers and next selection. Continue automatically until completion, the explicit ticket is finished, a gate applies or no eligible work remains. Report the final progress, remaining work and stop reason.

On restart a claimed attempt can initialize its reserved execution ID if absent. For a running attempt reconcile each persisted step, working tree and relevant commits; never redo implementation merely because a status write was interrupted. In particular check for commits made before verify. A verified attempt resumes cleanup only. A released receipt permits final removal or completion from confirmed absence. Missing running/verified state, invalid evidence or an ambiguous partially removed directory requires intervention. Preserve state on any failed adapter write and reconcile before additional side effects.

## Preflight

Before creating or resuming task state, resolve both roots and read the target
root's `AGENTS.md` under the shared [project constraints rules](../../AGENTS.md#project-constraints).
Read `hst-init`.
Check its prerequisites, including installed files, settings, instruction
references, runtime directory, and Git exclusions where applicable. Invoke
`hst-init` if setup is incomplete.

Load the project profile using the shared [profile checks](../../AGENTS.md#project-profile).
Reuse a valid profile unless there is concrete evidence of staleness or the user
requested a refresh. Honor an explicit refresh once per request, including in
a multi-ticket run. If init just created and validated the profile, reuse that
result. If init attempted discovery and could not finish, report its blocker.
Otherwise invoke `hst-discover` only for the shared refresh triggers and revalidate
after discovery. Stop if setup or profile validation remains blocked.
Use this preflight for prose tasks, backlog tickets and resumed execution. An
attempt already in cleanup or verified by the adapter continues cleanup only.

Pass the target root and its project instruction path to every stage, including
revision and resolution rounds. Use the current file and applicable nested
instructions alongside the task artifacts and ticket context. Refresh
instructions after init, on resume and before each execution stage. Apply
current project rules during final verification as well.

If current instructions make a prior plan noncompliant, surface the conflict
and return the affected design through the existing plan, critique and design
approval steps before continuing the affected implementation. Reconcile
completed work and commits on resume before determining what needs revision.

## Steps

1. **`hst-plan`.** Produce and save an implementation plan using the project profile from preflight. Map the original acceptance criteria to planned scenarios. For managed work, pass the adapter binding and ticket context.
2. **`hst-critique`.** Pass the original requirements and acceptance criteria with the plan for independent assessment of the design and testing strategy. Return actionable findings to `hst-plan` for revision. Repeat until approved.
3. **Design approval.** Apply the approval gate below after critique passes.
4. **`hst-dev`.** Once the design gate is satisfied, follow the approved plan and testing strategy. Prepare the application environment, implement and verify under the shared [environment and command execution rules](../../AGENTS.md#environment-and-command-execution). Save the development report as `dev.md` and register it in `artifacts.dev`. For managed work, pass the adapter binding and ticket context again.
5. **`hst-review`.** Pass the original requirements, acceptance criteria, approved plan, implementation and test changes, and development report for independent assessment.
6. **`hst-resolve`.** Evaluate review findings, including test quality findings. Return accepted findings to `hst-dev` for implementation. Preserve the new verification evidence in the development report and review history. Repeat review until no actionable findings remain.
7. **Final verification.** Inspect the final changes and run required automated tests and other relevant checks after review and resolution. Confirm any profile facts affected by the task are current, including changes recovered from an interrupted implementation. Return pending updates to `hst-dev`. Record test evidence for the final changes under the shared policy before recording successful verification.
8. **Commit check.** Check the incremental commits against the complete task changes before cleanup. Confirm completed task changes are committed and the task commits are reachable from the final HEAD. Return any verified but uncommitted task changes to `hst-dev` under the shared [Git commit policy](../../AGENTS.md#git-commits) and recheck before cleanup.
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
- Include the hashes and subjects of all commits created for the task, including review fixes, in the final summary even when work is blocked. For backlog execution, associate them with their tickets.

## Design Approval

Do not proceed to implementation or request design approval until the proposed design has been presented in the conversation.

After the plan passes critique, check the boolean `workflow.require_design_approval` from the merged settings. The shared setting is the default and the project override takes precedence. Reject invalid non-boolean values.

If enabled:
- Atomically persist `status: awaiting_approval` with `current_step: critique` and the completed critique recorded before asking; retain the plan and critique artifacts and task resources while waiting.
- End the current turn with a self-contained response presenting the final implementation plan and requesting explicit approval. Include the architecture and implementation design, affected files and components, key technical decisions, risks and assumptions, testing strategy, and critique findings and verdict.
- Never request approval without the design summary in the same response, even if it appeared earlier in the conversation. File references, a completion notification, or a generic summary are insufficient. Stop until a response arrives.
- On explicit approval of the current plan, atomically persist `status: in_progress` and `current_step: dev`, then proceed to development. Do not treat silence or elapsed time as approval.
- If changes are requested, persist `status: in_progress`, revise the plan and critique it again within the revision limit, then present the revised plan and request approval again. Never carry approval over to a changed plan.
- On resume with `awaiting_approval`, reconcile saved state and wait for or process the user's response; never start implementation without explicit approval.

If disabled, continue after a successful critique without an approval pause.

## Output Visibility

Present skill outputs in the conversation as each stage completes, independently of `require_design_approval`:

- Plan: the complete implementation plan.
- Critique: verdict, findings count by severity, individual findings, recommendations, and assessment limitations.
- Dev: implementation summary, setup and execution results including testing evidence and exceptions, commits created in the round, and remaining blockers.
- Review: verdict, findings count by severity, individual findings, code references, and verification limitations.
- Resolve: accepted and rejected findings with justification.
- Cleanup: released resources and removed artifacts.

Present findings before addressing them. Do not replace individual findings with a final summary. Report results from every revision iteration; file references alone are not sufficient.

## Finalization

- Complete all required implementation and review iterations.
- Run final verification.
- Confirm the commit check has passed.
- Execute cleanup.
- Report the final task outcome.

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
- Preserve historical `discover` entries. If a legacy task was interrupted at `discover`, use the preflight result and resume at planning. Preflight profile checks and repairs are not task steps.

### Persistence

- Persist state before and after each workflow step.
- Record the current step, completed steps, and revision counters.
- Register artifacts immediately after creation.
- Register resource allocation intent before creation.
- Update resource status after allocation or release.
- Record blockers and failures in `workflow.blockers`, including unresolved material testing deficiencies, missing required tests and failed or unexecuted required verification. Clear each testing blocker only when evidence shows it has been resolved.
- On resume, reconcile historical verification from available artifacts and Git. Older task states may have no registered development report. Record evidence gaps and recover verification where feasible. A final passing run cannot substitute for an unobserved Red result.
- Update `updated_at` on every write.
- Write state atomically as described in the shared instructions.
- Preserve state on interruption, failure, or while awaiting approval.

### Completion

- Mark the task completed only when the shared testing gate and other required verification pass, task changes are committed, and resource cleanup succeeds. Preserve blockers and recovery artifacts when the gate is unmet.
- Record and report cleanup results before removing the successful task directory as directed by `hst-cleanup`. Preserve it if cleanup fails.
