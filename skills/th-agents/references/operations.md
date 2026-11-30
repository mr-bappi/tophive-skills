# Operations, cost and observability

Observe task lifecycle, tool invocations, policy decisions, retries, model usage, latency and outcome with correlation identifiers. Keep telemetry proportional to task risk. Redact credentials and sensitive payloads; apply access control and retention to traces. Do not log hidden reasoning or unnecessary full conversation content.

Set explicit per-task and tenant limits for tokens, requests, elapsed time, concurrency and external effects. Use actual provider usage and price information when available; distinguish estimates from billed cost. Do not invent provider prices or promise cost savings without measurements. Bound tool result size and context growth.

Measure end-to-end latency and task quality under representative workloads; separate inference, retrieval, tool, queue and human approval wait. Cache only where correctness, freshness, permission scope and invalidation permit. Never reuse cross-tenant context or cached permission decisions after revocation.

Define configuration validation, dependency health, degraded operation, alert thresholds, operator access, incident response and safe cancellation. Verify queue recovery and provider rate-limit handling. Report actual measured units, environment and sample size. Production load tests or operational changes require explicit authorization.
