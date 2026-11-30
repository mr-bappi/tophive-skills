# Requirements and acceptance

Turn a validated or explicitly hypothetical need into a testable product contract. Define actor, trigger, outcome, preconditions, permissions, business rules, dependencies and non-goals. Reuse existing product decisions and vocabulary; do not silently expand the product.

Specify functional behavior with observable outcomes, data inputs and state changes. Include alternate, empty, loading, failure, conflict, unauthorized, offline and recovery paths where relevant. Distinguish a prototype representation from actual behavior. When financial, medical or regulated rules are involved, obtain authoritative domain requirements rather than inventing policy.

Write acceptance criteria in concise given/when/then or equivalent testable language. Avoid vague requirements such as fast, modern or seamless without measurable criteria. Define relevant quality constraints: accessibility, privacy, reliability, latency, localization, retention and supported devices; unknown thresholds are proposed or TBD.

Separate user need from proposed mechanism. Record rationale, evidence, priorities, open decisions and owner. Resolve contradictions before implementation. A requirement is not proof of delivered functionality. Review existing contracts with engineering rather than specifying databases or frameworks by habit.

## Worked acceptance contract

Illustrative invitation workflow: given an authorized owner and a valid unused address, when the owner submits an invitation, the system records a pending invitation and displays its actual delivery state. Given a member without invite permission, submission is denied and no record changes. Given expired or duplicate invitations, follow the approved policy and provide a recovery action. Delivery, expiry and resend rules remain open until evidenced; this specification does not establish implementation.
