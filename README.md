# Harnester

Harnester gives Codex and Claude Code a workflow for planning, writing, testing, and reviewing code.

## Install

Run this in a terminal:

```sh
sh "/path/to/harnester/install.sh"
```

If a skill is missing, start a new session.

## Use it in a project

Open your project in Codex or Claude Code. Send the first line to set up the project. The second line shows how to give Harnester a task.

**Codex**

```text
$hst-init
$hst-workflow Add a health check endpoint.
```

**Claude Code**

```text
/hst-init
/hst-workflow Add a health check endpoint.
```

## Project files

Harnester keeps project and task data in the project's `.harnester/` folder.
Workflow preflight validates and reuses `.harnester/project.json` across tasks,
tickets and resumes. Use `hst-discover` to request a refresh. Harnester also
refreshes the profile when it is missing, invalid or demonstrably out of date,
and updates affected fields when implementation changes the facts they record.

To override settings within a specific project, create `.harnester/settings.yaml`. For example, this lets Harnester revise its code once in response to review feedback. Other settings keep their defaults.

```yaml
workflow:
  max_review_revisions: 1
```

## Decompose an epic and execute its backlog

In Codex, invoke the skills with `$`. In Claude Code, use `/` with the same arguments.

```text
$hst-decompose Read specs/imports/ and decompose the requirements at Standard granularity.
$hst-workflow
$hst-workflow customer-imports
$hst-workflow validate-import
```

The first invocation presents tickets, source coverage, a dependency diagram, conflicts and execution waves for approval. The preferred strategy groups work by feature, identifies shared foundations, subdivides by operation where useful and orders by dependency. You can request another strategy or granularity independently.

When specifications imply changes to project-wide architecture or engineering rules, decomposition presents the proposed edits to the target project's `AGENTS.md` for separate approval before drafting tickets. The current project instructions apply to every ticket and standalone task during planning, critique, development, and review.

The remaining lines illustrate three separate ways to start execution. An empty invocation discovers unfinished backlogs, a backlog ID continues eligible tickets sequentially, and a ticket ID selects one ticket. The workflow resumes interrupted work and pauses at its existing design approval gate. A task description still starts an ordinary standalone workflow.

The local adapter supports multiple named backlogs under `.harnester/backlogs/`. The directory for each backlog starts with this layout.

```text
.harnester/backlogs/<backlog-id>/
  backlog.md
  backlog.json
  graph.json
  state.json
  tickets/<ticket-id>.md
  revisions/<approved-digest>/  # added by revisions, with its own overview, definition, graph and tickets
```

Open the backlog through the adapter for current ticket references and a Markdown overview with live execution progress. To revise a backlog, ask decomposition to update its existing ID. Review and approve the full candidate again. Revisions preserve execution history and do not run the backlog. Existing flat backlogs remain readable without migration.

Temporary execution artifacts use `.harnester/tasks/<execution-id>/`. Backlog operations require Python 3.8+ on POSIX. Select the adapter in the shared settings or override it in the project's `.harnester/settings.yaml`. This release provides `local`.

```yaml
tickets:
  adapter: local
```

Run the standard-library regression suite with `python3 -B -m unittest discover -s tests`.
