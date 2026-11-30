# Audit method and evidence scope

Define the requested review, target identity, environment, relevant requirements, supported platforms, risk and permissions. Record source revision, artifact digest or deployment identity where possible. Establish what is outside scope. Review-only never authorizes repairs or production mutation.

Inspect existing rules, architecture, dependencies, available test commands, known failures and user changes. Verify tools and runtime before relying on results. Choose representative routes, roles, device sizes, dataset sizes and error states from the product's real usage and risk. Do not silently substitute sample pages or mock services for requested live behavior.

For each check record assertion, method, command or interaction, environment, expected and actual result, timestamp where relevant, evidence path and limitations. Use isolated fixtures for state-changing tests; obtain approval for intrusive checks, scanning, load or live mutation. Redact secrets and personal data in artifacts. Do not change security controls to enable a test.

Separate observation, inferred cause and recommendation. Reproduce important failures with a minimal safe path. If tools fail, distinguish harness failure from product failure and retest where possible. No access means a conditional audit or NOT TESTED, not a fabricated finding. Prefer high-risk evidence and targeted checks over exhaustive generic checklists.
