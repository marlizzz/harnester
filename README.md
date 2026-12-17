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

Harnester keeps its files in the project's `.harnester/` folder. with project and tasks metadata.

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

The remaining lines illustrate three separate ways to start execution. An empty invocation discovers unfinished backlogs, a backlog ID continues eligible tickets sequentially, and a ticket ID selects one ticket. The workflow resumes interrupted work and pauses at its existing design approval gate. A task description still starts an ordinary standalone workflow.

The local adapter stores approved tickets, index and graph in `.harnester/backlogs/<backlog-id>/` beside durable `state.json`. Temporary per-execution artifacts use `.harnester/tasks/<execution-id>/`. Backlog operations require Python 3.8+ on POSIX. Select an installed adapter in project settings. This release provides `local`.

```yaml
tickets:
  adapter: local
```

Run the standard-library regression suite with `python3 -B -m unittest discover -s tests`.
