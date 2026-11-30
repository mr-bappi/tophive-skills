# Root-cause debugging and regression prevention

Capture actual symptoms, environment/version, expected behavior and reproduction. Compare working and failing conditions. Inspect permitted logs, data, requests, state transitions and dependency behavior. Distinguish observations from hypotheses.

Trace the earliest violated invariant, not merely the final exception. Narrow hypotheses with controlled probes, relevant tests or safe bisect. Do not remove authorization, validation or error reporting to silence symptoms. Avoid arbitrary sleeps, forced reloads, duplicate requests and broad exception suppression unless a justified temporary mitigation has explicit expiry and follow-up.

Create a regression that fails for the original cause when practical; otherwise preserve a pre-fix reproduction. Fix at the owning boundary and retest original and adjacent behavior, including negative inputs, concurrency, reload, retry and compatibility as applicable.

For local-versus-live differences compare artifact identity, runtime, configuration, cache/CDN, service bindings, migrations, permissions and network behavior. Identical source does not imply identical runtime. Never deploy merely to test a hypothesis without approval.

For intermittent issues record frequency and representative stress conditions; one passing run does not prove elimination. If cause is unresolved, label mitigation and state remaining diagnostics. Report before/after evidence and residual risk.

## Worked regression: reload loses an authenticated header

Record initial HTML, session response, hydration and cache headers in both working and failing environments. If the initial render contains guest state but a later authorized request restores the user, test the actual render/session boundary before changing animation. If evidence confirms an incorrect initial session projection, fix its owning boundary. Retest hard reload, expired session, logout and denied access; do not expose private identity in cached public HTML. This is a diagnostic example, not a presumed root cause.
