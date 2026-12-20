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

1. **Explore.** Read project instructions, relevant documentation, implementation, dependencies, and tests.
2. **Analyze.** Identify affected components, architectural implications, dependencies, risks, and edge cases.
3. **Clarify.** Resolve ambiguities using repository evidence first. Ask the user only about material requirements, business rules, or decisions that cannot be inferred from existing context. Do not proceed with planning until blocking ambiguities are resolved.
4. **Design.** Select the simplest suitable solution consistent with project architecture and requirements.
5. **Plan.** Break implementation into actionable, ordered steps. Identify dependencies between steps and required verification.
6. **Validate.** Ensure the plan covers all acceptance criteria, respects constraints, and is technically feasible.
7. **Save.** Write the plan to the designated Markdown file.

## Planning rules

- Follow project architecture and conventions.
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
- Material assumptions are documented.
- The plan is saved.
- A self-contained implementation design is presented in the conversation.

## Output

The plan must include:

- Objective and scope.
- Implementation Design (see below).
- Implementation steps.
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
- Apply the shared [automated testing policy](../../AGENTS.md#automated-testing). Map changed behavior and acceptance criteria to required automated tests. Identify test types, files to add or update, expected outcomes, relevant edge cases and failure modes, and verification commands. Plan the minimum necessary testing infrastructure when it is missing. Document any technically justified manual substitution.
- Give another agent enough detail to implement the plan without repeating the design process.

## Commit Strategy

Apply the shared [Git commit policy](../../AGENTS.md#git-commits). List proposed commits in execution order. For each commit, state its purpose, intended scope and corresponding tests where applicable. Scale the detail to task complexity. A single proposed boundary is sufficient for a small cohesive change.

Include the same ordered list under `## Commit Strategy` in the saved plan and in the user-visible plan summary, whether displayed in the terminal or Codex Desktop. Keep each commit's purpose and scope visible in shortened summaries and when presenting the plan for approval.
