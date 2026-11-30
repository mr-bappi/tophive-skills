# WooCommerce product engineering

Inspect actual WooCommerce version, product types, stock/tax/currency rules, active extensions, cart/session authority, classic checkout and Checkout Blocks, order storage and payment provider. Preserve merchant data and supported checkout contracts; never build a competing checkout or order store merely for UI customization.

Use WooCommerce CRUD and supported product/order query APIs for data ownership. Do not assume order post IDs, post meta or direct wp_posts queries remain authoritative under HPOS. Verify HPOS and legacy storage where supported; declare compatibility only after appropriate runtime tests. Use WooCommerce calculations for prices, tax, shipping, discounts and totals under the actual merchant configuration; do not invent payment or accounting policy.

For cart, upsells and order bumps define eligibility, variations, quantities, stock, duplicate handling, discount interactions and authoritative totals. Recalculate and validate server-side; protect session/cart mutations and avoid duplicate orders or charges. Handle missing products, empty cart, expired sessions and dependency failures. Do not trust browser-calculated prices or payment status.

Classic and block-based checkout have distinct extension contracts. Verify supported Store API, block integration and payment-method APIs against installed versions; do not rely on classic hooks or DOM injection for block behavior. Preserve accessibility, shipping/payment flows and order receipt semantics.

Use sandbox orders and explicit test gateways; no real charge, refund, fulfillment, email or financial posting without approval. Test guest/authenticated, variations, coupons, taxes, shipping, stock, retry and failure as applicable. Report actual storage/checkout matrix and provider limits rather than blanket compatibility.

## Worked checkout decision

For an order bump, trace the installed cart and checkout extension points before coding. Keep eligibility and price calculation in the authoritative server cart flow; classic and block interfaces are adapters to that rule, not independent totals. Verify a sandbox variation, repeated add, removed item, coupon interaction, reload and denied request under each claimed checkout mode. Report HPOS compatibility only for the actual tested order storage modes.
