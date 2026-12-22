# Harnester

Follow user requests and applicable project instructions. Use the simplest sufficient workflow.

## Roots

Resolve the invoked skill's physical directory (follow registration symlinks). Its grandparent is the shared Harnester root. Read shared instructions, skills, schemas, and default `settings.yaml` there.

Use the requested target project root, or the Git root of the session when unambiguous. Read its root instructions and nested instructions applicable to affected paths. Resolve profile paths and run project commands from the target root. Store project data under its `.harnester/`.

Load shared settings, then overlay keys from optional project `.harnester/settings.yaml` recursively for mappings (other values replace). Preserve both files. Validate the settings you use.

Use only `.harnester/tasks/<task-id>/` in the current project for workflow state and artifacts. Validate task IDs against the shared schema. Reject symlinked runtime directories and task paths that escape the current task directory. Standalone skills retain their designated artifact paths unless running within a Harnester task.

The local ticket adapter owns durable approved definitions, tickets and execution state in `.harnester/backlogs/<backlog-id>/`. Workflow cleanup only releases disposable task resources.

## Project constraints

The target root's `AGENTS.md` governs project-wide architecture, technology choices, dependency rules and engineering conventions. Apply its relevant rules to every task and ticket, together with applicable nested instructions. Keep target-specific decisions in the target instructions, shared Harnester policies here and observed project facts in the project profile.

Read the current target `AGENTS.md` from disk during each planning, critique, development and review execution, including standalone runs and revisions. Ticket text, backlog snapshots and prior approvals do not waive inherited rules. If the file is absent, continue under the other applicable instructions. If it exists but cannot be read, report the path and block the affected work. Surface conflicts with requirements or nested instructions before proceeding with dependent work. Do not silently waive or rewrite project rules.

For an architectural violation, cite the controlling instruction, the affected requirement, plan section or code location, the impact and a concrete correction or decision needed. Use the stage's existing findings or blocker reporting.

## Task state

Use the shared schema as the reference for task-state fields and status values. Parse saved state as JSON and check the fields an operation relies on. If the file is unreadable or a required value is missing or invalid, stop the affected operation, report the file and problem, and preserve the saved state. Write updates atomically and preserve the existing file if writing fails.

## Project Profile

Load and reuse the target project's `.harnester/project.json` for structure, stack, dependencies, services, and commands across tasks, tickets, and resumes. Check that it is a version 1 JSON object and that any known fields present have the types documented in [the profile format](skills/hst-discover/SKILL.md#profile-format). Require a readable regular file at a non-symlinked profile path inside the project runtime directory. Use `python3 <shared-root>/skills/hst-discover/check-profile.py <target-root>` when Python is available. This read-only check exits 0 for a valid profile, 1 for a missing or invalid one, and 2 for an unsafe or unreadable path. Otherwise apply the same checks directly.

Use `hst-discover` only for a missing, invalid, demonstrably outdated, or explicitly requested profile refresh. Establish staleness from concrete evidence, such as a recorded manifest or directory being removed, or a known change to the configuration or script defining a recorded fact. Check relevant paths and evidence already available to the task. Avoid repository-wide inventories, command execution and freshness checks based solely on age, ticket identity, Git revision or ordinary source edits. Verify missing, conflicting, or consequential facts when needed for the task. Listed commands imply neither execution nor safety.

When implementation changes project structure, stack, dependencies, infrastructure, or development commands, use targeted `hst-discover` to refresh the affected fields from the changed evidence. Report unresolved conflicts. Architecture and coding conventions belong in `AGENTS.md`.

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

Derive test scenarios and expected outcomes from requirements, acceptance criteria, business rules and documented contracts. Cover new and changed observable behavior with automated tests. Follow the target project's test conventions and tooling. Prefer unit tests for isolated business logic, state management, validation and transformations. Use component, integration, contract and end-to-end tests where their scope matches the behavior and risk.

