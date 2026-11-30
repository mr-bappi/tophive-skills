# Architecture and module boundaries

Start with business capabilities and invariants rather than a folder diagram. Identify owners of state, rules, interfaces, external side effects and configuration. Prefer the current architecture or a modular monolith unless independently deployable services solve a demonstrated requirement. Do not impose microservices, event sourcing, CQRS, queues, monorepos or repository layers by habit.

- One canonical owner for each business rule and durable state; consumers call explicit interfaces instead of duplicating logic or mutating another module's storage.
- Separate domain behavior from transport adapters where the boundary has actual value. Avoid speculative extension points and wrappers that only forward calls.
- Keep dependency direction explicit; prevent cycles and narrow public exports. Use framework-native patterns and existing shared modules.
- Centralize shared configuration, constants and typed contracts; avoid global mutable state and duplicate version authorities.
- Evaluate dependencies for need, runtime compatibility, licensing, maintenance, security and operational cost. Reuse existing capabilities.
- Choose persistence and deployment from consistency, recovery, scale, security and team constraints. Measure before optimizing.

For consequential decisions record context, options, chosen contract, reasons, tradeoffs, rejected alternatives, compatibility and rollback. Approved decisions remain authoritative unless explicitly superseded. Trace consumers and migrate safely before retiring old architecture.

For greenfield work define product boundary, ownership, interfaces, invariants, identity, errors, configuration, observability, tests and recovery. Prove a working vertical slice before expanding. Do not create empty boilerplate or mistake scaffolding for a feature.

## Worked decision: adding a new order workflow

Illustrative: an existing modular application needs order approvals. First locate the order owner, current status transitions and authorization. Extend that owner with an approval transition and a narrow interface. Add a new service only if a measured independent scaling or isolation requirement justifies its operational cost. Reject a parallel approval database that can disagree with the order state. Record the decision, migration, unchanged callers and a negative test for an unauthorized transition. Do not assert this example matches the target repository.
