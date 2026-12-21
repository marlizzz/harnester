---
name: hst-decompose
description: Turn engineering specifications, epics or requirements into tickets and a dependency graph, review project constraint changes, and publish the backlog after explicit approval.
---

# Decompose

Resolve the physical skill directory and read shared `../../AGENTS.md`. From the target root read applicable instructions, the optional project profile and shared/project settings. Load the [adapter contract](../../backlog/README.md), [decomposition algorithm](decomposition.md) and [ticket contract](ticket-contract.md).

1. Extract atomic requirements and resolve any proposed updates to the target root's `AGENTS.md` under [stage 1](decomposition.md#project-constraint-review). Obtain explicit approval of the instruction changes and apply them before drafting tickets. This approval is separate from backlog publication.
2. Discover existing backlogs before drafting. Reuse an existing backlog identity on a repeat request and clarify ambiguous identity. For a revision, read the current definition and execution state through the adapter. Complete stages 2–6 in order, including the mandatory boundary, dependency and integration review.
3. Validate the candidate through the adapter and follow its review and approval protocol. Present the validated shared context and insert `tickets_markdown` directly into the conversation, preserving each ticket verbatim. Check that the final output includes every ticket, all labeled sections and the separate acceptance bullets. Include requirement coverage, risks, questions, the machine-readable graph and a Mermaid DAG with arrows from prerequisites to dependents. Explain immediate starts, blockers, chains, readiness waves, conflict-aware parallel groups and opportunities to reduce serialization. Label advisory edges and conflicts distinctly if drawn.
4. Request explicit approval of the complete validated candidate. After approval, check the current project instructions for changes affecting the candidate. Reconcile any conflict and revalidate and present a changed candidate for fresh approval. Publish with the reviewed digest and identical input. Report the outcome and resulting ticket references. Surface conflicts for reconciliation.

Decomposition ends at publication. Planning, implementation, assignments, execution scheduling and progress updates belong to separate invocations.
