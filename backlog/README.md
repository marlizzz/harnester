# Ticket adapter contract

Run `python3 -B <physical-shared-root>/backlog/cli.py --settings '<merged settings JSON>' COMMAND ...` from the target project root. Resolve the physical installation and merge shared and project YAML settings using the shared instructions. Pass settings as structured JSON in a single argument. `tickets.adapter` defaults to `local` when absent. Supply `--adapter <provider>` instead when honoring a saved provider binding, or when passing an already resolved provider from an older caller. Use ordinary command arguments and JSON input. The local adapter uses Python 3.8+ and a POSIX filesystem supporting flock and atomic rename.

| Command | Input and result |
|---|---|
| validate | Candidate JSON on stdin. Returns the canonical digest, graph, shared review text in `backlog_markdown` and complete `tickets_markdown`. Read-only. |
| publish --approved DIGEST | Identical candidate JSON on stdin after explicit approval. Returns created, reused or revised and stable ticket-ID-to-reference mappings. Conflicts preserve existing contents. |
| discover [ID] | Returns unfinished backlogs, or all exact backlog and ticket matches for ID, including completed ones. Empty and ambiguous results are valid. |
| show BACKLOG | Returns the current definition, graph, execution state, derived progress and a live Markdown overview. |
| ticket BACKLOG TICKET | Returns the standalone Markdown ticket. |
| context BACKLOG TICKET | Returns the full ticket Markdown, shared requirements and constraints, sources, graph, readiness and execution state from one snapshot. |
| update BACKLOG TICKET EVENT | JSON object on stdin with observed revision and current owner for an active attempt. Returns the new revision and attempt. On stale revision reload and reconcile before acting. |

## Publication input and approval

A version 1 object contains `id`, `title`, `strategy`, `rationale`, `granularity` (Coarse, Standard or Fine), ordered `tickets`, `recommended` and `conflicts`. Supply `shared` with arrays `sources`, `requirements`, `constraints`, `engineering_instructions`, `scope`, `exclusions` and `open_decisions` as applicable. Existing definitions may omit shared context.

Each ticket contains `id`, `title`, `group`, `objective`, `context` and `scope` strings plus string arrays `requirements`, `acceptance`, `sources`, `constraints`, `dependencies`, `exclusions` and optional `relevant_files`. Use the shared [ticket contract](../skills/hst-decompose/ticket-contract.md). Dependencies refer to prerequisite IDs. Each advisory entry is `[earlier, later, reason]`. Each conflict entry is `[ticket, otherTicket, reason]` and applies symmetrically. Validation derives hard edges and readiness waves.

Discovery, drafting and validation leave durable backlog data untouched. Present the complete validated candidate before asking for approval. Validate and present every changed candidate and require fresh explicit approval. Only then call publish with the reviewed digest and identical candidate. The digest covers all candidate fields. It identifies the reviewed input and does not stand in for the user's approval.

For a revision include `base_digest` equal to the current `state.definition_digest` from show. Retain the backlog ID and stable IDs for the same responsibilities. Reconcile stale results with the latest definition, then validate, present and obtain approval again. Exact current replay returns existing references and leaves execution state intact. Revisions require no active attempt. Preserve all tried tickets and their recorded history. New ticket IDs start pending.

## Consuming tickets

For a standalone invocation with an explicit managed ticket, resolve its identity through discover using the configured adapter and clarify ambiguous matches. For an existing bound execution use its saved provider and IDs. Load context from the adapter. Use the complete description, shared instructions, scope, sources, graph and execution state. Planning and development read context. The workflow checks readiness, owns the execution lifecycle and updates state through the adapter. Apply workflow design and review gates as usual. Ordinary standalone tasks require no backlog commands.

## Local persistence

The adapter keeps a versioned definition, graph, Markdown overview and standalone ticket files in the established project-local backlog directory. A revision stages a complete immutable bundle under `revisions/<approved-digest>/` and activates it by atomically replacing `state.json` under the same writer lock used for execution updates. State holds the current definition digest and is the sole authority for live execution data. The static `backlog.md` records approved scope and graph information. Use show for its live rendering with current ticket statuses and progress. Existing flat backlogs and both older ticket renderings remain readable in place. Use adapter commands for the current definition and ticket references after revisions.

## Execution events

| Event | Preconditions and effects |
|---|---|
| claim | Pending ticket, all hard prerequisites completed, no active attempt. Allocates a unique workflow execution ID and owner. |
| retry | Explicit user authorization for a failed, cancelled or blocked ticket. Reconcile retained artifacts and prior commits first. Creates a fresh attempt, preserving history. |
| takeover | After establishing the previous runner stopped, transfer the active attempt to the resuming session. Retain the execution ID and checkpoint. |
| start | After initializing or recovering the bound task state, move from claimed to running. |
| await / approve | Mirror the persisted workflow approval pause or explicit design approval. |
| blocked / failed / cancelled | Record an isolated stop before verified completion with a reason string. After verification preserve the checkpoint and suspend on cleanup errors. |
| verify | After final verification and commit check supply verification as a summary of checks and results, and commits as an array of full hashes reachable from HEAD. Records the committed checkpoint. |
| receipt | After successful resource cleanup, persisted release records, final report and ownership checks, authorize removal of this execution directory. |
| complete | After receipt and confirmed absence of the execution directory, record completion. |

The provider registry in cli.py maps installed names to implementations of discover, snapshot, ticket, publish and revision-checked update. Discover returns coherent definition, graph and state snapshots. Snapshot retrieves the same triple for a single backlog. The update callback executes against a consistent snapshot. Providers must reject stale writes without applying the callback's mutations. Bind existing executions to their original provider across configuration changes. Confirm ownership before any workflow side effect on resume; a readable owner value alone does not establish that the previous session stopped. Never include owner values in user-facing progress reports.
