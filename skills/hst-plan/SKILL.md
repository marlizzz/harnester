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
   For UI tasks, identify and inspect the applicable requirements, design systems, visual references, and existing interface conventions under the shared [UI/UX Compliance policy](../../AGENTS.md#uiux-compliance).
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

For UI tasks, map applicable UI/UX requirements to implementation steps and observable verification criteria. Plan rendered-interface and interaction checks against the applicable baseline. Identify suitable tools, prerequisites, and foreseeable verification limitations before implementation.

## Commit Strategy

Apply the shared [Git commit policy](../../AGENTS.md#git-commits). Use the outcomes identified in the Decompose stage to plan a sequence of atomic commits.

### Choose boundaries by outcome

1. **Name the outcome.** Describe what a reviewer should be able to understand, verify, and revert as a unit. Give each candidate a single primary purpose, such as delivering a complete capability, fixing a defect, or making a behavior-preserving refactor. Identify the functional responsibility and implementation intent of each edit that contributes to that outcome.
2. **Check which operations belong together.** Separate capabilities that deliver distinct, independently meaningful outcomes. Group complementary operations when they complete the same capability or enforce the same contract. Pinning and unpinning complete one reversible operation on note state, while archiving changes a separate aspect of the note's lifecycle. Shared files, similar implementation patterns, common architectural layers, and membership in the same ticket are insufficient grounds for grouping independent changes.
3. **Order prerequisites and walk the intermediate states.** For each proposed split, ask what breaks if the later commit is absent. Put a prerequisite first if it leaves a consistent, buildable, and testable repository on its own. If a split would leave an incomplete contract, a broken build, or behavior that cannot be verified, try a compatible sequence or group the coupled changes and record the concrete reason. A single capability may require changes across persistence, services, the API, and the UI to work through its normal entry point. Keep those changes together when they collectively deliver that outcome and have no meaningful intermediate boundary.
4. **Review the sequence.** Check each commit against only its prerequisites and its own contents. Confirm the repository remains consistent, buildable, and testable at that point, and identify the commands or other checks that demonstrate it. Look for independent changes that can be reviewed and reverted separately, accounting for later commits that depend on them. Recombine fragments that have no distinct purpose or leave an incomplete intermediate state. Let the outcomes and dependencies determine the commit count.

### Place supporting changes

- Give preparatory refactoring its own commit when it has a clear behavior-preserving purpose and can be verified before the functional changes. Keep implementation-local restructuring with the change it supports when a separate step adds no meaningful outcome.
- Separate infrastructure or configuration changes when they provide a verifiable prerequisite or an independent operational outcome. Include a migration or configuration change with the capability when the two must land together to keep the repository consistent.
- Include documentation needed to describe the behavior or contract introduced by a commit. Use a separate commit for independently useful documentation that stays accurate at its place in the sequence.
- Include tests that verify changed behavior in the same commit as the implementation. Red and Green are verification steps within that commit. An independent test commit is appropriate for coverage of existing behavior, standalone test infrastructure, or supplemental scenarios spanning multiple capabilities that already have their required coverage.

### Example decomposition

| Proposed commit | Why this boundary works |
| --- | --- |
| `Extract shared note action handlers` | Establishes a behavior-preserving prerequisite that the existing suite can verify before any note behavior changes. |
| `Implement note pinning and unpinning` | Delivers both directions of the pin state transition through the normal entry points, with the tests needed to verify them. |
| `Implement note archiving and unarchiving` | Delivers a separate lifecycle capability with its own state transitions and tests. |
| `Implement note deletion` | Delivers a distinct lifecycle outcome that can be verified independently of pinning and archiving. |
| `Add E2E coverage for note lifecycle` | Adds a supplemental scenario across completed capabilities after each has its required behavior tests. |

The preparatory refactor and supplemental E2E commit are illustrative. Include either when it has a distinct purpose supported by the design and test strategy.

- **Too broad.** `Implement note actions` bundles pinning, archiving, and deletion because they share handlers and a ticket. Each capability has a distinct outcome and can land with its own verification.
- **Too fragmented.** Separate commits for the pin field, endpoint, UI control, and behavior tests can leave a partly wired capability whose normal user flow works only at the end. When those edits have no independent purpose, group them into the complete pinning and unpinning change.

### Record the strategy

List the proposed commits in execution order. Write concise, descriptive commit messages without Conventional Commits prefixes. For each commit, provide its proposed message, scope and intended outcome, affected files (including added or updated test files), tests included, and the commands or other checks that verify that revision. Identify applicable checks when automated tests do not apply.

If the sequence has one commit, summarize the alternative boundaries you evaluated. Explain why they yield one cohesive outcome or, if the commit combines distinct responsibilities, name those responsibilities and describe the specific inconsistent, broken, or unverifiable intermediate state that a split would create.

Present the same ordered list, per-commit details, and any single-commit justification under `## Commit Strategy` in the saved plan and the user-visible plan summary, including shortened summaries and approval presentations in the terminal or Codex Desktop.
