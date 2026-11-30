# Authentication, authorization and trust boundaries

Identify assets, actor, trust boundary, threat, impact and current controls. Treat requests, files, events, identifiers and rendered values as untrusted.

- Reuse approved identity/session authority. No parallel authentication, hardcoded admin credentials, temporary bypass or client-only access control.
- Enforce least privilege server-side for each operation and resource. Test unauthenticated, unauthorized, wrong-tenant and wrong-owner access. UI visibility is not permission.
- Use established password hashing, token/session verification, expiry/revocation, safe cookies and CSRF protections appropriate to transport. Verify OAuth/OIDC issuer, audience, state, nonce and PKCE as applicable. Do not invent cryptography.
- Validate input and encode output for its context. Prevent injection, path traversal, unsafe upload, SSRF and untrusted redirects. Bound sizes and restrict storage/egress where appropriate.
- Use approved secret stores or runtime configuration; never expose credentials in source, client bundles, screenshots or logs. Redact and rotate exposed secrets through authorized procedures.
- Verify service/database roles, MFA and privileged operations. Do not weaken security to debug.

Define misuse cases, exercise denial before success, preserve audit trails and verify recovery. Dependency scanning alone is not a security audit. Report untested controls. Identity migration, privilege changes, secret rotation and destructive operations require explicit approval and recovery.
