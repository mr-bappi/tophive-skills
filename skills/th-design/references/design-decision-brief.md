# Design decision brief — advisory local reasoning

Use only after resolving visual mode and surface and inspecting available project
instructions, actual product evidence, approved design and existing stack.
`scripts/design-decision.py --brief <path or ->` accepts a bounded JSON object.
It reads the same validated knowledge index as `scripts/knowledge-index.py`;
it does not read a project, verify the caller's claims, modify tokens, or build UI.

Example (illustrative, not production facts):

```json
{
  "schema_version": 1,
  "surface": "marketing",
  "mode": "BUILD",
  "facts": {
    "product": {"value": "Example publication", "tag": "CONCEPT/DEMO", "source": "Concept brief"},
    "job": {"value": "Compare publication plans", "tag": "CONCEPT/DEMO", "source": "Concept brief"}
  },
  "signals": {"composition_job": "compare", "motion_need": "none", "stack_need": "content"},
  "queries": {"typography": "font roles readability", "color": "color palette contrast"},
  "approved": {},
  "requested": {}
}
```

- Surface: marketing/application. Modes: BUILD, EXPLORE, REFINE, REVIEW; never CONTENT/SEO.
- Facts: product, job, audience, proof, next_action; each has value, tag, source.
  Use USER-CONFIRMED, SOURCE-VERIFIED, CATEGORY-INFERRED, CONCEPT/DEMO, UNKNOWN.
  Unknown is null value and source; omit unknown fields. Source is a caller-provided
  evidence locator, not a certification by the CLI.
- Optional signals: composition_job (read, argue, inspect-object, browse, interact,
  inspect-evidence, sequence, compare, operate), motion_need (none, feedback,
  narrative, spatial), stack_need (content, stateful, dense-data). Supply only
  after evaluating the actual job; these are not industry presets.
- Optional queries, approved and requested maps use composition, art-direction,
  typography, color, motion, ux, stack keys and nonempty strings. Record existing
  project stack and design tokens as approved constraints where applicable.
- The result is a DRAFT, UNRESOLVED or CONFLICT with per-dimension status,
  source anchors and hashes. CANDIDATE is a proposed direction, EVIDENCE_ONLY
  is a retrieval match, REQUESTED is not authorization, PRESERVE is an explicit
  caller-supplied lock. CONFLICT preserves the lock and reports the requested
  change; resolve against the actual project contract before acting.
  REFINE inspects existing direction; REVIEW never authorizes edits.
- A Grounded label describes supplied evidence tags, not independent validation.
  Provisional/unknown facts cannot justify real claims. Never treat lexical
  matches as factual proof, visual-quality scores, or final design decisions.
- Compare the actual alternatives and apply the mandatory canonical references,
  accessibility, motion, implementation and visual QA gates. Do not replace
  approved fonts, tokens, components or stack using a recommendation. When the
  CLI is unavailable, continue using the original reference workflows.
