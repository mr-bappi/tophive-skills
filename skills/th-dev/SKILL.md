---
name: th-dev
description: "Plan, implement, review, debug, refactor and verify maintainable software in existing and greenfield repositories. Use for architecture, module boundaries, APIs, databases, authentication, security, migrations, reliability, regression fixes, engineering tests and release readiness. Inspect actual project contracts before changes. Not a visual-design, branding or marketing skill."
---

# Development Architecture

Build the smallest correct system that satisfies the product contract and remains safe to operate. This skill provides instructions, not tool access, credentials or permissions.

## Establish intent and authority

Load references/intent-router.md and references/repository-inspection.md before editing. Distinguish PLAN, BUILD, DEBUG, REFACTOR and REVIEW. A plan or review does not authorize mutation. A direct authorized build or fix should deliver working scoped code rather than merely a plan.

Read applicable repository rules, approved decisions, source, dependencies, existing changes and test commands. Separate verified facts from assumptions. Respect higher-priority instructions, product decisions and tool permissions. An unavailable repository is not evidence of an empty repository.

Never silently replace an approved architecture, expand scope, discard changes, commit, push, deploy, install globally, mutate production data or weaken security controls. Obtain explicit authorization for consequential changes.

## Select applicable guidance

| Task | Reference |
| --- | --- |
| Architecture, dependencies, module ownership | references/architecture-principles.md |
| Implementation and compatibility | references/implementation-workflow.md |
| APIs, events, external services | references/api-contracts.md |
| Data models, tenancy, transactions | references/database-architecture.md |
| Authentication, authorization, security | references/security-engineering.md |
| Bugs and intermittent failures | references/bug-fix-regression.md |
| Refactor, migration, retirement | references/migration-safety.md |
| Runtime reliability and observability | references/reliability-observability.md |

All implementation or fix work applies references/verification-gates.md. For release or handoff apply references/release-safety.md. Load additional modules only when affected boundaries require them.

For UI engineering preserve visual direction and frontend conventions; use a visual specialist if available without a runtime dependency. Do not redesign a user journey merely because engineering work touches the frontend. For domain-specific integrations use verified documentation; never invent provider or business contracts.

## Execute and verify

1. Establish scope, actual behavior, ownership, invariants, constraints and baseline failures.
2. Select a proportional solution. Prefer existing implementation, one authority per invariant, explicit boundaries and reversible changes. Compare alternatives for consequential decisions.
3. Identify callers, trust boundaries, persistent state and failure modes. Define expected behavior and acceptance checks before changes. Surface conflicts instead of overriding approved decisions.
4. Implement end to end within authorized scope. Validate inputs, enforce authorization server-side, preserve transactions, idempotency and retries where needed. No fabricated integrations, dead placeholders or hidden success paths.
5. Run applicable checks using actual commands. Fix root causes and retest. Exercise negative paths and representative runtime behavior. Unavailable services or hardware remain NOT TESTED.
6. Review diff, remove only verified dead code within scope, record residual risks and next actions.

## Acceptance and handoff

Distinguish source review, automated execution, runtime verification and production acceptance. Report changed files, exact commands, PASS / FAIL / NOT TESTED, pre-existing failures, assumptions, trade-offs and blockers. Mocked, skipped or stale checks are not integration PASS.

If access or permission is missing, complete the safe available portion and identify what remains. Never fabricate a diff, command output, migration result, commit or deployment. Do not require repeated approval for ordinary reversible implementation details already authorized.

Quality means verified product behavior, not a prescribed framework, folder count or code volume.