Choose coverage proportional to complexity and risk. Use meaningful assertions for observable outcomes, invariants, boundary conditions, failure modes and relevant state transitions. Avoid mirroring implementation logic, asserting incidental internal details, redundant tests and arbitrary coverage targets. Keep tests deterministic and maintainable.

Use test-driven development (TDD) for new or modified observable behavior and bug fixes wherever technically applicable. Follow **Red → Green → Refactor**. Verify an expected behavioral failure before implementing the change. For a bug fix, first reproduce the reported defect with a regression test. Make the tests pass, then rerun them after any refactoring. Document a technical justification when a meaningful failing test cannot reasonably be introduced, such as for documentation, formatting, behavior-preserving refactoring or some configuration changes. Existing verification still applies.

Never weaken assertions, change expected outcomes, skip tests or introduce excessive mocking merely to make an implementation pass. Explicitly justify updates to existing tests against an approved requirement or contract change when the expected behavior changes. Passing tests alone do not establish correctness or adequate coverage.

Use manual checks to supplement automation. Substitute manual verification for a specific behavior only with an explicit technical justification explaining why suitable automation is impractical. Document the manual check, its result and any remaining gap. When test infrastructure is missing, plan the necessary support.

Before reporting success, verify that required tests exist and pass on the final changes. Report the commands and results, any justified manual substitutions, and missing, failing or unexecuted required tests. Unresolved required testing gaps block completion.

## UI/UX Compliance

Apply this policy only to tasks involving user interfaces. Treat approved UI/UX specifications, design systems, mockups, and visual references as authoritative within their applicable scope. Assess layout, styling, component placement, visual hierarchy, interactive behavior, component states, accessibility, and responsive behavior where applicable. Report deviations from explicit UI/UX requirements as compliance defects and classify them by actual impact using the stage's existing severity definitions.

For changes affecting appearance or interactive behavior, verify the rendered interface. Code inspection and passing automated tests alone may leave visual requirements unverified. Choose methods suited to the application, available tools, and nature of the changes, in proportion to scope, complexity, and risk. Follow the shared automated testing and environment rules. Document the methods, results, evidence, and limitations, and claim compliance only for what the evidence establishes.

When explicit UI/UX specifications and visual references are absent, use task requirements, acceptance criteria, existing interface conventions, and the established design system where available. Verify observable behavior, usability, layout integrity, and consistency with the existing interface where applicable. Proceed without a separate design specification. Ground findings in the applicable baseline and observable impact. Resolve minor design decisions using project conventions and escalate only material ambiguities that available evidence cannot resolve.

## Git commits

Make each commit one cohesive logical change. Prefer incremental changes that can be verified with only their prerequisite commits in place. Feature or ticket scope and dependencies alone do not justify grouping distinct responsibilities. Combine them only when separating them would leave an inconsistent, broken, or unverifiable intermediate state. Document the concrete technical reason. Avoid artificial fragmentation and commit-count targets. Include the automated tests for changed behavior in the same commit as the behavior they verify. Follow project Git conventions and write concise, descriptive commit messages.

Red and Green are verification steps within a logical change. TDD requires no separate Red or Green commits.

Commit each logical change after verifying it. Check the proposed contents against the preceding commits without relying on pending changes. Leave each commit consistent, buildable and testable wherever technically feasible. Document any technical constraint that prevents this. Inspect the staged diff and include only task-owned changes. Preserve unrelated work, including existing staged changes. Keep secrets and temporary artifacts out of commits, and respect Git hooks.

Preserve the logical commit history. Squash, amend or otherwise rewrite existing commits only with explicit authorization. Push only when explicitly requested.

## Artifacts

Read existing artifacts before updating. Keep them concise, accurate, and evidence-based. Use designated paths only. Preserve user changes and unrelated content throughout. Exclude secrets. Report modified artifact paths and unresolved or unverified information. After successful implementation, verification, commits, and resource cleanup, remove the current task directory as instructed by `hst-cleanup`; retain it for recovery otherwise.
