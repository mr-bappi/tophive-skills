# WordPress project inspection

Identify requested product type and existing architecture. Read project instructions, actual plugin/theme entrypoints, composer/package manifests and locks, build pipeline, public hooks, option keys, schema versions, plugin dependencies and current working changes. Record installed and minimum supported PHP, WordPress and WooCommerce versions; do not assume latest versions are installed.

Trace relevant request path: bootstrap, hook or block registration, permission boundary, business logic, persistence and rendering. Inspect active theme, relevant extensions, editor mode, WooCommerce order storage and checkout mode where available. Distinguish classic template, block template, editor and frontend contexts. Do not infer active configuration from source alone.

Identify baseline tests, warnings, compatibility declarations and actual product data invariants. Use disposable sites or isolated fixtures for activation, upgrades, orders, migrations and destructive tests. Never use live credentials or customer records in test fixtures or logs.

Route planning and review read-only; authorized fixes or builds should implement the scoped feature. If access is missing, provide conditional recommendations and state unverified versions or behavior. New architecture, public contract changes, data deletion, production activation and release require explicit approval.
