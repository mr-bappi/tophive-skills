# API, event and integration contracts

Define operation, actor, input schema, authorization, output, errors, side effects, version compatibility and invariants. Validate input at the receiving boundary; allowlist writable fields. Never expose internal exceptions or secrets.

For lists define filtering, sorting, stable pagination and limits. Bound inputs and expensive operations. For mutations identify transaction boundaries and idempotency scope. Bind idempotency keys to actor/tenant, operation and payload; reject conflicting reuse. Store durable results where needed. Do not promise exactly-once delivery across independent systems. Use an outbox only when durable cross-boundary delivery is needed.

For webhooks verify provider signatures against the correct raw payload, timestamp/replay policy where supported, deduplicate events and acknowledge after required durable acceptance. Do not trust client payment status or event ordering. Verify actual provider documentation.

Define timeout budgets, bounded retry with backoff/jitter, cancellation and permanent failure handling. Do not blindly retry non-idempotent operations. Keep secrets out of logs, URLs and client bundles. Document event schema evolution, ordering, replay and ownership.

Test valid and invalid inputs, authentication/ownership denial, compatibility, duplicate/reordered events, timeout/retry and partial failure. Sandbox and production evidence remain distinct from mocked tests.
