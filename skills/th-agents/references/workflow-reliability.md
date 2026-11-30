# Durable workflow and reconciliation

Use the existing job or workflow engine where it meets the requirement. Persist task identity, actor, authorized scope, current state, input/output references and side-effect receipts at explicit boundaries. Do not mistake conversation history for durable execution state. Define legal transitions, terminal states, cancellation, timeout and recovery.

Bound steps, elapsed time, tokens, cost, concurrency and delegation depth. A budget exhaustion or denied tool is a truthful terminal or recoverable state, not permission to improvise. Separate pure model calls from effects; use idempotency keys scoped to actor, operation and payload, durable deduplication and reconciliation where required. Do not assume exactly-once effects across independent systems.

Retry transient failures only under the actual provider and operation contract, with bounded backoff and jitter. For timeout after a possible write, query authoritative status or reconcile before repeating. Preserve partial successes and expose uncertain outcomes. Do not resume expired or changed approvals blindly after restart.

For scheduled or persistent automation define explicit owner, trigger, timezone, permissions, run limits, revocation and cancellation. Confirm the scheduler exists and accepted the configuration before claiming an automation is active. Do not promise background progress from a synchronous interaction.

Exercise crash/restart, duplicate delivery, partial failure, cancellation, expired authorization, exhausted budget and dependency unavailability using disposable fixtures. Document operational recovery and what cannot be safely retried.

## Worked uncertain outcome

A tool times out after submitting an external mutation. Record outcome-unknown and preserve its correlation/idempotency key. Query the authoritative provider status if supported; retry only when the contract makes it safe. If status cannot be established, escalate without claiming success or repeating a potentially completed effect. Verify restart, duplicate delivery, cancellation and reconciliation with an isolated fixture.
