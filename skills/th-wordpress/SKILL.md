---
name: th-wordpress
description: "Plan, implement, debug and review production WordPress plugins, themes and WooCommerce extensions. Covers hooks and lifecycle, PHP/JS architecture, Gutenberg, admin and REST APIs, security, persistence, WooCommerce HPOS and Checkout Blocks, compatibility, free/pro packaging and distribution. Verify installed versions and actual platform contracts; preserve existing data and architecture."
---

# WordPress Product Engineering

Build maintainable WordPress products using supported platform contracts instead of parallel frameworks or core modifications. This skill provides engineering guidance, not WordPress admin access, credentials, licenses, marketplace approval or deployment permissions.

## Inspect and route

Load references/project-inspection.md first. Choose PLUGIN, THEME, BLOCK, COMMERCE, DEBUG, REVIEW or RELEASE based on the deliverable. Inspect the actual repository, installed WordPress/PHP/WooCommerce versions, dependencies, supported versions, hooks, data ownership and existing changes. Review and planning remain read-only unless implementation is authorized. Never invent installed APIs, provider settings or runtime results.

## Select applicable contracts

| Work | Reference |
| --- | --- |
| Plugin bootstrap, hooks, lifecycle and boundaries | references/plugin-architecture.md |
| Classic/block themes and template compatibility | references/theme-engineering.md |
| Gutenberg and editor/frontend parity | references/block-engineering.md |
| Admin, AJAX, REST and permissions | references/admin-rest-security.md |
| Storage, schema upgrades and multisite | references/data-lifecycle.md |
| WooCommerce products, cart, checkout, orders and HPOS | references/woocommerce-engineering.md |
| Assets, localization and performance | references/assets-performance.md |
| Free/pro, updates, licensing and distribution | references/distribution-release.md |
| Tests, compatibility and acceptance | references/verification-gates.md |

Use references/official-sources.md to verify version-dependent APIs and distribution rules against authoritative sources and the installed code. Load only applicable modules. All implementation work applies verification-gates. Do not require any other installed skill.

## Implementation contract

1. Trace the current behavior and owning module. Preserve established public hooks, identifiers, settings, templates, translations and data unless a breaking change is approved.
2. Choose the smallest supported WordPress extension mechanism. Do not edit core, WooCommerce or unrelated plugins. Avoid duplicate authentication, checkout, update or settings systems.
3. Validate inputs, authorize each sensitive action on the server, escape output and scope assets. Nonces are not authorization. Use supported WordPress/WooCommerce data APIs.
4. Implement the real end-to-end feature with meaningful failure, empty and recovery states. Do not fake paid integration, entitlement, payment or order success. Keep provider-specific behavior conditional on verified contracts.
5. Test fresh install, upgrade, existing data, relevant role denial, editor/frontend parity and representative supported versions. Check actual WooCommerce storage and checkout modes where claimed. Do not claim compatibility from static declarations.
6. Review the exact diff, artifact and test results. Do not automatically commit, push, publish, deploy, activate production plugins, change live store settings or destroy customer data.

Report actual paths, version matrix, commands, PASS / FAIL / NOT TESTED, baseline issues, known limits and release blockers. A PHP lint, mock or generated ZIP is not runtime acceptance. Use visual or engineering specialists optionally; preserve approved design and product scope.
