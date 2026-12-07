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

1. **Explore.** Read relevant requirements, project instructions, implementation, tests, and affected components.
2. **Inspect.** Review the complete diff, including new files, against the review criteria. Trace affected behavior and dependencies where necessary.
3. **Verify.** Run relevant tests and static checks when needed to confirm findings.
4. **Report.** Produce prioritized, evidence-based, actionable findings.

## Review criteria

- **Correctness:** logic, requirements, acceptance criteria, and regressions.
- **Architecture:** boundaries, responsibilities, dependencies, and project conventions.
- **Code quality:** Clean Code, KISS, DRY, YAGNI, and appropriate design patterns.
- **Readability:** naming, clear control flow, unnecessary abstractions, indirection, and method extraction.
- **Reliability:** error handling, edge cases, concurrency, and resource management.
- **Security:** authorization, input validation, vulnerabilities, and sensitive data exposure.
- **Performance:** inefficient algorithms, redundant operations, queries, and resource usage.
- **Testing:** changed behavior and regression coverage; meaningful, correct assertions; isolation, determinism, readability, and maintainability; excessive mocking or coupling to implementation; unauthorized weakening or removal of tests.
- **Compatibility:** breaking changes, contracts, and backward compatibility.
- **Scope:** unrelated changes, unnecessary dependencies, and refactoring.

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
- Verification limitations are documented.

## Output

Report findings in descending severity. For each finding, include:

- Severity and title.
- File and line reference.
- Problem and impact.
- Recommended correction.

Include verification results, limitations, and an overall verdict: **Approved**, **Changes required**, or **Blocked**.

If no actionable issues are found, state that explicitly.
