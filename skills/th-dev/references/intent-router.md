# Intent routing and scope

Determine the deliverable from the request, context and explicit constraints. Do not route on keywords alone.

| Intent | Deliverable | Mutation boundary |
| --- | --- | --- |
| PLAN | Existing state, options, recommendation, migration and acceptance plan | Read-only |
| BUILD | Working scoped feature and evidence | Authorized source and local fixtures |
| DEBUG | Reproduction, cause, targeted fix, regression evidence | Read-only for diagnosis-only requests; fix when requested |
| REFACTOR | Equivalent behavior with improved maintainability | Scoped source; preserve contracts |
| REVIEW | Prioritized findings with path, evidence, impact and remediation | Read-only unless fixes authorized |

Sequence mixed intents. Audit and fix means report baseline findings and implement authorized repairs. A framework comparison does not authorize a replacement. For greenfield work establish constraints and ownership; choose safe reversible defaults where appropriate.

Stop at material authorization conflicts: destructive operations, irreversible data changes, new identity authority, changed public contracts, paid infrastructure, global installs, commits, push or production deploy. Explicit approval is not implied by mention of credentials or environment.

Recover context for short prompts from authorized materials. If unavailable, state that fact; ask only essential questions or deliver conditional analysis. Pure styling, logos, marketing copy and product discovery are outside primary scope. Mixed UI engineering owns technical boundaries, not visual direction.
