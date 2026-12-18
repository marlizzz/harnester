# Ticket adapter contract

Both skills call the physical shared installation's `python3 -B <shared-root>/backlog/cli.py --adapter <provider> COMMAND ...` from the target project root. Resolve the provider from merged `tickets.adapter` using the shared settings rules. Validate it as a nonempty string, default local when absent. Never interpolate unchecked project values as shell commands. Python 3.8+ and a POSIX filesystem supporting flock and atomic rename are required for local backlog operations. The helper uses only the standard library.

| Command | Input and result |
|---|---|
| validate | Candidate JSON on stdin. Returns the canonical digest, derived graph and complete review text in tickets_markdown. Read-only. |
| publish --approved DIGEST | Identical candidate on stdin after explicit approval. Returns created or reused and stable ticket references. Conflicts preserve existing contents. |
| discover [ID] | Returns unfinished backlogs, or all exact backlog and ticket matches for ID, including completed ones. Empty and ambiguous results are valid. |
| show BACKLOG | Returns immutable definition, graph, versioned state and derived progress. |
| ticket BACKLOG TICKET | Returns a standalone Markdown task description. |
| update BACKLOG TICKET EVENT | JSON object on stdin with observed revision and current owner for an active attempt. Returns the new revision and attempt. On stale revision reload and reconcile before acting. |

## Publication input

A version 1 object contains id, title, strategy, rationale, granularity (Coarse, Standard or Fine), ordered tickets, recommended and conflicts. Each ticket contains id, title, group, objective, context and scope strings plus string arrays requirements, acceptance, sources, constraints, dependencies and exclusions. Supply empty arrays where appropriate. IDs follow the task-state kebab-case pattern. Dependencies refer to prerequisite IDs. Each recommended entry is [earlier, later, reason]. Each conflict entry is [ticket, otherTicket, reason]. Supply human-readable reasons. Validation derives hard edges and waves. Use identical input for review and publication. A replay compares the immutable definition and validates existing mutable state.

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

The provider registry in cli.py maps installed names to implementations of discover, definition, ticket, state, publish and revision-checked update. The update callback executes against a consistent snapshot. Providers must reject stale writes without applying the callback's mutations. Bind existing executions to their original provider across configuration changes. Confirm ownership before any workflow side effect on resume; a readable owner value alone does not establish that the previous session stopped. Never include owner values in user-facing progress reports.
