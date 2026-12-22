---
name: hst-review
description: Review software changes against requirements and project standards.
---

# Review

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions.

## When to use

Review software changes for correctness, quality, and compliance with task requirements and project standards.

## Preconditions

Establish the task scope, acceptance criteria, project instructions, and changes under review.

## Workflow

1. **Explore.** Read the target root's current `AGENTS.md` under the shared [project constraints rules](../../AGENTS.md#project-constraints), applicable nested instructions, original requirements and acceptance criteria, the approved plan if available, and development execution evidence. Review test changes alongside the implementation diff.
2. **Inspect.** Review the complete task or ticket diff, including new files, and each individual task commit. Identify the task's base and commits from the execution evidence and Git history. Trace affected behavior and dependencies where necessary.
3. **Verify.** Confirm relevant required automated tests passed on the changes under review. Run them when passing evidence is missing, stale or inconclusive. Run static checks as needed to confirm findings. Apply the review boundary in the shared [environment and command execution rules](../../AGENTS.md#environment-and-command-execution) when preparing to run checks.
   For UI tasks, apply the shared [UI/UX Compliance policy](../../AGENTS.md#uiux-compliance). Inspect the rendered interface against the original requirements and applicable baseline. Exercise affected interactions and component states where applicable.
4. **Report.** Produce prioritized, evidence-based, actionable findings.

## Review criteria

- **Correctness:** logic, requirements, acceptance criteria, and regressions.
- **Architecture.** Check the changes against required boundaries, dependency direction, module organization, technology choices and engineering conventions. Report violations as actionable findings and cite the applicable project instruction.
- **Code quality:** Clean Code, KISS, DRY, YAGNI, and appropriate design patterns.
- **Readability:** naming, clear control flow, unnecessary abstractions, indirection, and method extraction.
- **Reliability:** error handling, edge cases, concurrency, and resource management.
- **Security:** authorization, input validation, vulnerabilities, and sensitive data exposure.
- **Performance:** inefficient algorithms, redundant operations, queries, and resource usage.
- **Testing:** assess test quality and evidence under the criteria below.
- **Compatibility:** breaking changes, contracts, and backward compatibility.
- **Scope:** unrelated changes, unnecessary dependencies, and refactoring.
- **Commits:** apply the shared [Git commit policy](../../AGENTS.md#git-commits). Check each commit for cohesion, atomicity, scope, corresponding tests and a descriptive subject. Flag unrelated changes, unjustified fragmentation and intermediate commits that break the build or tests without a documented technical reason.

## Test quality and evidence

Apply the shared [automated testing policy](../../AGENTS.md#automated-testing). Independently trace acceptance criteria and failure modes to tests. Check that the expected outcomes follow from the requirements, assertions are specific enough to detect relevant incorrect behavior, and mocks exercise the behavior at the intended boundary. Check for incidental implementation coupling and weakened regression coverage.

Check that Red and Green evidence is credible and matches the scenarios and changes, TDD exceptions are technically justified, and each logical commit contains its corresponding tests. Report evidence gaps explicitly. Passing checks do not override substantive correctness or coverage findings.

Where useful and proportionate, run targeted tests independently or check that a test fails against a known incorrect behavior. Use a disposable copy for any temporary verification edits, restore or remove those edits after the check, and keep them out of the implementation and commits. Report what the check establishes and any limits.

## Review rules

- Base findings on evidence, not speculation or personal preferences.
- Prioritize meaningful defects and risks over cosmetic issues. Assess explicit visual requirements under the shared UI/UX policy and report evidence-based visual or functional discrepancies with the expected and observed behavior.
- Explain the impact and recommend a practical correction.
- Avoid duplicate findings and unrelated pre-existing issues.
- Do not modify the implementation.
- Do not manufacture findings or claim unverified behavior as verified.

## Severity

- **P0 — Critical:** severe security, data loss, or system failure risk.
- **P1 — High:** significant defects, regressions, or unmet requirements.
- **P2 — Medium:** meaningful reliability, maintainability, or performance issues.
- **P3 — Low:** minor but justified improvements.

## Definition of done

- All relevant changes and review criteria have been assessed.
- Findings are supported by evidence and classified by severity.
- Approve only when the shared testing gate is met. Request changes for missing coverage or test failures that require a fix. Use Blocked when required verification, including required UI/UX verification, cannot be established. An absent design specification or unavailable verification tool is insufficient on its own to block approval. Use the applicable baseline and consider suitable alternative methods.
- Verification limitations are documented.

## Output Format

Use this structure. The findings below illustrate the format. Report only actual findings in descending severity and keep their IDs stable across iterations. Count current actionable findings only. Use **Approved**, **Changes Requested**, or **Blocked** as the verdict. State explicitly when there are no actionable findings.

```markdown
# Implementation Review

## Summary

Verdict: Changes Requested

Findings:
- Critical: 0
- High: 0
- Medium: 2
- Low: 0

## Reviewed Scope

- Correctness
- Requirements compliance
- Architecture
- Maintainability
- Regression risks
- Security
- Performance
- Test quality

## Findings

### R-001: Unintended CSS selector scope

- Severity: Medium
- Location: <file>:<line>
- Problem: ...
- Impact: ...
- Recommendation: ...

### R-002: Incorrect event propagation

- Severity: Medium
- Location: <file>:<line>
- Problem: ...
- Impact: ...
- Recommendation: ...

## Verification Evidence and Limitations

List verification methods, results, supporting evidence, and what remains unverified.
```
