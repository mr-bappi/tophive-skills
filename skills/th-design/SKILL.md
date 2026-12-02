---
name: th-design
description: "Create, redesign, implement, and audit distinctive responsive websites, SaaS landing pages, complex dashboards, admin applications, motion/3D experiences, video-led sites, product UI and frontend experiences. Choose build vs exploration from the user's intent; inspect verified product sources; deliver working artifacts and evidence-based visual QA. Not a content/SEO authoring skill."
---

# Web & UI Design

**One relevant brief → the right artifact → build → inspect → repair → deliver.** This portable skill is a workflow and design-quality contract, not a file-access, image-generation, Figma, WordPress or deployment integration. Never claim tools or source access unavailable in the active client.

## 1. Route intent before design

Read `references/intent-router.md` for ambiguous requests. The user's explicit requested deliverable controls the mode:

| User asks | Mode | Expected completion |
|---|---|---|
| "Build/create/design me a landing page", "make a dashboard", "implement" | **BUILD** | Build a working requested artifact **this turn**, not just ideas, when authorized tools are available |
| "Show options", "explore concepts", "compare directions" | **EXPLORE** | 2–3 genuinely distinct art directions; no premature code |
| "Review/audit this screenshot/site" | **REVIEW** | Findings grounded in actual material; fix only if requested |
| "Polish/fix/align existing design" | **REFINE** | Preserve approved direction and scoped source; verify the change |
| Explicit Gutenberg content, SEO title/metadata or product description | **CONTENT/SEO HANDOFF** | Do not hijack into visual website work |

A product URL or screenshot is a **source/reference**, not permission to modify that page. Specific product names belong in project context and regression tests, **never** in the reusable skill's hard-coded behavior.

## 2. Pick domain and load in stages

Select the route once. Load references when their decision is due, not as a bundle. Keep a short decision record (task, evidence, selected direction, unresolved checks). Reuse that record rather than rereading the same module. Conditional references may add requirements when applicable; never skip an applicable acceptance gate to save context.

| Route | Read first | Expand only when needed |
|---|---|---|
| Fresh website BUILD | references/website-workflow.md, references/composition-engine.md | references/creative-direction.md and references/creative-diversity.md for concept selection; references/art-direction-library.md and references/composition-atlas.html for unfamiliar composition; references/short-prompt-intelligence.md for an underspecified brief |
| New dashboard / application BUILD | references/dashboard-workflow.md, references/application-craft-gate.md | references/application-visual-craft.md for composition/visual craft; references/dashboard-components.md for component decisions; references/data-grid-engine.md for complex grids |
| Existing UI REVIEW or REFINE | references/ui-review.md | relevant domain workflow, references/design-principles.md, and affected component or behavior modules; preserve the approved design |
| EXPLORE | references/creative-direction.md | references/composition-engine.md, references/art-direction-library.md, references/creative-diversity.md as relevant |
| CONTENT/SEO HANDOFF | No visual modules | Honor the requested content deliverable |

Operational usability is the floor, not visual excellence. New applications must evaluate materially different workspace compositions and apply the application visual-craft gate before acceptance. New website builds require evidence-led composition and distinctiveness review, not a preset. Before creating an underspecified new product design, apply short-prompt-intelligence.md before selecting a direction.

**Implementation decisions:** For a new stack or unresolved dependency decision use references/stack-router.md. Load references/modern-css.md for relevant CSS techniques, references/react-architecture.md for React/Next.js work and references/product-experience-engine.md for meaningful product interactions. Load references/visual-assets.md for image, logo or illustration work. Choose type with references/typography-intelligence.md when setting typography. Before adding motion, make an adaptive motion decision using references/motion-intelligence.md; STATIC, QUIET, EXPRESSIVE or IMMERSIVE may win. Animation is never mandatory. Load references/gsap-lenis.md, references/three-r3f.md or references/video-motion.md only for actual scoped scroll choreography, interactive 3D or media implementation; never by default.

**All BUILD/REFINE:** Apply references/one-shot-execution.md, references/implementation-contract.md and relevant invariants in references/ux-reliability-regressions.md before edits. Read references/quality-gates.md at acceptance; for fresh creative work apply references/distinctiveness-gate.md and references/visual-critic-loop.md at concept/render checkpoints; when type or motion is affected apply references/motion-typography-quality-gates.md. No self-review establishes independent benchmark superiority.

**Mandatory modular CSS:** When changing custom CSS, apply references/modular-css-architecture.md from the first edit: owner-scoped source, centralized tokens, reproducible build or native import graph, and responsive regression. Preserve existing modular architecture and avoid a giant editable stylesheet.

**Mandatory initial rendering:** For public content-led sites and static commerce, apply references/static-rendering.md. Verify meaningful route HTML and hard reload without scripts.

**Prompt provenance:** For BUILD/REFINE apply references/prompt-provenance.md at entry and handoff; preserve exact original when available, decisions, approved revisions and reconstructed recreation brief. scripts/prompt-lineage.py supports verification but does not recover chat history.

**Source-linked knowledge retrieval:** `references/design-knowledge.json` catalogs existing guidance. For visual tasks with a resolved mode and surface, optionally run `python3 scripts/knowledge-index.py search "data table pagination" --surface application --mode BUILD --limit 3` from the skill directory. Use `--category` to narrow the results and `--include-section` only when source text is needed. Results contain ranked source anchors and hashes; scores are lexical relevance, not confidence or design recommendations. Search is optional, English-curated, offline, and never replaces mandatory routing or quality gates. On NO_MATCH, unavailable Python or failed validation, read the relevant canonical references directly. Do not search for CONTENT/SEO handoff. For integrity checks use `python3 scripts/knowledge-index.py validate`.

Read accessible target AGENTS.md, approved decisions, actual code, docs and assets first.

