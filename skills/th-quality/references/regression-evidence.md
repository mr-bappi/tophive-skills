# Regression and comparative evidence

Establish the expected behavior and comparable baseline from the actual prior artifact, revision or documented contract. Preserve baseline evidence before assessing a candidate. If no baseline is available, report current behavior rather than inventing improvement or claiming no regression.

Compare equivalent environment, configuration, data, role, viewport, cache and workload. For visual comparisons capture the same state, geometry and relevant computed styles; distinguish intentional approved changes from defects. For behavior compare public response contracts, state transitions, persistence, error paths, compatibility and recovery. Exercise original reproduction and adjacent cases.

Verify artifacts correspond to reviewed source and test configuration. Inspect actual assertions and test coverage; a passing suite that excludes a changed path is not a passing regression for that path. Record repeated measurements for intermittent or performance issues; do not infer reliability from a single pass.

Use disposable fixtures and non-mutating review operations; keep production state and unrelated edits intact. Preserve actual before/after results, failure logs and artifact identity. Recommend precise acceptance tests for findings without editing the audited target. Classify each check PASS, FAIL, NOT TESTED or justified N/A.
