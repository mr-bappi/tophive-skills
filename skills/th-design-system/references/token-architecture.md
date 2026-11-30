# Token architecture and ownership

Choose one editable token authority for each system. Existing CSS custom properties, typed theme objects or structured token files can be valid; do not introduce another parallel registry. Generated CSS, native constants and design-tool exports are projections, not independently edited authorities.

Use layers where they earn their cost: primitive values (palette, space, type, radii), semantic roles (surface, text, border, focus, feedback), and component-specific roles only when a component needs an independent contract. Components consume semantic roles; primitive names are not generally public component APIs. Do not force one naming grammar or invent values from screenshots. Example role: color.text.primary; map it to the existing platform naming.

Define value type, unit, role, intended context, alias/reference, supported modes and ownership. Validate duplicates, unresolved references, cycles, incompatible types, invalid values, missing required mode keys and contrast pairs. Composite tokens require explicit platform conversion and precision. If exchanging a standardized token format, verify the supported specification and tools; never assume format compatibility.

Centralize spacing, typography, color, motion, elevation and density only when genuinely shared. Allow documented local values for unique art direction, not recurring hardcoded overrides. Keep the token set discoverable; avoid generating hundreds of unused roles or alias chains without meaning.

Use deterministic generation/check when outputs are generated, with stable naming and explicit output ownership. Test resolved values in every supported mode, CSS/native output parity where applicable, and representative computed styles. A token rename is a contract change; preserve aliases or migrate consumers before retirement.

## Worked token decision

Illustrative: two existing button variants use the same foreground role. Keep one semantic foreground token consumed by both; introduce a component-specific override only if their supported states require independent values. Test the resolved light/dark values, focus contrast and actual consumer computed styles. A token name change requires an alias or a consumer migration, not duplicate independently editable values.
