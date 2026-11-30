# System verification and evidence

Choose applicable tests from the changed system contract. Capture baseline and final source/runtime evidence.

| Gate | Evidence |
| --- | --- |
| Tokens | Unique roles, type/unit validity, resolved references, no cycles, mode coverage, deterministic outputs |
| API | Supported variant combinations, events, disabled/loading/error, composition, compatibility |
| Accessibility | Semantics, name/state, keyboard/focus, contrast, zoom/reflow, touch and motion |
| Theme | Initial paint/reload, explicit/system preference, scoped/portal behavior, fallback |
| Visual | Representative states, modes, widths, long content and baseline comparison |
| Integration | Actual consumer import/build, bundle effects, framework/version compatibility |
| Governance | Documented contract, migration/rollback, change log and approved scope |

Use actual test commands and outputs. A passing build does not prove behavior or visual fidelity. Compare approved screenshots and relevant computed styles at the same viewport where feasible; inspect diffs rather than automatically accepting a new snapshot. Test real rendered components and their consumers, not just isolated markup. Verify accessibility by manual keyboard interaction plus relevant tooling and assistive technology if available. Record actual contrast checks and limits; do not infer compliance.

Verify generated token output matches canonical source. Negative tests should cover missing aliases, cycles, invalid mode keys, unsupported variants and broken consumers as applicable. Do not weaken assertions to obtain a PASS.

Record PASS only for executed checks with evidence; FAIL for observed failure; NOT TESTED for missing or unrepresentative tests; N/A with reason. Report file paths, commands, supported modes/states, residual risk, consumer impact, and separate production or design-tool publication status.
