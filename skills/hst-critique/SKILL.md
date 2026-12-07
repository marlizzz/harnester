---
name: hst-critique
description: Evaluate an implementation plan before development.
---

# Critique

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions.

## When to use

Evaluate an implementation plan before development.

## Preconditions

Establish the task scope, acceptance criteria, project context, and proposed plan.

## Workflow

1. **Explore.** Read the plan, requirements, project instructions, and relevant implementation.
2. **Assess.** Evaluate the plan against the critique criteria. Validate assumptions and technical decisions against repository evidence.
3. **Challenge.** Identify overlooked requirements, incorrect assumptions, unnecessary complexity, risks, and viable simpler alternatives.
4. **Report.** Produce prioritized, evidence-based, actionable findings.

## Critique criteria

- **Completeness:** requirements, acceptance criteria, and affected components.
- **Feasibility:** technical assumptions, dependencies, and implementation constraints.
- **Architecture:** boundaries, responsibilities, contracts, and project conventions.
- **Simplicity:** KISS, DRY, YAGNI, premature abstractions, and unnecessary design patterns.
- **Reliability:** failure scenarios, edge cases, concurrency, and data integrity.
- **Security:** vulnerabilities and sensitive data handling.
- **Performance:** potential bottlenecks and resource implications.
- **Compatibility:** regressions, breaking changes, and migration requirements.
- **Verification:** sufficient and meaningful testing strategy.
- **Actionability:** clear implementation steps, ordering, and dependencies.
- **Scope:** unnecessary changes and unrelated work.

## Rules

- Challenge decisions constructively using evidence.
- Distinguish actual deficiencies from preferences and speculative risks.
- Recommend alternatives only when they provide a meaningful improvement.
- Do not manufacture findings.
- Do not demand unnecessary implementation details.
- Do not modify the plan or implement changes.

## Definition of done

- All relevant critique criteria have been assessed.
- Findings are justified, prioritized, and actionable.
- Unresolved assumptions and limitations are documented.

## Output

For each finding, report:

- Severity (P0–P3).
- Relevant plan section.
- Problem and impact.
- Recommended correction.

Provide an overall verdict: **Approved**, **Revision required**, or **Blocked**.

If no actionable issues are found, state that explicitly.
