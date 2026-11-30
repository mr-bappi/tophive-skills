# Documentation, stories and consumer contracts

Document the actual supported public API, not a fictional catalog. For each reusable component provide purpose, when to use and avoid, anatomy, props/slots/events, defaults, variants, state matrix, accessibility and theme behavior, composition and known limits. Show realistic examples using the existing framework and tokens; avoid demo-only behavior that looks like a real backend.

Use the existing documentation system, component explorer or focused runnable specimens. Storybook or another explorer is optional and must be justified by consumer needs and supported stack. Keep examples executable or clearly marked pseudocode. Derive tables from actual metadata/types where practical; do not manually maintain conflicting copies.

Represent default, meaningful variants, error/loading/disabled, long content, keyboard/focus and theme combinations. Show permitted composition and anti-patterns. Document package imports and upgrade paths; include a representative actual consumer. Document token roles and supported modes without exposing private configuration.

Review documentation against source and built behavior. Add component examples as regression fixtures when useful. No fake screenshots, unsupported APIs or undocumented breaking changes. An empty story file, placeholder component and static preview are not accepted implementations.
