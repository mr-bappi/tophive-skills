---
name: th-quality
description: "Independently audit existing software, websites and release candidates for correctness, accessibility, performance, security boundaries, runtime behavior, regressions and production readiness. Collect reproducible evidence, prioritize findings and distinguish verified results from unknowns. Use for read-only quality review and acceptance, not automatic repair or redesign."
---

# Quality & Performance Audit

Establish whether an existing product or artifact meets its actual contracts. Report evidence, impact and release blockers rather than a generic score. This skill grants no source, browser, account, production or testing permissions.

## Establish audit scope

Load references/audit-method.md first. Identify the target, version, environment, approved requirements, expected behavior, existing issues and available evidence. Choose SOURCE, RUNTIME, ACCESSIBILITY, PERFORMANCE, SECURITY, REGRESSION or RELEASE review according to the request. Use the actual source and runtime when authorized; disclose missing access. Read-only by default. Do not repair source, modify real data, change permissions, install dependencies, commit, deploy, or run intrusive or load-generating production tests without explicit authorization. An audit may create isolated evidence artifacts and disposable test fixtures within the permitted scope.

## Select audit contracts

| Area | Reference |
| --- | --- |
| Source, dependencies and artifact consistency | references/source-integrity.md |
| UI, workflows, errors and responsive behavior | references/runtime-quality.md |
| Accessibility and assistive interaction | references/accessibility-audit.md |
| Web vitals, latency and resource budgets | references/performance-audit.md |
| Trust boundaries, data and privacy | references/security-review.md |
| Baseline comparisons and regression evidence | references/regression-evidence.md |
| Production acceptance and recovery readiness | references/release-readiness.md |
| Findings, severity and final report | references/findings-report.md |

Load relevant modules only. Independent review complements implementation verification; it does not duplicate the implementation workflow or prescribe a redesign. For domain-specific policies use authoritative requirements and report unavailable evidence.

## Execute the audit

1. Record target identity, environment, expected contract, permissions, baseline and exclusions. Decide checks proportionate to risk and scope.
2. Inspect actual evidence; exercise representative happy, negative, recovery and compatibility paths when permitted. Separate static review, local fixtures, sandbox, live observations, field measurements and real user evidence.
3. Record reproducible observations with paths, commands, actual results and environment. Validate candidate causes before presenting them as facts. Never infer correctness from screenshots, a successful build or an automated score alone.
4. Classify findings by impact, reach, likelihood and confidence. Keep observed failures separate from potential risks and missing verification. Do not manufacture vulnerabilities or metrics.
5. Determine release readiness against applicable gates, not average scores. A critical failure or missing mandatory evidence blocks readiness. Give an ordered remediation and retest plan; do not automatically execute it.

## Report and handoff

Use PASS for an executed satisfied assertion, FAIL for observed failure, NOT TESTED for missing/unrepresentative evidence, and N/A only with reason. Identify the exact audited scope and limitations. State findings with evidence, severity, affected contract, reproduction, recommendation and acceptance test. Report all material failed checks, uncertainties and decisions. Never claim full security, accessibility, performance improvement, production acceptance or zero bugs from limited tests. No commit, publication or release approval is implied.
