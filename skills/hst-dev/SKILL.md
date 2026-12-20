---
name: hst-dev
description: Implement a defined software development task in an existing project, from context discovery through verification and completion reporting.
---

# Dev

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions.

## When to use

Implement software changes, fix bugs, or complete defined development tasks.

## Preconditions

Establish the outcome, scope, acceptance criteria, and constraints. Infer missing details from repository evidence when reasonable. Resolve essential uncertainties before dependent work.

For a managed ticket, load the shared [adapter contract](../../backlog/README.md) and retrieve the ticket context. Implement the approved plan within the ticket's scope and shared constraints. Verify its observable acceptance criteria and surface any variance between the approved plan and ticket contract before proceeding. The workflow owns execution state updates. Standalone development uses the supplied task context.

## Workflow

1. **Explore.** Read project instructions, relevant documentation, implementation, tests, and callers. Identify existing working-tree changes.
2. **Prepare.** Apply the shared [environment and command execution rules](../../AGENTS.md#environment-and-command-execution) to make the prerequisites for implementation and verification usable.
3. **Implement.** Make the smallest coherent change satisfying the acceptance criteria. Implement or update the required tests alongside the production changes. Update documentation as needed and apply the shared [profile refresh rules](../../AGENTS.md#project-profile) to implementation changes, including review fixes.
4. **Review.** Inspect the final diff, including new files, for correctness, scope, and unintended changes.
5. **Verify.** Run necessary builds and authorized migrations when the change requires them. Run affected tests, relevant regression suites and static checks after implementation and each revision using the project's commands.

## Implementation rules

- Follow project architecture and conventions.
- Stay within task scope.
- Reuse existing components where appropriate.
- Avoid unrelated refactoring, unnecessary dependencies, and complexity.
- Preserve existing changes made by others.
- Follow Clean Code, KISS, DRY, and YAGNI principles. Favor readability, maintainability, and simplicity. Apply design patterns only when they solve a concrete problem. Avoid premature abstractions and overengineering.

## Commit Management

Apply the shared [Git commit policy](../../AGENTS.md#git-commits). Use the plan's Commit Strategy as guidance and adjust boundaries or ordering when implementation reveals a more cohesive grouping. For each completed logical change, inspect and verify its contents, then commit it before moving on when feasible. Apply the same process to review fixes.

## Testing

Apply the shared [automated testing policy](../../AGENTS.md#automated-testing). Use the planned tests when a plan exists. Add any required coverage discovered during implementation. Never weaken assertions, skip or remove tests merely to pass. Change expected results only when requirements justify it. Report only test results supported by evidence. Do not use production resources or real user data without explicit authorization.

## Decision policy

Make reversible, in-scope decisions independently using repository evidence. Clarify material ambiguities, conflicting requirements, significant irreversible actions, or decisions beyond granted authority. Continue unaffected work where possible.

## Failure handling

Investigate failures, fix task-related regressions, and rerun affected checks. Distinguish pre-existing failures where possible. Never conceal failures or bypass validation. Preserve state when blocked.

## Definition of done

- Acceptance criteria satisfied.
- Required tests are present and passing under the shared testing policy, and necessary documentation is updated.
- Other required verification checks passed.
- Final diff reviewed with no unexplained changes.
- Completed task changes are committed under the shared policy.

Report incomplete or blocked status if any criterion remains unmet or unverified.

## Output

Report:
- Status and changes.
- Commit hashes and subjects created in this implementation round.
- Setup, build, migration and verification commands actually run and their results, as applicable.
- Skipped checks and reasons.
- Failures and unverified behavior.
- Material assumptions, tradeoffs, limitations, and blockers.
- Remaining work and required input, if any.