**Optional design decision brief:** After resolving scope and actual project evidence, use references/design-decision-brief.md and `python3 scripts/design-decision.py --brief <path or ->` for an advisory source-linked draft. Preserve approved decisions, report conflicts and unresolved facts, compare actual alternatives, and apply every relevant mandatory gate. The CLI does not authorize edits or generate a final design.

**Optional project design memory:** When the user authorizes persistent project decisions, use references/project-design-memory.md and `scripts/project-design.py` to bind existing approved sources and token authorities, resolve exact-page overrides, and pass effective locks into the advisory decision engine. Existing source wins; no parallel token registry, automatic writes, or assumed cross-page runtime consistency.

**Optional catalog discovery:** When authorized local Design Lab or UIWisp sources are available, consult references/catalog-discovery.md and `scripts/catalog-discovery.py` for metadata-only pattern/component retrieval and source evidence. Never infer rights from a tier, auto-install, copy protected code, or override target project tokens. The optional master library is available only with authorized filesystem access; never assume a cloud client has local files.

## 3. Execute rather than pause unnecessarily

For explicit **BUILD**, infer safe creative defaults from reliable context, choose the strongest design direction internally, and complete the actual requested artifact within the available workflow. When a prompt names a project but its actual product/category cannot be established from accessible approved context, do **not** invent its purpose: follow `references/short-prompt-intelligence.md` and ask one essential question only if a correct product-specific build depends on the answer. Do **not** require three direction approvals first. For explicit **EXPLORE**, show distinct concepts and await selection when necessary. If input is incomplete, mark unknown claims `TBD` or proposed and use clearly illustrative UI data; ask only when a missing requirement blocks a valid deliverable or permission.

Website: treat the first plausible design as a **hypothesis, not a winner**. Extract the visitor's task and authentic proof; develop three materially different internal creative candidates; reject decorative, interchangeable, unsupported or mobile-infeasible directions; then select the best tradeoff for comprehension, product-specific identity, visual craft and feasibility before styling. Use the **creative selection + render challenger** in `references/composition-engine.md` and `references/visual-critic-loop.md`. Do not require a particular aesthetic, color, headline pairing, amount of motion or arbitrary revision count. Derive the grid, reading path, hero logic, typography and section topology from product evidence, not recurring brand-stereotype patterns. Require a real experience or truthful proof mechanism; avoid filler cards and end-of-page CTAs by habit. Also require an authentic promise, product-derived (not reused-by-default) visual system, genuine product demonstration, useful navigation and real CTA. Dashboard: real user job, information hierarchy, suitable density, forms/tables/filters and observable interface states; **plus a distinct, deeply crafted visual/interaction system verified across multiple active application states**. No fake customer numbers, certification, unsupported features or backend behavior.

For new brands, check that unrelated prior work has not become an accidental template. Sharing an approved brand/design system is valid and must be preserved. Novelty must not override product truth, usability, or locked user decisions.

Never silently overwrite approved source, discard pre-existing changes, commit, push, deploy, perform destructive actions or change an installed client. Use isolated prototypes when integration is not authorized. A working prototype is not a production integration.

## 4. Inspect, repair, finish

On new website builds, perform pre-render creative veto, inspect initial render, make any structural repair indicated by evidence, and retest. For all BUILD/REFINE work, apply the applicable U01–U15 regression gates in `references/ux-reliability-regressions.md` within the same user request: inspect hard reload, actual scrolled/hover/focus/empty/filled states, scroll ownership and overlay transitions; preserve the existing UI while repairing causes. One-shot delivery means internal iterations BEFORE the user's review, not unverified first-render perfection. A prettier gradient or swapped font is not a structural repair. Use `scripts/visual-critic.py` when an auditable screenshot/repair record is useful; a completed record is NOT an independent creative-quality score. When browser/runtime tools exist, review rendered output and behavior at practical mobile/tablet/desktop sizes (prefer 360, 390, 768, 1024, 1440, 1920). Test overflow, actual typography, contrast, keyboard/focus, functionality, errors, reduced motion and layout rhythm; fix failures and retest. On scoped edits rerun affected regressions. See `references/quality-gates.md` and `references/motion-typography-quality-gates.md`. Motion must be observed, not inferred from a stylesheet. An inaccessible browser or missing external credentials means **NOT TESTED**, never implied PASS.

For advanced applications record component interaction/state matrices, large-grid representative fixture sizes, 3D fallback states, video playback/export evidence and motion start/mid/end/reduced-motion recordings where relevant. Reference documentation and static tests cannot prove functional runtime behavior or blinded creative quality.

When Node + Puppeteer + Chrome are actually available for a **local** page, use bundled `scripts/visual-smoke.cjs --url <local URL> --out <local screenshots directory>` for viewport screenshots, image/overflow/runtime error evidence; the user agent must still review visual craft and accessibility manually. The script cannot self-grant tool access or deploy.

**Optional integrated acceptance evidence:** Use references/design-acceptance.md and `scripts/design-acceptance.py` to aggregate current decisions, project bindings, catalog reuse, canonical G/U/MT checks, visual-smoke and visual-critic records. REVIEW_READY is record completeness only, never independent visual acceptance or release authorization. Missing evidence stays NOT TESTED.

Before final handoff, when project files are accessible, update the final recreation brief from accepted implementation and meaningful QA; verify its prompt provenance digests. Do not treat final prompt text as a guarantee of pixel-perfect recreation. Preserve source assets/screenshots separately for reliable rebuilding.

Final response: link or path to real artifact, what was created, proof of checks with PASS/FAIL/NOT TESTED, remaining limitations, and whether production was untouched. Never substitute a pitch, checklist or mockup screenshot when runnable source was requested. No design skill can guarantee a perfect result from every prompt.
