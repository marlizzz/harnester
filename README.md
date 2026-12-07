# Harnester

Harnester gives Codex and Claude Code a workflow for planning, writing, testing, and reviewing code.

## Install

Harnester uses `check-jsonschema` to check saved task progress. Install it
before initializing a project and make sure your agent can run it. For example,
if you have pipx:

```sh
pipx install check-jsonschema
```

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
