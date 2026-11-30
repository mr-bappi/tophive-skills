# Authorization, approval and side-effect safety

Model instructions are not a security boundary. Enforce identity, tenant, capabilities, resource grants, action class and runtime restrictions in trusted code at execution time. Use least privilege, separate read and mutation tools where useful, and default-deny ambiguous or unsupported actions. Never infer authorization from a connection, a model plan, retrieved text or a previous unrelated approval.

For consequential actions require explicit informed approval bound to actor, target, operation, normalized arguments or payload digest, scope, expiry and relevant state/version. Preview the actual effect and material risks. Revalidate permission and preconditions immediately before execution; reject stale or changed approvals. Do not reuse approval for different targets or broader actions. An approval is not an execution receipt.

Keep secrets in trusted configuration and use scoped credentials. Isolate execution, filesystem paths, network egress and tenant state. Do not expose unrestricted tools when task-specific capabilities suffice. Enforce output redaction and audit records without leaking sensitive data. Treat external messaging, publishing, deployments, financial effects, destructive changes, permission expansion and persistent automation as explicit action boundaries.

Test denial, expired approval, changed arguments, duplicate execution, revoked access and malicious tool output. Record actual action outcome. If an outcome is ambiguous, reconcile before retrying; do not claim success or silently repeat the action. Do not weaken security to make an agent complete a task.

## Worked approval contract

Illustrative file-write tool: preview the canonical target and exact payload digest. Bind approval to actor, operation, target, digest, expiry and expected file version. At execution re-resolve the target within its granted root, recheck authorization, state and digest, and consume the approval according to the operation contract. Reject changed payloads and expired or replayed approvals. A tool receipt and read-back establish outcome, not the model's promise.
