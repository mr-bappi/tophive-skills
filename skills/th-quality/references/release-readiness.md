# Release readiness and recovery review

Determine the target release, exact artifact/revision, intended environment, approved scope and mandatory acceptance gates. Inspect build/test evidence, configuration, dependencies, migration compatibility, rollback or forward recovery, operational ownership and authorization. Local build success is not live acceptance.

Assess applicable source, runtime, accessibility, security, performance, data integrity, compatibility, migration and operational gates individually. Require verified backup/restore where data changes demand it. Check release identity, immutable artifacts, migration order, intermediate compatibility and recovery after partial failure. Do not infer tested restore from a dump file or valid checksum.

Classify readiness as READY FOR APPROVAL, BLOCKED or INSUFFICIENT EVIDENCE, with reasons. A mandatory missing check or critical unresolved issue prevents a positive readiness decision; distinguish missing evidence from an observed failure. Optional issues may be deferred only with documented risk, owner and acceptance. Never average away a blocker.

Verify actual deployment and live acceptance only if already authorized and available; no deployment, commit, release approval or production modification is granted by an audit. Report exact next actions, owners, stop conditions and retest criteria. Do not guarantee zero bugs or conflate Preview with stable quality.
