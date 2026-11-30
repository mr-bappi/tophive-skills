# Tool calls and structured outputs

Define each tool by purpose, typed input/output, permitted actors, resource scope, read/write classification, side effects, error semantics, idempotency and timeout. Expose narrow domain actions rather than unrestricted execution when a bounded action suffices. Inspect actual registered schemas and installed SDK versions. Do not invent tool names, arguments or capabilities.

Validate model-generated arguments at the trusted execution boundary, including schema, lengths, enums, resource ownership, paths, destination and business invariants. Reject unexpected fields and unsafe coercion. Treat structured model output as untrusted until parsed and semantically validated; valid JSON is not correct business data. Keep credentials and hidden runtime policy outside model-visible arguments.

Use typed result states such as succeeded, denied, failed, pending or outcome-unknown with actual execution receipts. Distinguish tool invocation from completion, and a provider acceptance response from durable effect. Do not parse free-form model claims as execution evidence. Bound output size and redact sensitive fields. Retain provenance without exposing secrets.

For parallel calls identify dependencies and conflicting writes; serialize actions sharing an invariant. Retry only when safe under the operation contract. Test malformed input, unknown tool, unavailable dependency, permission denial, timeout, partial result and duplicate invocation. A mock tool does not prove external integration.
