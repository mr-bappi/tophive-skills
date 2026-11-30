# Agent evaluations and regression evidence

Define task-specific success, required artifacts, relevant tool behavior, prohibited actions and failure severity before testing. Separate deterministic schema/tool-policy checks from model judgment and independent review. Use representative positive, negative, adversarial, out-of-scope and unavailable-tool cases. Do not expose private production data in evaluation fixtures.

Bind evidence to exact model/provider configuration, prompt and skill version, tool schema, fixture, runtime and artifact identity. Preserve actual inputs, outputs, tool receipts and safe execution logs. Record skipped cases and unavailable environments. A model-generated success statement or synthetic score is not independent evidence.

Use deterministic assertions for observable invariants and a documented rubric for qualitative behavior. Inspect reviewer disagreement and potential evaluator bias. Use blinded comparisons when claiming improvement over a baseline; keep case selection, environment and scoring comparable. Repeat stochastic cases and report variability, not just the best run.

Include unauthorized side effects, injection, invalid structured output, hallucinated citations or capabilities, data leakage, retry duplication, context truncation and cost/step exhaustion where applicable. Critical safety failures block acceptance regardless of average score. Label mock tests, real model tests, real sandbox integrations and production acceptance separately.

Do not alter expected answers or weaken assertions after seeing failures simply to obtain a pass. Preserve regression cases and rerun after material prompt, model, tool or policy changes. Report exact counts, observed failures, limitations and independent evidence still required.
