# Block and editor engineering

Inspect the actual block registration, metadata, build toolchain and supported WordPress versions. Prefer existing block.json-based registration and generated dependency metadata where supported. Define attributes, defaults, serialization, transforms, editor controls and render ownership. Avoid duplicated settings and unstable identifiers.

Choose static save markup when persisted markup is the contract and dynamic server rendering when current server data determines output. Preserve existing saved block content: changing save markup or attribute schema may require deprecations and migrations. Test old posts, newly inserted blocks, edit/save/reopen, nested blocks and frontend rendering; do not silence block validation errors by replacing user content.

Use supported editor APIs and data stores, accessible controls and scoped editor/frontend styles. Load editor-only dependencies only in the appropriate context. Avoid private experimental APIs without an explicit version constraint and compatibility plan. Verify server-rendered attributes and permissions independently of editor controls.

For patterns, template parts and Site Editor interactions, preserve user customizations and document what is editable. For WooCommerce blocks use its supported extension APIs, not DOM scraping or classic-only checkout hooks. Actual editor and frontend behavior is required for parity claims.
