# Standalone ticket contract

The adapter renders every labeled section below in this order.

```markdown
# [ID] Ticket title

## Description

## Scope

## Out of Scope

## Requirements

## Acceptance Criteria

## Constraints

## Relevant Files

## Dependencies

## Source References
```

- Give an independent planner the objective, context and expected deliverable. Describe included and excluded responsibilities explicitly. Include applicable backlog-specific shared requirements and constraints in the ticket itself and give precise source anchors, including named clauses for pasted text.
- Every ticket inherits applicable rules from the target root's current `AGENTS.md`. In a ticket, cite the governing rule when needed to explain a concrete scope decision or verifiable outcome. Keep ticket-specific requirements, constraints and acceptance criteria explicit.
- Use a single-line title.
- Put each independently observable and verifiable outcome in its own Acceptance Criteria array entry. Supply criterion text without Markdown list markers so the adapter renders one bullet per entry. Use approved requirements to specify expected behavior, relevant boundaries, failure cases and invariants. Include implementation details only when required by the source. When an outcome cannot be verified through automation, identify it and explain why. Leave test design to planning and avoid adding business rules for coverage.
- Relevant Files can identify existing files, components or likely change areas. Leave new filenames, detailed implementation approaches, test code and commit steps to planning unless mandated by the source.
- Use “None” for empty optional sections. Record only hard prerequisites under Dependencies. Keep advisory order and conflicts in the graph.
- Use backlog-scoped kebab-case IDs. Reuse an existing ID across revisions for the same responsibility and assign new IDs to new responsibilities.
