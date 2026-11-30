# Agent verification, release and handoff

Choose gates from actual affected contracts and risk. Record exact source revision, model/provider configuration, tool schema, evaluation fixtures and artifact identity.

| Gate | Evidence when applicable |
| --- | --- |
| Source | Actual diff, existing contracts, state and policy ownership |
| Tool | Input/output validation, real receipts, timeout and errors |
| Authority | Denied action, scope, tenant, approval expiry and revocation |
| Context | Grounding, provenance, stale data, injection and isolation |
| Workflow | Restart, cancellation, retry, deduplication and reconciliation |
| Model | Real task output, independent rubric, repeated and adversarial cases |
| Operations | Actual budget, latency, safe logs and recovery |
| Release | Artifact identity, configuration, migration, rollback and approval |

Run actual checks and inspect the meaning of assertions. Use PASS only for executed satisfied checks, FAIL for observed failure, NOT TESTED for missing or unrepresentative evidence, N/A with reason. Mocked calls do not prove a model or external tool integration. A connected service does not prove authorized execution. A schema test does not prove task correctness.

Before release verify policy and credential configuration, deployment target, compatibility and recovery. Preserve approved artifacts and existing durable state. Critical safety failure or missing mandatory evidence blocks readiness. Commit, push, deployment, live integration, external effects and persistent automation require explicit applicable approval. Report exact commands, outcomes, assumptions, risks and next steps; do not claim live acceptance without observing it.
