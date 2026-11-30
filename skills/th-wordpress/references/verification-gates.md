# WordPress verification and handoff

Choose checks from actual changed boundaries and supported version matrix. Record installed PHP, WordPress, WooCommerce, theme, relevant plugins, storage/checkout modes and test environment. Do not invent installed versions or use unsupported dependencies.

| Gate | Evidence when applicable |
| --- | --- |
| Source | Actual diff, public contracts, ownership and no core modifications |
| Static | PHP lint, project coding standards, JS build/type checks, dependency review |
| Lifecycle | Fresh install, activation, upgrade, deactivation and data preservation |
| Security | Capability/object denial, CSRF, input/output and unauthorized access |
| Editor/theme | Save/reopen, old content, template compatibility and frontend parity |
| Commerce | Cart/checkout, HPOS and legacy modes, order/totals and sandbox failure/retry |
| Distribution | Exact ZIP contents, metadata, source parity, upgrade and channel requirements |

Run real commands and inspect assertions; a zero exit code with skipped tests is not a complete pass. Use actual disposable WordPress runtime where possible. Mocked PHP unit tests do not prove hooks, admin, Gutenberg, WooCommerce or live provider behavior. No live mutation or production activation for testing without authorization.

Use PASS only for executed satisfied assertions, FAIL for observed failure, NOT TESTED for unavailable or unrepresentative evidence, N/A with reason. Report paths, version matrix, commands, results, limitations and release blockers. Do not claim WP.org acceptance, full compatibility, security or production completion without actual evidence.
