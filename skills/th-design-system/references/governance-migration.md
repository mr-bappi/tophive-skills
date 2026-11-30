# Governance, adoption and versioning

Assign ownership for tokens, component APIs, accessibility contracts, release review and consumer support. Keep decisions in the existing project documentation. Distinguish stable public contracts from internal implementation and experimental proposals.

Inventory consumers and measure actual adoption gaps before large migrations. Start with representative components or a bounded surface, compare baseline behavior and computed styles, implement compatibility, migrate incrementally, verify consumers and only then retire obsolete paths with authorization. Do not replace working UI wholesale for naming consistency. Keep temporary aliases explicit with removal criteria; no permanent parallel libraries.

Classify token/API changes by consumer impact: additive compatible change, bug fix, or breaking change. Use project versioning rules and a release note describing affected contracts. Preserve artifact identity and prior releases. For breaking changes document replacement, migration steps, old/new behavior, tests and rollback or forward recovery. Never silently mutate previously published package bytes.

Accept contributions when a repeated need, consistent behavior and consumer evidence justify a shared primitive. Avoid standardizing a one-off visual treatment. Review accessibility, variants, themes, tests, performance and docs together. Deprecate with consumer inventory and agreed timeline rather than deleting unused-looking code on sight.

Separate local engineering, release approval and production adoption. Commit, publish, design-tool library update and deployment require explicit authorization. Preserve unrelated work and verified approved design decisions.
