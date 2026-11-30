# Assets, localization and performance

Register/enqueue scripts and styles via supported WordPress APIs using correct dependencies, versions and context. Scope plugin admin assets to owned screens and frontend assets to actual feature usage. Preserve editor/frontend separation and generated dependency metadata. Avoid loading duplicate frameworks, global CSS resets, hardcoded content paths or unbounded inline scripts.

Use established translation domains and WordPress internationalization APIs for PHP and JavaScript; handle pluralization, translator context, escaping, RTL, locale-aware dates and currency. Do not concatenate translatable fragments that prevent grammatical translation. Verify actual translation catalogs and UI with long strings; do not claim localization merely because translation functions exist.

Trace slow queries, repeated hooks, option autoloading, asset weight, cron work, external requests and cache ownership. Bound pagination, batch jobs and retries; avoid synchronous remote calls in critical rendering when not required. Use supported scheduling systems and clear owned jobs at appropriate lifecycle events. Respect cache invalidation and tenant/site scope.

Measure representative runtime and network behavior before optimization. Verify actual bundle paths, dependencies, console errors, accessibility and page impact. Never suppress warnings globally or disable unrelated plugins on production to obtain a clean test.
