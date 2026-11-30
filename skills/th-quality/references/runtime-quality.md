# Runtime, workflow and UI quality

Exercise actual supported user journeys with representative data and permissions. Verify entry, action, visible result, persistence, reload, back navigation, error handling, denial and recovery. Test loading, empty, populated, invalid, submitting and conflicting states where relevant. Do not equate a click handler or visible button with completed business behavior.

For UI review choose widths and input modes matching the target; include narrow mobile, tablet, desktop, content growth and zoom where applicable. Inspect initial rendering, hydration, layout shifts, focus, sticky elements, scroll ownership, overlays, touch and keyboard behavior. Capture matching screenshots and measured geometry for layout regressions; do not infer a cause from appearance alone.

Check relevant console errors, failed requests, broken assets, invalid redirects and unexpected duplicate requests. Distinguish expected HTTP cache revalidation and intentionally denied responses from defects. Trace server/client state and actual response semantics before blaming a component. Verify correct runtime/environment and representative API/data fixtures.

Use isolated local or sandbox data for mutations; no real payments, financial posting, customer messaging or data changes during an audit without explicit authorization. Record what was simulated versus actually exercised. Where hardware, accounts, browsers or providers are unavailable, mark their checks NOT TESTED. Report task impact and concrete retest steps.

## Worked audit record

Example fixture: an authorized user saves a setting; the UI reports success but a fresh read returns the old value. Record route, revision, role, input, actual response and read-back. Report a confirmed persistence mismatch, not an assumed database defect. Trace the owning mutation and recommend a regression checking write, fresh read, reload and denial. A screenshot of the success message is insufficient evidence.
