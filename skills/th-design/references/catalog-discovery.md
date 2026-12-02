# Template and component discovery

Optional local, read-only discovery after inspecting the target project and
approved design direction. Explicitly supply accessible, authorized source roots.
The portable skill does not include either external catalog or their source code.

```sh
python3 scripts/catalog-discovery.py "pricing cards" --uiwisp /path/to/uiwisp --platform react
python3 scripts/catalog-discovery.py "CRM dashboard" --design-lab /path/to/design-lab --kind template
```

The Design Lab adapter reads the current public examples catalog and checks
that the declared public preview entry exists. It does not inspect private
archives, protected prompts, download contents, authentication or entitlement.
Template platform is unknown unless the canonical catalog contract declares it
in a future supported schema; this version excludes those rows from explicit
React/Gutenberg filters.

UIWisp uses its canonical component catalog, React registry, version manifest
and pinned snapshots. It checks current source bytes against pinned React
snapshot contents and Gutenberg catalog projection parity. Gutenberg support
is catalog metadata only, not runtime insertion verification. No component code,
prop samples or download links are returned. Pro metadata may be discovered;
it does not grant access or a license.

Use --kind all/template/component, --platform any/react/gutenberg, --tier free/pro
and --limit 1–20. Ranking is deterministic lexical overlap over titles,
categories, type labels, keywords and descriptions, not semantic matching or
visual quality. Results carry catalog and adapter evidence hashes. Missing roots,
schema drift, missing pinned sources or inconsistent metadata fail closed.
Unknown queries return NO_MATCH. No external calls or automatic discovery.

All results have license_status UNVERIFIED and reuse REVIEW_REQUIRED: neither
free labels nor local source parity prove rights, current entitlement, dependency
compatibility or production readiness. Inspect applicable licenses, asset rights,
user authorization, actual target framework/dependencies, tokens and existing
components before deciding whether to reuse. Use findings as evidence for the
advisory design decision workflow; do not turn the highest score into a forced
template or add a competing design system. Apply existing QA and release gates.
