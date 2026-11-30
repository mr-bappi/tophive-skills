# Classic and block theme engineering

Inspect whether the existing theme uses classic PHP templates, block templates or a deliberate hybrid. Respect the installed WordPress version, template hierarchy, child-theme behavior, theme.json support and editor conventions. Do not convert an established theme to a new architecture without approval.

Separate presentation from durable product functionality; features that must survive theme changes should have an appropriate plugin owner. Use native template parts, hooks, settings and block APIs. Preserve wp_head, wp_footer and other required integration points where applicable. Do not edit parent/vendor theme or core files to implement a child-theme customization.

For block themes verify actual templates, template parts, patterns, theme.json schema and Site Editor behavior. For classic themes verify template hierarchy, content loops, menus, widgets and customizer settings where supported. Avoid registering parallel controls for the same setting.

For WooCommerce themes prefer supported hooks and documented overrides; inspect overridden template versions and upstream changes before updating. Never override checkout behavior simply to match a screenshot. Test content-heavy and empty states, dynamic blocks, archives/search/404, navigation, mobile, child-theme inheritance and editor/frontend parity. Preserve existing user content and saved template customizations.
