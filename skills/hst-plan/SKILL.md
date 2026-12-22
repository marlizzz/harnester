---
name: hst-plan
description: Create an actionable implementation plan for a development task.
---

# Plan

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions.

## When to use

Create an actionable implementation plan for a development task.

## Preconditions

Establish the task outcome, scope, acceptance criteria, and constraints. Resolve material ambiguities before planning.

For a managed ticket, load the shared [adapter contract](../../backlog/README.md) and retrieve the ticket context before exploring. Use its scope, shared requirements and constraints, sources, dependencies and execution state. Derive verification from the ticket's acceptance criteria. Planning is read-only with respect to the backlog. Standalone planning uses the supplied task context.

## Workflow

1. **Explore.** Read the target root's current `AGENTS.md` under the shared [project constraints rules](../../AGENTS.md#project-constraints), applicable nested instructions, relevant documentation, implementation, dependencies, and tests.
2. **Analyze.** Identify affected components, architectural implications, dependencies, risks, and edge cases.
3. **Clarify.** Resolve ambiguities using repository evidence first. Ask the user only about material requirements, business rules, or decisions that cannot be inferred from existing context. Do not proceed with planning until blocking ambiguities are resolved.
4. **Design.** Select the simplest suitable solution consistent with project architecture and requirements.
5. **Decompose.** Break the design into independently meaningful logical changes. Evaluate candidate boundaries across domain behavior, persistence, database migrations, application services, API contracts, UI behavior, infrastructure, and configuration wherever relevant. Use these areas to find candidates and group by cohesive outcomes. Identify dependencies, order the changes accordingly, and identify the tests and verification required for each change.
6. **Plan.** Use the decomposition to write actionable, ordered implementation steps and the Commit Strategy. Identify dependencies between steps and required verification.
7. **Validate.** Ensure the plan covers all acceptance criteria and is technically feasible. Check proposed module placement, architectural boundaries, dependency direction, technology choices and conventions against project instructions. Revise violations and report any unresolved conflict as an actionable blocker with the controlling clause. Review commit granularity in a separate pass:
   - Verify that each commit is cohesive and look for independently meaningful changes that can be split out.
   - Walk through the sequence and verify that each intermediate state is consistent, buildable, and testable using only the preceding commits and the commit under review.
   - Check that the implementation steps, affected files, tests, and commit boundaries align. If the strategy proposes one commit, check the alternatives and rationale against the shared Git commit policy.
   - If a check fails, revise the Commit Strategy and any affected plan sections, then repeat the review before saving or presenting the plan.
8. **Save.** Write the plan to the designated Markdown file.

## Planning rules

