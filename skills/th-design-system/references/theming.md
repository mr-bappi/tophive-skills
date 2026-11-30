# Theme, density and direction

Establish supported modes from actual product requirements. A theme is a set of resolved semantic roles, not a stylesheet copied and patched for each brand. Define mode selection precedence (explicit preference, persisted preference, system preference, default), scope and persistence. Treat light/dark, contrast, brand and density as independent axes only if consumers need them.

Resolve theme values at the existing provider/root or scoped component boundary. Avoid competing theme authorities and global overrides from nested components. Ensure portals, overlays, embedded surfaces and shadow roots inherit or receive the correct theme. Use logical CSS properties where direction support is required; test actual RTL and long localized content. Density changes must retain usable target sizes, legibility and focus.

For known preferences, apply the initial theme in server-rendered HTML or a compatible early bootstrap before paint; do not hide the application to conceal hydration mismatches. Respect CSP and existing persistence/privacy policy. Distinguish local display preference from authenticated server state. Handle missing or invalid preferences and system changes without replacing user choice. Test hard reload, navigation, theme toggle, blocked scripts and failure fallback as appropriate.

Validate all supported semantic roles and actual text/background, icon/control, focus and status contrast in each mode. Never invert colors blindly or use color alone for state. Preserve image assets and data visualization meaning. Support reduced motion; avoid mandatory transitions during mode change. Document the supported mode matrix and untested combinations.
