# Data, persistence and tenancy

Map authoritative entities, lifecycle, invariants and access patterns. Use the existing supported database unless a justified change is approved.

Enforce invariants with suitable primary/foreign keys, uniqueness, checks, transactional logic and isolation. Parameterize queries or use verified ORM bindings. Define nullability, units, time zones and precision. Represent money with exact decimals or integer minor units under the domain contract, not binary floats.

Derive tenant and actor from verified server context, scope queries and writes, and include tenancy in relevant uniqueness and relationships. For row-level policies test actual runtime roles and cross-tenant denials. UI filtering is not isolation.

For concurrency identify lost updates, duplicate spending, oversell, stale reads and retry hazards. Select transactions, optimistic concurrency or locking based on the invariant; measure contention. Avoid external calls inside long transactions where possible and design durable reconciliation.

Use real access patterns and query plans for indexes. Define retention, backups, restore tests, migration and recovery. For immutable ledgers use compensating entries instead of rewriting history; follow verified domain rules and never enable real posting from fixtures.

Offline sync and multi-writer systems require explicit ownership, conflict and replay policies. Test constraints, rollback, concurrency, tenant denial, precision and migrations with representative old data. In-memory mocks do not establish database guarantees.
