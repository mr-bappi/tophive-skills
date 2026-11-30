# Integration, adapters and style ownership

Preserve the target stack and existing build pipeline. Identify canonical token declarations, component sources, public exports and generated deliverables. Design-tool files and runtime packages may have separate representations but must have an explicit ownership and synchronization contract. No second independently editable token registry.

For an existing application use its CSS modules, scoped styles, utility system or native style conventions. Keep shared reset/tokens separate from component styles and page/domain styles. Avoid global component selectors, duplicate utility systems, cascade override chains and unscoped imports. Generated styles are reproducible artifacts; source remains owner-scoped. Use project-standard build/check rather than introducing a new tool for its own sake.

Choose framework adapters only for supported consumers. Share semantic contracts and token output; do not pretend one implementation automatically works across web, native, Figma or email. Verify actual installed versions, exports, peer dependencies and bundling behavior. Avoid coupling primitives to domain stores or network clients. Use narrow public entrypoints and documented composition. Do not require consumers to import internal paths.

When connecting a design tool, inspect actual authorized variables, component sets, variants, styles and publishing workflow. Map token/variant identities, record unsupported mappings, avoid destructive overwrite, verify round-trip results where relevant. A design file is not a deployed code library; a rendered code screenshot is not an editable design library. Do not claim sync without evidence or publish without authorization.
