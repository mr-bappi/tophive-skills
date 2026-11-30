# Persistence, upgrades and multisite

Use the appropriate WordPress data API for the existing owner: options/settings, metadata, posts/taxonomies, or an explicit custom table when justified by access patterns and invariants. Avoid storing large or rarely needed datasets in autoloaded options; measure actual behavior. Treat transients and object cache as disposable, not durable authority.

For custom tables use the correct site/network scope, WordPress-provided table prefixes, compatible charset/collation and prepared queries. Verify schema creation and migrations against the installed database and supported WordPress APIs; dbDelta is not a universal migration or rollback engine. Use a separate schema version where useful. Preserve identifiers, relationships, defaults and customer data.

Plan upgrades as idempotent, bounded and recoverable; handle partial failures and concurrent requests. Distinguish network activation from site activation, new-site provisioning and site-specific settings. Never assume a single-site migration covers multisite. Test representative previous versions, fresh install, upgrade, repeat execution, failure and recovery.

Deactivation stops owned runtime tasks but retains durable user data. Uninstall honors documented retention and explicit authorization where destructive. For production migrations require verified backup, isolated restore, owner approval and rollback/forward recovery. A successful local fixture does not prove a live migration.