- Apply KISS, DRY, and YAGNI.
- Use design patterns only where justified.
- Avoid speculative changes and premature abstractions.
- Keep the plan concise and implementation-oriented.
- Base decisions on repository evidence.
- Keep implementation and environment setup for the execution stage. Identify prerequisites and any necessary setup, build or migration commands in the plan under the shared [environment and command execution rules](../../AGENTS.md#environment-and-command-execution).
- Prioritize human-readable, maintainable code with clear control flow. Avoid unnecessary method extraction, excessive indirection, and trivial single-use helpers. Extract methods only when they improve readability, encapsulate meaningful behavior, or enable reuse.

## Decision policy

Resolve minor uncertainties independently. Clarify ambiguities and tradeoffs that materially affect the outcome, architecture, or scope.

## Architectural Decisions

- Distinguish user requirements from proposed design decisions.
- Explicitly highlight deviations from the requested design.
- Justify new architectural components, modules, dependencies, and abstractions. Explain their purpose, alternatives, and trade-offs.
- Request approval for material changes to the requested architecture or scope.
- Do not silently introduce additional requirements.

## Plan Structure and Granularity

- Start with a concise, readable summary.
- Separate architectural decisions, implementation design, execution steps, testing, and risks.
- Enumerate affected files with CREATE, MODIFY, MOVE, or DELETE actions and describe their intended changes.
- Identify existing and proposed classes, functions, methods, helpers, and interfaces affected by the implementation. Describe their responsibilities, interactions, and significant contracts.
- Identify functionality to reuse rather than duplicate.
- Explicitly highlight scope changes and decisions requiring user approval.
- Use headings, tables, and short paragraphs. Avoid dense blocks of prose.
- Keep technical detail proportional to task complexity. Avoid prescribing trivial implementation details.

## Presentation and Readability

Structure the plan for efficient human review:

- Use headings to separate logical sections.
- Use short paragraphs for explanations and reasoning.
- Use bullet lists for requirements, decisions, risks, and component responsibilities.
- Use numbered lists for implementation sequences.
- Use tables for affected files, component changes, and comparisons where appropriate.
- Use code blocks for proposed interfaces, signatures, directory structures, and non-trivial implementation examples.
- Highlight significant decisions and scope deviations.
- Avoid dense paragraphs, excessive nesting, and repetition.

Apply these formatting rules to both the saved plan and its presentation in the conversation.

## Definition of done

- All acceptance criteria are addressed.
- Implementation steps are actionable and ordered.
- Dependencies, risks, and verification are identified.
- The separate commit-granularity review passes. Each commit is cohesive, independently meaningful changes are split wherever feasible, intermediate states are consistent, buildable, and testable, and the steps, files, tests, and boundaries align.
- Material assumptions are documented.
- The plan is saved.
- A self-contained implementation design is presented in the conversation.

## Output

The plan must include:

- Objective and scope.
- Implementation Design (see below).
- Implementation steps.
- Testing and verification strategy (see below).
- A `## Commit Strategy` section (see below).
- Risks and assumptions, where applicable.

## Output Delivery

Save the complete plan to the task artifact and present a readable implementation design in the conversation, including:

- Proposed architecture and key design decisions.
- Affected files and their intended changes.
- New and modified components, classes, functions, and interfaces.
- Significant risks, assumptions, and trade-offs.
- Testing and verification strategy.
- The ordered Commit Strategy from the saved plan.

The conversational output must be self-contained and sufficient for the user to assess the proposed design without opening files. A file path, completion notification, or generic summary does not satisfy this requirement. Report any unresolved blockers.

## Implementation Design

- Identify affected files, modules, components, classes, and functions using concrete repository references.
- Describe the proposed changes, how they interact, and existing functionality to reuse.
- Describe relevant data flow, interfaces, and dependencies.
- Justify significant technical decisions and trade-offs.
- Give another agent enough detail to implement the plan without repeating the design process.

## Testing and verification strategy

Apply the shared [automated testing policy](../../AGENTS.md#automated-testing). Before implementation, map each changed behavior to its requirement and acceptance criterion and to concrete test scenarios. Describe inputs or preconditions, expected observable outcomes and relevant state transitions or invariants independently of the proposed design. Include positive, negative, boundary and regression cases where applicable.

Select suitable test types, files, fixtures and verification commands. Identify which scenarios must demonstrate Red before implementation and explain any TDD exception. Plan the minimum necessary testing infrastructure. Identify requirements that automation cannot meaningfully verify and justify any manual substitute, including what it can establish.

Align scenarios and checks with the ordered implementation steps and Commit Strategy. Pair each logical change with its corresponding tests and verification. Include the strategy in the saved plan and user-visible presentation.

## Commit Strategy

Apply the shared [Git commit policy](../../AGENTS.md#git-commits). Turn the Decompose stage's logical changes into proposed commits in execution order.

For each proposed commit, specify:

- A concise proposed commit message.
- The scope of the change and its intended outcome.
- The affected files, including any test files added or updated.
- The tests included in that commit and the commands or other checks that verify the change at that point in the sequence. Identify the applicable checks when automated tests do not apply.

Before selecting a single commit, explicitly evaluate alternative boundaries and summarize the result in the strategy. If the commit combines multiple meaningful responsibilities, name them and explain concretely which intermediate state would be inconsistent, broken, or unverifiable under the proposed split. If the design contains one cohesive change, explain briefly why the candidate boundaries do not yield separate logical outcomes.

Include the same ordered list and any single-commit justification under `## Commit Strategy` in the saved plan and in the user-visible plan summary, whether displayed in the terminal or Codex Desktop. Keep the required per-commit details visible when shortening the summary or presenting the plan for approval.
