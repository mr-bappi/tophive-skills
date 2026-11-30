---
name: th-design-system
description: "Design, implement, migrate and govern reusable design systems: token architecture, accessible components, variant contracts, light/dark and multi-brand theming, framework adapters, documentation, visual regression and versioned adoption. Use when the deliverable is shared UI foundations or a component library, not a single screen, new brand identity or general backend architecture."
---

# Design System Engineering

Create a durable contract between design and implementation, not another collection of disconnected UI examples. The target repository and approved product identity control the implementation. This skill grants no access to design files, source, accounts or publishing permissions.

## Route and inspect

Load references/system-discovery.md before proposing changes. Distinguish SYSTEM PLAN, TOKEN WORK, COMPONENT WORK, THEME WORK, MIGRATION and SYSTEM REVIEW. A single-page design request is not permission to replace the design system. Review and planning are read-only; implement the authorized scope when requested. Inspect existing tokens, components, consumers, design assets, runtime, package versions, rules and tests when accessible. State unavailable evidence; never invent a Figma library, installed package or design approval.

## Select the relevant contracts

| Work | Reference |
| --- | --- |
| Token model, naming, references and outputs | references/token-architecture.md |
| Component API, variants, states and composition | references/component-contracts.md |
| Theme, density, direction and initial paint | references/theming.md |
| Accessible primitive behavior | references/accessibility-primitives.md |
| CSS ownership, framework/design adapters and build | references/integration-architecture.md |
| Documentation, stories and consumer examples | references/component-documentation.md |
| Adoption, migration and versioning | references/governance-migration.md |
| Actual component, token and visual tests | references/verification-gates.md |

Apply verification-gates to all implementation work. Load only relevant references; a standalone skill must not require another installed skill. Visual composition, brand creation, product discovery and backend architecture are adjacent responsibilities, not a reason to duplicate them here.

## Build the system

1. Inventory existing foundations and repeated behavior. Establish one authoritative owner for each token, component contract and theme. Preserve compatible working systems.
2. Define semantic roles, component anatomy, public API, state matrix, accessibility behavior and consumers before changing implementation. Treat examples as proposals, not mandatory values.
3. Choose the smallest compatible source and adapter architecture. No forced framework, token tool, Storybook installation, Figma sync or duplicated parallel libraries. Prefer the project's established conventions.
4. Implement real representative primitives and their variants in the target stack. Compose feature UI from them; avoid speculative universal components, unbounded prop combinations and arbitrary overrides.
5. Verify resolved token graph, output freshness, theme coverage, keyboard/focus behavior, accessible names, responsive and state transitions, and actual rendered regressions. Preserve approved visuals unless changes are authorized.
6. Document the consumer contract, migration and release boundary. No unapproved breaking changes, destructive cleanup, commit, push, client installation or deployment.

## Finish with evidence

Report actual files, supported states and themes, commands, PASS / FAIL / NOT TESTED, changed consumer contracts, compatibility, migration and remaining risks. A screenshot or token JSON alone does not prove component behavior, accessibility, design-tool synchronization or production readiness. If tools are unavailable, deliver the safe conditional portion without claiming execution.
