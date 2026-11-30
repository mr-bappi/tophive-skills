# Refactoring, migrations and retirement

Preserve contracts unless a breaking change is separately approved. Inventory consumers, state ownership, versioned artifacts, schema dependencies and operational constraints. Prove baseline behavior before edits. Avoid broad rewrites for naming or aesthetics.

For independently deployed consumers prefer compatible expand, migrate, verify, contract. Add compatible contracts first; backfill in bounded resumable batches, verify invariants/counts/checksums as appropriate and switch consumers. Remove the old path only after parity and retirement approval. Evaluate locks, transaction semantics and recovery on the actual database.

For identity migrations preserve users, roles, audit history, MFA and session behavior as agreed. Do not add a second durable identity authority. Define aliases, redirects and client upgrade behavior. Never rewrite immutable release artifacts.

Before destructive or production operations require explicit approval, verified backup and isolated restore, cutover sequence, rollback or forward recovery, and stop criteria. Some migrations become irreversible after new writes; say so and design recovery. A dump file is not a tested backup.

Before deleting dead code trace imports, dynamic discovery, configuration, docs and deployment consumers. Remove only verified obsolete items in scope after parity. Preserve unrelated edits, data and historical evidence. Test old and new consumers where compatibility is promised.

Report actual migration commands, source/target identity, invariants, failed steps, recovery evidence and permission limits. Fixtures do not prove production migration.
