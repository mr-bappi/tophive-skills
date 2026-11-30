# Scoped implementation and compatibility

Translate approved requirements into observable acceptance behavior. Follow existing language, framework, package manager and test conventions. Identify the owning module, callers, state and side effects; define what must remain unchanged.

For new capabilities trace the complete flow through validation, authorization, domain behavior, persistence and response. Implement errors, empty and retry states where applicable. Do not invent endpoints or simulate production success. Keep modules cohesive and typed where supported. Avoid duplicate validation, hidden fallback writes, catch-all success handlers and disconnected parallel systems.

For integrations verify the actual provider contract and installed version. Isolate adapters from business rules, validate payloads and handle timeout, retry, duplicate delivery and cancellation. Use representative fixtures and actual sandbox evidence where authorized. A mock proves local behavior, not provider availability.

Preserve APIs, persisted data, routes and UI behavior unless a breaking change is approved. Prefer additive evolution, explicit version negotiation and compatible defaults. Preserve frontend visual ownership, loading/error behavior, accessibility and meaningful initial rendering where applicable.

Run targeted checks after coherent changes and broader checks at completion. Inspect actual diff. Do not add unrelated cleanup, speculative features or dependencies. Reproduce and disclose baseline failures rather than suppressing them.
