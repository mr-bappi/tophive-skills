# Defensive security and data review

Review only authorized targets and permitted methods. Establish assets, actors, trust boundaries, sensitive data, expected permissions and current controls. Begin with source, configuration and existing test evidence; do not perform intrusive scanning, exploitation, credential testing or production writes without explicit scope authorization.

Inspect server-side authentication/authorization, tenant and resource isolation, session lifecycle, input validation, output encoding, file/URL handling, secret storage, webhook verification, dependency risks and data retention where applicable. Use isolated fixtures to verify unauthenticated, wrong-role, wrong-owner and cross-tenant denial. A hidden UI action is not authorization.

Record the exact affected version, path, invariant and minimal non-destructive reproduction. Distinguish confirmed exposure, vulnerable dependency, plausible risk and untested control. Never publish secret values, personal records or exploitable payloads in a shared report. Use redacted evidence and appropriate private disclosure.

Check recovery and least privilege without weakening controls. Report security gaps and recommended remediation to the owner; do not patch, rotate credentials, change firewall or revoke access automatically. No limited audit proves an application is secure or certifies regulatory compliance.
