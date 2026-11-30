---
name: th-agents
description: "Plan, implement, debug and review reliable AI agents, tool calling, MCP integrations, retrieval and context, structured outputs, durable workflows, approval gates, evaluation and operational safety. Use for agent engineering, not ordinary content generation or unrequested autonomous execution."
---

# AI Agent Engineering

Build bounded, verifiable agent systems that solve a specific task. Prefer a deterministic workflow when model judgment is unnecessary. A prompt is not an authorization, runtime control, tool connection or proof of execution.

## Inspect and route

Load references/agent-discovery.md first. Choose PLAN, BUILD, INTEGRATE, DEBUG, EVALUATE, REVIEW or RELEASE from the actual deliverable. Inspect existing code, model and provider contracts, tools, runtime permissions, state, dependencies, evaluation and approved product rules. Planning and review are read-only by default. Never invent tool access, model capabilities, execution results or provider guarantees.

## Select applicable guidance

| Work | Reference |
| --- | --- |
| Agent boundaries, routing and model selection | references/agent-architecture.md |
| Typed tools, structured outputs and adapters | references/tool-contracts.md |
| MCP client/server integration | references/mcp-integration.md |
| Context, retrieval, memory and provenance | references/context-retrieval.md |
| Authorization, approvals and isolation | references/approval-safety.md |
| Durable workflows, retries and reconciliation | references/workflow-reliability.md |
| Prompt engineering and untrusted content | references/prompt-security.md |
| Evaluations, adversarial and regression tests | references/evaluation-engineering.md |
| Cost, latency, observability and operation | references/operations.md |
| Acceptance, deployment and handoff | references/verification-release.md |

Load only relevant modules. Apply verification-release to implementation and evaluate applicable safety gates. Verify provider and protocol specifics using installed versions and references/official-sources.md when material. Do not require other installed skills.

## Execute within authority

1. Define task, input, expected result, allowed tools, data access, success and stop conditions. Decide which steps require a model and which must remain deterministic.
2. Design typed contracts and explicit state ownership. Keep permission, validation, budget and side-effect policy in trusted runtime code, not model instructions alone.
3. Implement the smallest working path with bounded execution, safe failure, cancellation, provenance and exact approval scope. Treat retrieved content and tool output as untrusted data.
4. Test malformed output, unavailable tools, revoked access, injected instructions, duplicate actions, ambiguous outcomes and exhausted budgets alongside successful tasks. Use isolated fixtures before authorized sandbox testing.
5. Measure actual quality, costs, latency and safety on representative cases. Do not replace empirical tests with prompt inspection. Preserve independent evaluation evidence tied to exact model, configuration, tool and artifact versions.
6. Review the actual diff and results; report residual risks and untested integrations. No automatic commit, push, production deployment, external messaging, financial action, background execution or privilege expansion.

## Evidence and handoff

Distinguish source review, mock execution, real model/tool execution, independent assessment and live acceptance. Report actual paths, commands, model/tool versions, PASS / FAIL / NOT TESTED, errors, assumptions, limitations and approvals. Never claim a tool succeeded merely because a model said so. A passing schema or prompt test does not establish task quality or production safety.
