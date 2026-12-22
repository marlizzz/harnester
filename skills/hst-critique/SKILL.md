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

1. **Explore.** Read the target root's current `AGENTS.md` under the shared [project constraints rules](../../AGENTS.md#project-constraints), applicable nested instructions, the plan, requirements, and relevant implementation.
2. **Assess.** Evaluate the plan against the critique criteria. Validate assumptions and technical decisions against repository evidence.
3. **Challenge.** Identify overlooked requirements, incorrect assumptions, unnecessary complexity, risks, and viable simpler alternatives.
4. **Report.** Produce prioritized, evidence-based, actionable findings.

## Assessment Criteria

Validate the plan against the task requirements and actual codebase. Assess:

- Requirements completeness and acceptance criteria.
- Technical feasibility and correctness.
- Accuracy of repository references and assumptions.
- Completeness of affected files, components, and interfaces.
- Compliance with project instructions on architectural boundaries, dependency direction, module organization, technology choices and engineering conventions. Check proposed changes even when the ticket or plan omits the governing rule. Report violations as actionable findings and cite the applicable clause.
- Reuse of existing functionality.
- Unnecessary complexity, abstractions, and scope expansion.
- Unjustified architectural additions, scope deviations, and decisions requiring user approval.
- Whether the plan is sufficiently structured, readable, and specific for human review and implementation.
- Dependencies, integration points, and implementation sequencing.
- Regression, reliability, compatibility, security, and performance risks.
- Test strategy adequacy under the shared [automated testing policy](../../AGENTS.md#automated-testing) and the criteria below.
- Whether the Commit Strategy proposes cohesive, verifiable changes in a workable order under the shared [Git commit policy](../../AGENTS.md#git-commits).
- Implementation readiness: another agent can execute without significant redesign.

Challenge assumptions and technical decisions with repository evidence. A plan that only restates requirements does not merit approval.

## Testing strategy assessment

Assess the test design independently of the implementation design. Trace the original requirements and acceptance criteria to the planned scenarios. Check expected outcomes for independent support and identify unverified requirements, missing behaviors, boundaries, failure modes and regression cases.

Check for unnecessary implementation coupling, excessive mocking, unsuitable test types and missing prerequisites or actionable commands. Check Red coverage, technical justifications for TDD exceptions or manual substitutes, and verification of each logical commit. Report deficiencies through the existing findings and severity scale. Require material deficiencies to be corrected and reassessed through the plan revision loop before approval.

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

## Output Format

Report **Approved** or **Changes Requested**, counts of current actionable findings by severity and total, assessed scope, findings, and assessment limitations and unresolved assumptions. Report blockers explicitly and withhold approval when assessment is blocked. Approve only when no actionable findings remain and assessment supports approval. Zero findings is valid.

For each evidence-based, actionable finding, provide:

- ID and title, starting with `C-001`, `C-002`, etc.
- Severity: Critical, High, Medium, or Low.
- Location: plan section and relevant repository references.
- Problem, implementation impact, and actionable recommendation.

Severity definitions:

- **Critical:** fundamentally invalid or unsafe approach.
- **High:** likely implementation failure, major regression, or unmet requirement.
- **Medium:** significant design weakness, ambiguity, or maintainability risk.
- **Low:** minor improvement with limited impact.

Keep stable IDs across iterations. Preserve earlier findings and append their resolution status and rationale. Keep resolved findings in the history and out of current actionable counts.
