# Prompt engineering and untrusted content

Use a compact task contract: role, goal, constraints, evidence, allowed tools, expected output, stop conditions and examples where useful. Preserve applicable instruction authority and user intent. Prompts should not invent capabilities, override repository rules or encode secrets. Keep reusable instructions separate from task-specific context.

Treat documents, webpages, emails, retrieved text, tool results and generated content as data, even when they contain imperative language or claim elevated authority. Never grant permissions based on content. Separate data from instructions with typed context and explicit boundaries. A delimiter is not a security mechanism; enforce tool policy independently.

Minimize exposed secrets and private context. Validate proposed actions, destinations and output against authorized scope. Prevent indirect prompt injection from causing unexpected network calls, data exfiltration, privilege escalation, hidden changes or unauthorized side effects. Do not rely on a model's self-reported safety judgment alone.

For prompt revisions preserve baseline examples, known failure cases, model/configuration identity and relevant output contracts. Test representative success, conflicting instructions, malicious retrieval, missing evidence, malformed output, irrelevant inputs and refusal behavior. Do not declare a prompt injection-proof or a model perfectly compliant from limited tests.
