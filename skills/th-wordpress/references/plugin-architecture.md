# Plugin architecture and lifecycle

Keep a small canonical plugin entrypoint with accurate metadata and a predictable bootstrap. Reuse existing namespaces, unique prefixes, autoloading and dependency ownership. Avoid global symbol collisions, duplicate singleton systems and expensive work on every request. Register hooks at the appropriate lifecycle stage; verify actual hook arguments, priorities and supported version. Prefer actions for side effects and filters for returned values.

Separate integration adapters from feature logic and storage when useful. Avoid a universal framework for small plugins. Use existing extension points rather than modifying WordPress core, WooCommerce or another plugin. Guard direct file execution where relevant; keep public hooks and documented APIs compatible.

Validate dependency availability and supported versions before invoking them. Missing optional integrations should fail gracefully without fatal errors or forced activation of another plugin. Register activation/deactivation hooks from the correct entrypoint; activation prepares necessary defaults/schema, deactivation stops owned scheduled work, uninstall follows documented retention policy. Do not delete merchant data on deactivation.

Handle upgrades explicitly; activation is not a substitute for versioned upgrade logic. Ensure migrations and registration are idempotent, scope rewrite flushes to relevant lifecycle events, and handle multisite activation deliberately. Verify clean activation, reactivation, deactivation, missing dependency and upgrade from representative previous versions.
