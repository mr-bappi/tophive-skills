# Release safety and engineering handoff

Local success is not production success. Identify artifact, tested source revision/fingerprint, target, configuration, migration order, compatibility, approval and recovery. Keep immutable versions and checksums. Generated artifacts are not editable source.

Commit, push, deploy and destructive changes require separate authorization unless explicitly granted together. Do not stage unrelated changes or bypass hooks/protection. Do not install clients globally without authorization.

Before production/data change verify backup and isolated restore where applicable, preconditions, target and permissions, stop criteria and rollback/forward recovery. Preserve last known good. For multiple destinations define ordering, compatible intermediate state and partial-failure recovery. After authorized deployment verify actual live route/API, version, artifact identity and security behavior. CI submission or upload is not live acceptance.

Handoff: scope, actual paths, decisions and assumptions, commands and results, unresolved risks, production/commit status and exact next action. Record decisions in existing project documentation when authorized. Do not invent metrics, placeholder implementations or parallel policies.

Planning and review do not authorize mutation. Failed engineering gates stop release. Missing access or evidence must be disclosed with the verified portion preserved.
