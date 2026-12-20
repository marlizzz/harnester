# Harnester

Follow user requests and applicable project instructions. Use the simplest sufficient workflow.

## Roots

Resolve the invoked skill's physical directory (follow registration symlinks). Its grandparent is the shared Harnester root. Read shared instructions, skills, schemas, and default `settings.yaml` there.

Use the requested target project root, or the Git root of the session when unambiguous. Read its root instructions and nested instructions applicable to affected paths. Resolve profile paths and run project commands from the target root. Store project data under its `.harnester/`.

Load shared settings, then overlay keys from optional project `.harnester/settings.yaml` recursively for mappings (other values replace). Preserve both files. Validate the settings you use.

Use only `.harnester/tasks/<task-id>/` in the current project for workflow state and artifacts. Validate task IDs against the shared schema. Reject symlinked runtime directories and task paths that escape the current task directory. Standalone skills retain their designated artifact paths unless running within a Harnester task.

The local ticket adapter owns durable approved definitions, tickets and execution state in `.harnester/backlogs/<backlog-id>/`. Workflow cleanup only releases disposable task resources.

## Task state

Use the shared schema as the reference for task-state fields and status values. Parse saved state as JSON and check the fields an operation relies on. If the file is unreadable or a required value is missing or invalid, stop the affected operation, report the file and problem, and preserve the saved state. Write updates atomically and preserve the existing file if writing fails.

## Project Profile

Read `.harnester/project.json` in the target project if present. Use it for structure, stack, dependencies, services, and commands. Verify missing, stale, conflicting, or consequential facts against the repository. Listed commands imply neither execution nor safety. Never invent facts.

Use `hst-discover` when requested or needed to create or refresh the profile. Report unresolved conflicts. Architecture and coding conventions belong in `AGENTS.md`.

## Skills

Discover available runtime and installed Harnester skills. For local skills, read `skills/<name>/SKILL.md`. Select relevant skills and read their instructions before execution. Honor explicitly requested skills; report unavailable ones. Skills do not extend scope or permissions.

Roles:

- `hst-decompose`: review requirements and publish approved backlogs through the configured ticket adapter.
- `hst-workflow`: run the full development workflow for a standalone task or sequentially consume approved tickets.
- `hst-init`: prepare a target project for Harnester workflows.
- `hst-discover`: inspect project and maintain profile.
- `hst-plan`: produce implementation plan.
- `hst-critique`: assess plan.
- `hst-dev`: implement and verify.
- `hst-review`: independently assess changes.
- `hst-resolve`: evaluate and address findings.
- `hst-cleanup`: safely release task-owned temporary resources.

## Workflow

Establish objective, scope, constraints, and acceptance criteria. Inspect relevant context.

- Simple tasks: `hst-dev`.
- Design or sequencing: `hst-plan` before `hst-dev`.
- Plan assessment: `hst-critique` when warranted or requested.
- Change assessment: `hst-review` and `hst-resolve` when warranted or requested.

Parallel execution requires runtime support and authorization.

Run proportionate checks, inspect the final diff, and report results, limitations, and blockers. Clarify material ambiguities or request authorization before exceeding scope.

## Environment and command execution

Execute the commands needed to finish authorized work, including environment setup, dependency installation, builds, migrations and verification. Use project instructions, manifests, lockfiles and scripts to select commands and confirm their scope. Reuse an existing environment after checking its runtime, dependencies and configuration against the task. Where prerequisites are missing, create the needed Python virtual environment, install Python or Node.js dependencies with the project's tools, and configure task-local services or settings. Prefer isolated setup and preserve unrelated environments and settings. Register disposable resources through the existing task-state procedure when running in a workflow.

Check the configured target before running a migration or any command that changes data or shared resources. Use authorized local or disposable targets for verification. Shared or production changes require scope and authorization covering the specific operation. Apply existing permissions and approval gates before execution.

Check exit status and the expected outcome before moving on. Diagnose failures, fix and safely retry recoverable steps, and continue unaffected work. Ask the user to intervene only when progress requires permissions, credentials, an unavailable external resource, required approval, or a consequential operation outside the authorized scope. Report what actually ran, the result, and any remaining blocker. Label planned or unexecuted commands accordingly.

Planning and discovery may inspect prerequisites and identify commands within their scope. Leave installs, builds, migrations and other execution-stage setup to the execution stage. Review may run verification with an existing compatible environment or authorized disposable setup. Keep review setup and checks from modifying the implementation or shared environments.

## Automated testing

Cover new and changed backend and frontend behavior with automated tests. Include a regression test for each bug fix that would catch the original failure. Follow the target project's test conventions and tooling. Prefer unit tests for isolated business logic, state management, validation and transformations. Use component, integration and end-to-end tests where their scope matches the behavior and risk.

Choose coverage proportional to complexity and risk. Test observable outcomes with meaningful assertions and cover relevant edge cases and failure modes. Avoid redundant tests and arbitrary coverage targets. Keep tests deterministic and maintainable.

Use manual checks to supplement automation. Substitute manual verification for a specific behavior only with an explicit technical justification explaining why suitable automation is impractical. Document the manual check, its result and any remaining gap. When test infrastructure is missing, plan the necessary support.

Before reporting success, verify that required tests exist and pass on the final changes. Report the commands and results, any justified manual substitutions, and missing, failing or unexecuted required tests. Unresolved required testing gaps block completion.

## Git commits

Make each commit one cohesive logical change. A small ticket may fit in one commit. Split larger tickets at meaningful boundaries and avoid artificial fragmentation or commit-count targets. Include the automated tests for changed behavior in the same commit as the behavior they verify. Follow project Git conventions and write concise, descriptive commit messages.

Commit each logical change after verifying it. Check the proposed contents against the preceding commits without relying on pending changes. Leave each commit consistent, buildable and testable wherever technically feasible. Document any technical constraint that prevents this. Inspect the staged diff and include only task-owned changes. Preserve unrelated work, including existing staged changes. Keep secrets and temporary artifacts out of commits, and respect Git hooks.

Preserve the logical commit history. Squash, amend or otherwise rewrite existing commits only with explicit authorization. Push only when explicitly requested.

## Artifacts

Read existing artifacts before updating. Keep them concise, accurate, and evidence-based. Use designated paths only. Preserve user changes and unrelated content throughout. Exclude secrets. Report modified artifact paths and unresolved or unverified information. After successful implementation, verification, commits, and resource cleanup, remove the current task directory as instructed by `hst-cleanup`; retain it for recovery otherwise.
