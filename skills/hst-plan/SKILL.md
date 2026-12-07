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
- Do not implement changes.
- Prioritize human-readable, maintainable code with clear control flow. Avoid unnecessary method extraction, excessive indirection, and trivial single-use helpers. Extract methods only when they improve readability, encapsulate meaningful behavior, or enable reuse.

## Decision policy

Resolve minor uncertainties independently. Clarify ambiguities and tradeoffs that materially affect the outcome, architecture, or scope.

## Definition of done

- All acceptance criteria are addressed.
- Implementation steps are actionable and ordered.
- Dependencies, risks, and verification are identified.
- Material assumptions are documented.
- The plan is saved.

## Output

The plan must include:

- Objective and scope.
- Implementation Design (see below).
- Implementation steps.
- Risks and assumptions, where applicable.

Report the plan file path and any unresolved blockers.

## Implementation Design

- Identify affected files, modules, components, classes, and functions using concrete repository references.
- Describe the proposed changes, how they interact, and existing functionality to reuse.
- Describe relevant data flow, interfaces, and dependencies.
- Justify significant technical decisions and trade-offs.
- Specify concrete test scenarios, edge cases, regression risks, verification commands, and success criteria proportional to scope and risk.
- Give another agent enough detail to implement the plan without repeating the design process.
