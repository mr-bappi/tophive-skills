# Repository inspection and baseline

Start with read-only commands. Establish actual root, instruction hierarchy, branch, existing changes and available tools.

1. Inspect repository rules, approved decisions, README and deployment constraints. Reconcile stale documentation with source.
2. Read relevant manifests, lockfiles, runtime requirements, test configuration, entrypoints and dependency graph. Verify uncertain APIs against installed versions and authoritative docs.
3. Trace requested behavior from entrypoint through owning modules, persistence and side effects. Find existing helpers, tests, authorization, migrations and configuration. Distinguish generated from editable source.
4. Record baseline behavior, relevant failures and limitations. Preserve tracked/untracked edits and data; use disposable fixtures for risky experiments.
5. Determine affected surface and invariant tests. Reproduce defects before modifying when possible.

Evidence ledger: path/symbol, observed behavior, expected behavior, source of requirement, affected callers, confidence, check to run. Label observation, hypothesis and proposed decision separately. Never log secrets or personal records.

If source is inaccessible, provide a conditional plan and explicitly state inspection did not occur. Do not infer architecture from a screenshot, brand or unverified prior claim.
