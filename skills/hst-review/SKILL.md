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

1. **Explore.** Read the target root's current `AGENTS.md` under the shared [project constraints rules](../../AGENTS.md#project-constraints), applicable nested instructions, relevant requirements, implementation, tests, and affected components.
2. **Inspect.** Review the complete task or ticket diff, including new files, and each individual task commit. Identify the task's base and commits from the execution evidence and Git history. Trace affected behavior and dependencies where necessary.
3. **Verify.** Confirm relevant required automated tests passed on the changes under review. Run them when passing evidence is missing, stale or inconclusive. Run static checks as needed to confirm findings. Apply the review boundary in the shared [environment and command execution rules](../../AGENTS.md#environment-and-command-execution) when preparing to run checks.
4. **Report.** Produce prioritized, evidence-based, actionable findings.

## Review criteria

- **Correctness:** logic, requirements, acceptance criteria, and regressions.
- **Architecture.** Check the changes against required boundaries, dependency direction, module organization, technology choices and engineering conventions. Report violations as actionable findings and cite the applicable project instruction.
- **Code quality:** Clean Code, KISS, DRY, YAGNI, and appropriate design patterns.
- **Readability:** naming, clear control flow, unnecessary abstractions, indirection, and method extraction.
- **Reliability:** error handling, edge cases, concurrency, and resource management.
- **Security:** authorization, input validation, vulnerabilities, and sensitive data exposure.
- **Performance:** inefficient algorithms, redundant operations, queries, and resource usage.
- **Testing:** assess compliance with the shared [automated testing policy](../../AGENTS.md#automated-testing). Identify missing tests for changed behavior, edge cases and failure modes. Check assertions for meaning and correctness, assess maintainability and isolation, and flag excessive mocking, implementation coupling or unjustified weakening of tests.
- **Compatibility:** breaking changes, contracts, and backward compatibility.
- **Scope:** unrelated changes, unnecessary dependencies, and refactoring.
- **Commits:** apply the shared [Git commit policy](../../AGENTS.md#git-commits). Check each commit for cohesion, atomicity, scope, corresponding tests and a descriptive subject. Flag unrelated changes, unjustified fragmentation and intermediate commits that break the build or tests without a documented technical reason.

## Review rules

- Base findings on evidence, not speculation or personal preferences.
- Prioritize meaningful defects and risks over cosmetic issues.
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
- Approve only when the shared testing gate is met. Request changes for missing coverage or test failures that require a fix. Use Blocked when required verification cannot be established.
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

## Verification Limitations

List checks run, results, and what remains unverified.
```
