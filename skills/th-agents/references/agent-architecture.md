# Agent architecture and responsibility

Choose the least complex reliable control model. Use deterministic code for validation, permissions, state transitions, calculations, workflow invariants and side effects. Use model inference only for tasks requiring language understanding or judgment. Do not add multi-agent coordination, vector stores, planners or orchestration frameworks without a demonstrated need.

Define a task contract: input, output, actor, authorized tools, constraints, state, decision points, stop conditions, error semantics and evaluation. A supervisor or router must not delegate authority the caller lacks. Keep orchestration, provider adapters, tool execution, policy and persistent state separately owned where the boundary earns its cost.

Verify actual provider/model support for structured outputs, tool calls, streaming, context limits, image/audio input and cancellation before relying on it. Pin versions or record effective configuration, model selection and fallback policy. Do not silently fall back to a model that cannot satisfy the safety or output contract.

For multiple agents, define ownership, typed handoff, task identity, maximum delegation depth and budget. Prevent recursive loops and duplicate side effects. A model-generated plan is a proposal; validate before execution. Test a thin vertical slice with a representative task, denied action and failure recovery before scaling.
