# Decomposition rules

Honor the user's strategy and granularity choices. Default to hybrid feature-based decomposition and Standard granularity. Use features or operational behaviors to group related work after identifying responsibilities. Choose granularity independently of strategy and explain both choices.

## Algorithm

1. **Extract requirements and constraints.** Break authoritative sources into individually traceable requirements and architectural constraints. Capture precise source anchors, shared requirements and constraints, scope boundaries, risks and open decisions. Treat existing implementation plans as authoritative requirements only when explicitly authorized by the user. Leave missing specifications to their owners. Present the approach and rationale and obtain agreement when significant product or architecture decisions remain.
2. **Identify responsibilities.** Map each requirement to distinct engineering work before drafting tickets. Identify backend services, frontend consumers, shared foundations, reusable components and feature-specific integration where applicable. Evaluate complex state management, persistence, concurrency, retry, recovery and synchronization as distinct responsibilities.
3. **Identify contracts.** For each responsibility, specify its observable deliverable and what it needs for independent implementation and verification. Identify where a port, interface or test double lets a consumer develop and verify its contract before a provider is complete.
4. **Construct tickets.** Apply the granularity rules below. Give each ticket a cohesive objective and a verifiable deliverable. Include consumer-specific setup, configuration and scaffolding with the consumer. Give integration a dedicated ticket when it has its own acceptance outcome. Let ticket count follow the work.
5. **Build the dependency graph.** Distinguish prerequisites for implementation from prerequisites for integrating or verifying the real components. Add a hard edge only to the ticket whose implementation or acceptance actually requires a completed prerequisite. Check whether a port, interface or test double removes the need to wait for the real implementation. Keep integration prerequisites on the work that actually needs them. Record preferred sequencing as advisory ordering and potential overlapping edits as symmetric conflicts, with reasons.
6. **Review boundaries and dependencies before validation.** Inspect every ticket for multiple independently verifiable responsibilities. In Standard granularity, split each such ticket or record a concrete technical justification for retaining it. Check traceability in both directions, remove overlap, fill scope gaps and verify each ticket can be planned and accepted with its declared prerequisites. Remove unnecessary hard edges, check for cycles, and surface material risks and unresolved decisions.

## Granularity

- **Coarse.** Group related responsibilities around a common acceptance outcome. Split unrelated objectives or mechanisms with distinct risks or verification needs.
- **Fine.** Isolate narrower responsibilities when each can still be implemented and verified independently.

### Standard

- Give each independently verifiable responsibility its own ticket unless a concrete technical reason requires combining it with another. Explicitly justify every merge of distinct responsibilities. Shared feature membership and coordination overhead alone are insufficient.
- Separate shared foundations from their consumers.
- Separate backend services from frontend consumers when their contracts can be tested independently.
- Separate reusable components from feature-specific integration when they have independent acceptance criteria.
