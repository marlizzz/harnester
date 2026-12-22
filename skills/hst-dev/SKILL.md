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

1. **Explore.** Read the target root's current `AGENTS.md` under the shared [project constraints rules](../../AGENTS.md#project-constraints), applicable nested instructions, relevant documentation, implementation, tests, and callers. Identify existing working-tree changes. Check the planned work against the project rules and report conflicts before implementing affected changes.
2. **Prepare.** Apply the shared [environment and command execution rules](../../AGENTS.md#environment-and-command-execution) to make the prerequisites for implementation and verification usable.
3. **Implement.** Use the testing strategy below to deliver the smallest coherent change satisfying the acceptance criteria. Update documentation as needed and apply the shared [profile refresh rules](../../AGENTS.md#project-profile) to implementation changes, including review fixes.
4. **Review.** Inspect the final diff, including new files, for correctness, scope, and unintended changes. Verify architectural boundaries, dependency direction, module organization, technology choices and engineering conventions. Fix in-scope violations before committing and report unresolved violations as actionable blockers.
5. **Verify.** Run necessary builds and authorized migrations when the change requires them. Run affected tests, relevant regression suites and static checks after implementation and each revision using the project's commands.

## Implementation rules

- Stay within task scope.
- Reuse existing components where appropriate.
- Avoid unrelated refactoring, unnecessary dependencies, and complexity.
- Preserve existing changes made by others.
- Follow Clean Code, KISS, DRY, and YAGNI principles. Favor readability, maintainability, and simplicity. Apply design patterns only when they solve a concrete problem. Avoid premature abstractions and overengineering.

## Commit Management

Apply the shared [Git commit policy](../../AGENTS.md#git-commits). Use the plan's Commit Strategy as guidance and adjust boundaries or ordering when implementation reveals a more cohesive grouping. For each completed logical change, inspect and verify its contents, then commit it before moving on when feasible. Apply the same process to review fixes.

## Testing

Apply the shared [automated testing policy](../../AGENTS.md#automated-testing). Use the approved test strategy when available. For standalone work without a plan, derive scenarios and expected outcomes from the task requirements before writing the implementation. Add required coverage discovered during development. Surface material changes to approved scenarios and return changes that affect the approved design or scope through the applicable revision and approval process. Do not use production resources or real user data without explicit authorization.

Repeat the cycle for each meaningful behavioral increment:

1. **Red.** Write or update the tests first and run them against the existing implementation. Confirm failure for the expected behavioral reason. Syntax errors, broken imports, missing dependencies, invalid fixtures and infrastructure failures provide no Red evidence. Investigate an unexpected pass to distinguish existing behavior from an ineffective test.
2. **Green.** Implement the simplest correct change satisfying the requirements. Run the affected tests and confirm they pass with their requirement-derived expectations.
3. **Refactor.** Improve readability, maintainability or architectural compliance where needed while preserving verified behavior. Rerun the affected tests after refactoring.

Before each logical commit, run its required checks and relevant regression tests. When Red is technically inapplicable, document why and perform the remaining verification.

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
- Test scenarios and their requirements, Red commands and observed failure reasons, Green commands and results, and any post-refactoring commands and results.
- Technical justifications for TDD exceptions and reasons for material changes to previously approved test scenarios.
- Skipped checks and reasons.
- Failures and unverified behavior.
- Material assumptions, tradeoffs, limitations, and blockers.
- Remaining work and required input, if any.

In a workflow task, record the report in `dev.md` in the task directory and preserve earlier rounds when adding revision evidence. Distinguish observed results, unexecuted checks and unavailable historical evidence.
