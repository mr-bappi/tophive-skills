# Admin, AJAX, REST and WordPress security

Use the existing WordPress user/session authority and the narrowest appropriate capability. Check current_user_can with object context where required; menu visibility or a nonce is not authorization. Verify CSRF nonces for the appropriate action and transport, including AJAX and cookie-authenticated REST. Do not treat WordPress nonces as single-use replay protection or authentication.

Register REST routes with a namespaced version, explicit methods, argument validation/sanitization and a permission_callback appropriate to the resource. Public routes must be intentionally public and expose no unauthorized data. Validate allowlisted fields before processing. For admin forms use the established settings or action handlers; check permissions again on mutation. AJAX endpoints must not expose a privileged operation through an unauthenticated handler.

Apply context-specific sanitization and validation; escape late for HTML, attributes and URLs, and allowlist permitted markup. Use prepared database queries for untrusted values, safe file/path handling and verified remote-request destinations. Do not log secrets, payment data or customer records. Verify signed webhooks and idempotency using the provider's actual contract.

Test unauthenticated, wrong-capability, wrong-object, invalid nonce, malformed input and success paths. Preserve existing MFA, session and privacy controls. Never bypass permission checks to debug a failed request.

## Worked permission decision

For a merchant-only settings mutation, derive the actor from the authenticated session and use the capability required by the existing product. Check the target object and validate the allowlisted payload server-side. Exercise valid nonce with insufficient capability (deny), authorized actor with invalid cookie-authenticated nonce (deny), malformed input (deny) and valid authorized mutation (persist once). Do not replace a permission callback with a public route to fix an error.
