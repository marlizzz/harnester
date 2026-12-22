# Decomposition rules

Honor the user's strategy and granularity choices. Default to hybrid feature-based decomposition and Standard granularity. Use features or operational behaviors to group related work after identifying responsibilities. Choose granularity independently of strategy and explain both choices.

## Algorithm

1. **Extract requirements and constraints.** Break authoritative sources into individually traceable requirements and architectural constraints. Capture precise source anchors, shared requirements and constraints, scope boundaries, risks and open decisions. Treat existing implementation plans as authoritative requirements only when explicitly authorized by the user. Leave missing specifications to their owners. Follow the project constraint review below before drafting tickets. Present the approach and rationale and obtain agreement when significant product or architecture decisions remain.
2. **Identify responsibilities.** Map each requirement to distinct engineering work before drafting tickets. Identify backend services, frontend consumers, shared foundations, reusable components and feature-specific integration where applicable. Evaluate complex state management, persistence, concurrency, retry, recovery and synchronization as distinct responsibilities.
3. **Identify contracts.** Specify each responsibility's observable deliverable and what it needs for independent implementation and verification. Identify a single owner or existing authoritative definition for each shared domain model, application port, interface and architectural contract. Use that definition across parallel tickets.
4. **Construct tickets.** Apply the granularity rules below. Give each ticket a cohesive objective and a verifiable deliverable. Include consumer-specific setup, configuration and scaffolding with the consumer. Create a contract-definition ticket only when doing so enables independent implementation or verification. Assign each independently developed component a ticket that connects and verifies its real consumers or providers, including components developed with test doubles. Put wiring, composition and real-component checks in that ticket's scope and acceptance criteria. Use a dedicated integration ticket only for substantial, independently verifiable work. Reserve final release acceptance for checking assembled functionality. Assign required wiring and contract reconciliation to earlier work. Let ticket count follow the work.
5. **Build the dependency graph.** Review shared contract ownership before drawing edges. Declare every hard prerequisite needed for implementation or acceptance. Distinguish contract edges to the ticket establishing a shared definition, implementation edges to required concrete capabilities, and integration edges from the real components to the ticket responsible for connecting and verifying them. An established contract can let a consumer proceed before its concrete provider is ready. Test doubles, mocks and fixtures leave any prerequisite required by the ticket's acceptance criteria in force. Record same-file edit conflicts separately from hard edges. Give reasons for advisory sequencing and symmetric conflicts, and place integration in the earliest wave its prerequisites allow.
6. **Review boundaries, dependencies and integration before validation.** Apply the checklist below and resolve its findings before validating the candidate.

## Project constraint review

- Extract project-wide architectural decisions, technology constraints, dependency rules and engineering conventions from the supplied specifications. Classify each with its source anchor and approval status. Distinguish approved requirements from alternatives, recommendations and undecided design choices. Keep ticket- and backlog-specific requirements at their existing scope.
- Read the target root's `AGENTS.md` and compare the extracted constraints with its current instructions. Reuse rules already covered. Identify missing rules and contradictions, including clauses that would need replacement. Present the exact proposed wording or diff, source and reason for each change, and ask for explicit approval of the edits and any conflict resolution. A source may establish a requirement without authorizing the file edit. A proposed design becomes binding only through explicit approval of that decision.
- Apply only the approved edits to the target file, creating it only if needed and approved. Re-read the file before writing. Preserve unrelated instructions and concurrent edits. If changes affect the reviewed proposal, present the revised edits for fresh approval. Verify the resulting diff before drafting tickets. Skip the edit gate when there are no changes to propose.
- Leave declined or deferred proposals unrecorded as rules. If the user declines to persist an approved requirement that is compatible with current instructions, retain it in the backlog at its approved scope. Surface unresolved conflicts and stop before drafting dependent work that requires a decision.

## Pre-validation review

- Check ticket scope and proposed responsibilities against the current project instructions. When project-wide rules apply, reference `AGENTS.md` and its relevant sections in the existing shared `engineering_instructions`. Keep that reference in place of repeating the rule across tickets.
- Inspect every ticket for multiple independently verifiable responsibilities. In Standard granularity, split each such ticket or record a concrete technical justification for retaining it. Check traceability in both directions, remove overlaps and fill scope gaps.
- Check the acceptance criteria against the [ticket contract](ticket-contract.md) before validation. Confirm an independent planner can derive verification from the approved outcomes and that any limits to automated verification are explained.
- Check for conflicting ownership of shared models, contracts, interfaces and infrastructure. Find missing or unnecessary contract, implementation and integration edges, check for cycles, and verify that each ticket can be implemented and accepted with its declared prerequisites.
- Find components verified only with test doubles, unassigned wiring or composition, and late waves carrying deferred integration work. Confirm every real connection has an owner and an acceptance check. Move integration earlier wherever prerequisites allow without blocking independent development. Surface material risks and unresolved decisions.

## Granularity

- **Coarse.** Group related responsibilities around a common acceptance outcome. Split unrelated objectives or mechanisms with distinct risks or verification needs.
- **Fine.** Isolate narrower responsibilities when each can still be implemented and verified independently.

### Standard

- Give each independently verifiable responsibility its own ticket unless a concrete technical reason requires combining it with another. Explicitly justify every merge of distinct responsibilities. Shared feature membership and coordination overhead alone are insufficient.
- Separate shared foundations from their consumers.
- Separate backend services from frontend consumers when their contracts can be tested independently.
- Separate reusable components from feature-specific integration when they have independent acceptance criteria.
