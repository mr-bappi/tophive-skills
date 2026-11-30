# Findings, severity and report

Report findings by risk and actionability, not by file count or a cosmetic score. Severity depends on affected task/invariant, impact, reach, recoverability and credible likelihood; confidence is separate. Critical may include confirmed severe data loss, unauthorized sensitive access or essential unsafe workflow. High denotes material task or trust failure; medium significant friction or maintainability risk; low limited impact. Adjust to actual product context and distinguish potential from confirmed findings.

For each finding include ID, severity, confidence, affected version/environment, path or route, expected contract, observed behavior, reproducible evidence, impact, recommended correction and acceptance/retest. Separate hypotheses and unknowns. Avoid duplicate reports for a common root cause; link affected surfaces.

Provide scope and exclusions, evidence sources, checks with actual commands/results, prioritized findings, release blockers, residual risks and next steps. Use PASS only for a satisfied executed assertion; FAIL for observed failure; NOT TESTED for missing or unrepresentative evidence; N/A with reason. Do not label all untested gates as defects.

A concise zero-finding report must still identify tested scope and limitations. Do not fabricate findings to fill a checklist or conceal inconvenient failures. No automatic fixes, destructive actions, commits or publication. State what was not inspected and which remediation requires approval.
