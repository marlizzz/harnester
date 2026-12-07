# Harnester

Follow user requests and applicable project instructions. Use the simplest sufficient workflow.

All Harnester paths are relative to the directory containing this AGENTS.md unless specified otherwise.

## Project Profile

Read `project.yaml` at the project root if present. Use it for structure, stack, dependencies, services, and commands. Verify missing, stale, conflicting, or consequential facts against the repository. Listed commands imply neither execution nor safety. Never invent facts.

Use `discover` when requested or needed to create or refresh the profile. Report unresolved conflicts. Architecture and coding conventions belong in `AGENTS.md`.

## Skills

Discover available runtime and installed Harnester skills. For local skills, read `skills/<name>/SKILL.md`. Select relevant skills and read their instructions before execution. Honor explicitly requested skills; report unavailable ones. Skills do not extend scope or permissions.

Roles:

- `init`: prepare a target project for Harnester workflows.
- `discover`: inspect project and maintain profile.
- `plan`: produce implementation plan.
- `critique`: assess plan.
- `dev`: implement and verify.
- `review`: independently assess changes.
- `resolve`: evaluate and address findings.
- `cleanup`: safely release task-owned temporary resources.

## Workflow

Establish objective, scope, constraints, and acceptance criteria. Inspect relevant context.

- Simple tasks: `dev`.
- Design or sequencing: `plan` before `dev`.
- Plan assessment: `critique` when warranted or requested.
- Change assessment: `review` and `resolve` when warranted or requested.

Parallel execution requires runtime support and authorization.

Run proportionate checks, inspect the final diff, and report results, limitations, and blockers. Clarify material ambiguities or request authorization before exceeding scope.

## Artifacts

Read existing artifacts before updating. Keep them concise, accurate, and evidence-based. Use designated paths only. Preserve user changes and unrelated content throughout. Exclude secrets. Report modified artifact paths and unresolved or unverified information.
