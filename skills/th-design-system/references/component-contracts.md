# Component contracts, composition and variants

Start with user operation and semantics, not a screenshot. Identify reusable primitive, composed pattern and domain feature. Keep domain-specific business rules outside generic primitives. Reuse existing accessible implementations and established package APIs before creating new components.

Define a contract: purpose, anatomy, element/role, slots, supported variants and sizes, controlled/uncontrolled behavior where meaningful, event payloads, value ownership, loading/error/empty states, focus behavior, disabled vs read-only, theme/density and responsive constraints. Prefer composition and a small coherent variant matrix to dozens of booleans. Explicitly reject unsupported combinations; do not create separate copies for color or size.

State matrix is task-specific: default, hover, active, focus-visible, disabled, loading, selected, expanded, invalid, empty, pending and error as applicable. Distinguish transient UI state from application/server state. Do not simulate successful persistence in a primitive. Stable IDs, labels, accessible names and predictable event behavior are part of the public contract.

Implement with existing framework conventions, scoped styles, semantic tokens and narrow public exports. Avoid global resets from component packages, unrelated style side effects and untracked imperative DOM manipulation. Support content growth, long labels, zoom, touch and keyboard. Use native elements first where they meet the contract.

Test actual supported combinations and consumers rather than every theoretical Cartesian product. Include callbacks, keyboard behavior, focus return, invalid inputs, teardown, responsive overflow and theme transitions. Preserve consumer API and visuals for compatible revisions.

## Worked component contract

For an existing dialog primitive, define controlled open state, close-request event, initial focus, Escape behavior, focus containment and return to the trigger. Keep destructive confirmation and actual deletion in the feature owner. Test keyboard open/close, denied dismissal while pending if required, long content, focus return and failed submission. Do not force this API on an established compatible primitive.
