# Evidence-based engineering acceptance

Choose checks from affected boundaries, not an arbitrary universal test count. Record baseline and final evidence. Run actual commands, inspect exit status and assertion meaning.

| Gate | Evidence when applicable |
| --- | --- |
| Source | Actual diff, ownership, callers, no unrelated changes |
| Static | Project lint, typecheck, schema or compile commands |
| Behavior | Unit/integration tests for expected and negative paths |
| Runtime | Actual app/API/browser/database/worker interaction |
| Security | Denial, tenant isolation, secret handling |
| Migration | Representative old state, migration, invariants, recovery |
| Compatibility | Existing consumers, aliases, data and release formats |
| Operational | Artifact identity, configuration, failure and recovery |

PASS requires an executed check satisfying its stated assertion. FAIL means an observed failure; distinguish baseline from introduced. NOT TESTED means unexecuted, unavailable or unrepresentative; state why. Not applicable requires a reason. Mock/simulation results remain labeled and are not provider or production proof. Inspect output for skipped assertions and wrong test selection.

For edits prove the requirement with regression evidence and adjacent tests. For security and concurrency test negative/conflict paths. For UI inspect runtime where available. For release ensure artifact matches tested source and intended environment.

Do not skip failing tests, weaken assertions, fabricate evidence or promote stale benchmarks. Missing mandatory evidence remains a blocker. Separate engineering readiness, external approval and live acceptance.
