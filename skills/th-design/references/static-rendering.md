# Static rendering and first-paint reliability

Mandatory for public, content-led websites and static ecommerce templates: render known route content at build time (SSG) or on the server (SSR), using the selected stack's native capabilities. Do not make the initial page an empty JavaScript shell. A backend is not required for a static catalogue.

- One source of truth for catalogue/article/collection data; generate actual HTML per detail route and keep source templates separate from generated files.
- Public links must point directly to real HTML routes (or framework-rendered routes). Keep previous links compatible when migrating; query-only static HTML cannot deliver distinct server-rendered documents without routing support.
- Initial response contains meaningful title, copy, price (if applicable), navigation, image markup and stable media geometry. Prioritize the initial visible image; defer offscreen assets. No blanket hide-until-JS, artificial loader, skeleton or opacity gate for known content.
- Enhance existing markup in place; avoid clearing and rebuilding the first-paint DOM during initialization. Client-only state (cart, session, private data, filters, motion) may initialize after load with explicit stable empty/error states. Do not expose private data in generated pages.
- Prefer native build/SSR tools already in the stack; for a portable HTML template, output static files that work on ordinary static hosting without runtime dependencies. Provide reproducible build and stale-output checks.
- Verify direct navigation and hard reload with JavaScript disabled and with a delayed/blocked module: public content and images remain visible, links work, initial layout is stable, no duplicate markup after enhancement. Test canonical and legacy routes, all generated IDs, normal cart/interaction paths and mobile/desktop. Do not claim instant network loading or zero CLS without measurements.
- For genuinely interactive or authenticated apps, retain the appropriate architecture and meaningful loading states; do not force SSG for user-specific content.
