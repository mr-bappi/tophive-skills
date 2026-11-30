# Source, dependency and artifact integrity

Trace requested behavior through actual entry points, owners, contracts and dependencies. Review duplicated authorities, unreachable or stale paths, unsafe configuration, generated/editable boundary, hidden fallback behavior and compatibility. Do not classify unused-looking code as dead without examining dynamic consumers, build entrypoints and deployment configuration.

Inspect package manifests, lockfiles, supported runtime and relevant dependency advisories with version-matched evidence. Distinguish known vulnerability presence, actual affected version and reachable risk. Do not infer exploitation from a scanner finding alone. Verify license and distribution constraints only when authoritative evidence exists.

Run authorized static checks, build and relevant tests using existing project commands. Inspect skipped tests, warnings, assertions and output, not exit status alone. Check artifact inventory, hashes, source parity, public/private boundaries and environment configuration where applicable. No generated artifact should silently replace the canonical source.

Report exact path/symbol and affected invariant for each finding; distinguish baseline and introduced issues. Do not install, upgrade or remove dependencies, rewrite code or delete files as part of a read-only audit. A source review cannot establish runtime behavior, production permissions or complete security.
