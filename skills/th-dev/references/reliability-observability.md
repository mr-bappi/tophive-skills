# Reliability, errors and operational evidence

Specify expected failure behavior at boundaries. Distinguish validation, denial, conflict, transient dependency failure and internal fault. Follow the established error contract. Never turn errors into fabricated success.

Use structured logs with correlation identifiers and safe low-cardinality fields. Avoid secrets, session tokens, raw sensitive payloads and personal records. Define metrics and alerts from user-visible symptoms, latency, errors, backlog and saturation where relevant. Health/readiness reflects dependencies needed to serve traffic; distinguish liveness.

For background work define durable state, idempotency, bounded retries, cancellation and recovery. Bound queues, memory, timeout and concurrency. Avoid retry amplification and duplicate effects. Add dead-letter/reconciliation only when justified.

For caches define key ownership, tenant scope, freshness, invalidation and degraded behavior. Stale UI/auth hints must not grant access. Verify first load and reload for user-facing changes.

Measure performance with representative workload, environment and baseline. Use profiling, query plans and critical paths before tuning. Record actual measurements and conditions; do not claim improvement from complexity alone. Distinguish mock, sandbox and production evidence.

Operational readiness includes configuration validation, dependency failure behavior, restore and recovery, and safe diagnostics proportional to the feature. Report unavailable environments honestly.
