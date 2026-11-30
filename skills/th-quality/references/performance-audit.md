# Performance evidence and budgets

Identify the user task, target environment, supported device/network profile and agreed budget. Distinguish field data from controlled lab measurements, cold from warm cache, and initial load from subsequent interactions. Use version-matched authoritative metric definitions and thresholds where needed; never invent project budgets or current benchmark data.

For web review measure relevant loading, responsiveness and layout stability metrics. Record tool, version, URL/artifact, viewport, throttling, cache, run count and variability. Lab proxies do not establish field interaction metrics. Field percentiles require a real population, time window and data source. A single Lighthouse score is not a production performance claim.

Trace network waterfall, resource sizes, image dimensions, render blocking, JavaScript work, hydration and long tasks. For server/data paths inspect measured latency distributions, query plans, resource use, throughput, cache behavior and representative load when authorized. Distinguish client time, server time and dependency time. No production stress tests without separate approval.

Compare equivalent before/after conditions; report distributions or representative repeated runs, raw units and uncertainty. Identify bottleneck evidence before recommending optimization. Do not fabricate improvement percentages or prescribe caching/CDN changes without ownership and freshness considerations. Mark unavailable field, load or real-device measurements NOT TESTED.

## Worked measurement comparison

For a slow route capture repeated matched runs on the same artifact, viewport, network and cache state. Report measured durations and request sizes with units and run count; identify whether server response, resource transfer or rendering dominates. If an after-build run used warm cache while baseline used cold cache, mark the comparison invalid and repeat under matched conditions. Do not turn lab results into a field percentile.
