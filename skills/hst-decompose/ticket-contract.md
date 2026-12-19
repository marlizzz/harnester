# Standalone ticket contract

The adapter renders each candidate ticket in this order.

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

- Give an independent planner the objective, context and expected deliverable. Describe included and excluded responsibilities explicitly. Include applicable shared requirements and constraints in the ticket itself and give precise source anchors, including named clauses for pasted text.
- Give each mandatory acceptance criterion its own bullet describing one observable outcome. Cover positive scenarios, negative cases, boundaries and relevant failure modes where applicable. Replace vague claims such as “works correctly” with conditions an independent reviewer can verify.
- Relevant Files can identify existing files, components or likely change areas. Leave new filenames, detailed implementation approaches, test code and commit steps to planning unless mandated by the source.
- Use “None” for empty optional sections. Record only hard prerequisites under Dependencies. Keep advisory order and conflicts in the graph.
- Use backlog-scoped kebab-case IDs. Reuse an existing ID across revisions for the same responsibility and assign new IDs to new responsibilities.
