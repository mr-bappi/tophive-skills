# Context, retrieval, memory and provenance

Define what context is necessary for each task, who owns it, its sensitivity, freshness and permitted use. Separate trusted runtime instructions, user intent, conversation history, retrieved documents and tool observations. Preserve source references and dates; do not promote retrieved content into policy.

Prefer existing authoritative sources and simple retrieval before introducing embeddings or a vector database. Inspect indexing, chunking, metadata, access filtering and freshness. Enforce tenant and resource authorization before retrieval and again when materializing content; do not rely on prompt instructions to prevent cross-tenant leakage. Treat search results as partial evidence, not exhaustive truth.

Bound context by relevance and actual model limits; summarize with provenance, preserve constraints and unresolved tasks, and detect stale or conflicting evidence. Do not silently omit critical requirements to fit context. For RAG, evaluate retrieval recall/precision on representative tasks, grounded answers, citation correctness, stale sources and refusal when evidence is absent.

Memory must have explicit ownership, retention, consent, update and deletion behavior appropriate to the product. Do not silently retain credentials, personal records or untrusted instructions. Distinguish durable memory from temporary task state; verify actual storage and deletion guarantees instead of promising them from UI behavior. Provide user controls and avoid cross-user reuse.

For handoffs persist only necessary typed state, decisions, exact artifact references and evidence; not hidden reasoning. Test missing documents, conflicting versions, revoked access, injection in retrieved content and stale indexes.
