# Decomposition rules

Default to hybrid feature-based decomposition. Group work by user-facing or operational behavior, identify reusable foundations, subdivide by operation where useful, and order by hard prerequisites. Honor a requested strategy. Alternatives include horizontal, vertical, feature, operation, component, scenario, business rule, risk-driven, milestone and custom decomposition. Choose based on the source and explain the choice.

Choose granularity independently of strategy.

- **Coarse** groups related responsibilities into a cohesive work package with a common acceptance outcome. Split the package if it contains unrelated objectives or distinct mechanisms with separate risks or verification.
- **Standard** (default) gives each ticket one focused engineering outcome with a standalone verification contract. Apply the rules below.
- **Fine** isolates narrower responsibilities when each can still be planned, implemented, tested, reviewed and accepted independently. Keep prerequisites and work that is only useful together in the same ticket.

## Standard granularity

- Prefer independently verifiable engineering deliverables over complete end-to-end features.
- Separate frontend and backend responsibilities when they have independently testable contracts.
- Separate persistence, business logic, UI, and integration when they represent substantial independent work.
- Extract complex state management, concurrency, recovery, and synchronization mechanisms into dedicated tickets.
- Merge only when separation provides no meaningful implementation, verification, or parallelization benefit.
- Prefer splitting when the boundary is uncertain and each proposed ticket has an independently verifiable deliverable.
- A feature may span multiple tickets.

## Boundaries

- Give each ticket one cohesive objective and an independently verifiable deliverable. Split distinct responsibilities that admit independent implementation, testing, review and acceptance, even inside the same feature or component.
- Weigh the benefits of a split against the dependencies, duplicated work and coordination it would add. Include consumer-specific setup, configuration and scaffolding with the consumer.
- Extract a foundation when multiple tickets need a reusable capability with its own acceptance contract. Use independent responsibilities and verification to identify meaningful boundaries across technology layers.
- Separate complex mechanisms with distinct failure modes, ownership or verification. Give integration its own ticket only when integration is independently valuable.
- A hard prerequisite supplies a capability or decision required to deliver or accept the dependent ticket. Record implementation preferences as advisory ordering and potential overlapping edits as symmetric conflicts. Give reasons for advisory and conflict relationships. Review shared components, architectural boundaries and integration risks. Keep independent work eligible. Ticket count follows from the boundaries.

## Mandatory review before validation

Check every source requirement against the tickets and trace each ticket back to its source. Split oversized tickets, merge unnecessarily small ones, remove overlaps, fill coverage gaps and remove unnecessary dependencies. Check for cycles, implicit decisions, risks and unresolved requirements. Verify that each ticket can be planned and accepted independently with its declared prerequisites. Surface material open decisions to the user.
