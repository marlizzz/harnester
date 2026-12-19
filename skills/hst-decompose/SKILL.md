---
name: hst-decompose
description: Turn engineering specifications, epics or requirements into standalone tickets and a dependency graph, then publish the backlog after explicit approval.
---

# Decompose

Resolve the physical skill directory and read shared `../../AGENTS.md`. From the target root read applicable instructions, the optional project profile and shared/project settings. Load the [adapter contract](../../backlog/README.md), [decomposition rules](decomposition.md) and [ticket contract](ticket-contract.md).

1. Read the supplied prose and referenced files or directories. Capture precise source anchors, shared requirements and constraints, scope boundaries, risks and open decisions. Honor the user's strategy and granularity choices. Present the approach and rationale and obtain agreement when significant product or architecture decisions remain. Leave missing specifications to their owners.
2. Discover existing backlogs before drafting. Reuse an existing backlog identity on a repeat request and clarify ambiguous identity. For a revision, read the current definition and execution state through the adapter. Draft standalone tickets and perform the mandatory split/merge review.
3. Validate the candidate through the adapter and follow its review and approval protocol. Present the validated shared context and every full ticket from `tickets_markdown` as individual Markdown sections in the conversation. Include requirement coverage, risks, questions, the machine-readable graph and a Mermaid DAG with arrows from prerequisites to dependents. Explain immediate starts, blockers, chains, readiness waves, conflict-aware parallel groups and opportunities to reduce serialization. Label advisory edges and conflicts distinctly if drawn.
4. Request explicit approval of the complete validated candidate. After approval, publish with the reviewed digest and identical input. Report the outcome and resulting ticket references. Surface conflicts for reconciliation.

Decomposition ends at publication. Planning, implementation, assignments, execution scheduling and progress updates belong to separate invocations.
