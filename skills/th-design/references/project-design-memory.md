# Persistent project design memory

Use only when the user authorizes storing project decisions in the target
repository. Inspect the target's AGENTS.md, approved design documentation,
existing styles, token authority, and stack first. No automatic project scan,
project migration, token generation, or write on read.

The optional `scripts/project-design.py` maintains one project-local
`design-memory.json`: a history of **source bindings**, not another editable
token registry. Existing CSS, typed themes, or token documents remain authoritative.
Existing prompt-lineage files remain untouched and may be referenced as sources.
Do not put secrets, private prompts, or customer data into the ledger.

## Workflow

1. Obtain bindings to existing sources using
   `python3 scripts/project-design.py --project /path/to/project bind src/tokens.css`.
   For a decision use `bind docs/design.md --lines 3 3` (inclusive, 1-based;
   select a short approved decision, up to 512 characters). Bind returns the
   relative path, file SHA-256 and optional lines, without copying token values.
2. Author an explicit snapshot JSON with these keys:
   - approval: user-approved change/source identifier (nonempty string).
   - authorities: array of binding objects without lines, for existing token source files.
   - global: map of dimension to decision binding (path, sha256, lines).
   - pages: map of exact route to {approval, decisions}. Page decisions may
     override composition, art-direction, motion, ux only. Shared color,
     typography, spacing and stack remain global; page-specific token changes
     must follow the existing design system and be approved at that authority.
3. With explicit approval, save:
   `python3 scripts/project-design.py --project /path/to/project save --project-id example --snapshot snapshot.json --expected NEW`.
   For revisions supply the current memory_sha256 instead of NEW. The writer
   preserves history, rejects concurrent/stale expected hashes, and atomically
   replaces only the project ledger. A failed or interrupted lock is not
   automatically removed by a later run; inspect the actual process before
   recovery. Approval strings are caller assertions, not authenticated approvals.
4. Resolve an exact route:
   `python3 scripts/project-design.py --project /path/to/project resolve --project-id example --page /pricing`.
   Resolve inherits global bindings and applies only explicitly recorded page
   decisions. Missing or edited current source bytes block resolution; inspect
   the change and record an approved refreshed snapshot, never auto-refresh.
   Older revisions retain hashes; old source bytes are not archived.
5. For a DI05 advisory draft, use the same project CLI with
   `recommend --project-id example --page /pricing --brief brief.json`.
   Effective project decision values are passed into the existing decision engine
   as approved constraints. Caller approval conflicts fail closed; requested
   changes are reported as conflicts by DI05. Spacing and token authority refs
   are returned in project_memory, not inserted into unsupported DI05 dimensions.

## Boundary and acceptance

Global dimension keys: composition, art-direction, typography, color, spacing,
motion, ux, stack. A route is exact, with no query string, wildcard, or traversal.
No inferred pattern matching or cross-project fallback. A project id is explicit
and must match the stored id; it is not an authentication identity.

The revision hash chain detects accidental history corruption; it is not a
signature, access control or proof of approval. The source bindings detect byte
drift, not semantic token alias resolution, contrast, component usage, or
cross-page rendered consistency. An empty authority array means no token source
was recorded. Validate actual tokens, modes, computed styles and browser states
using the project's existing tooling and mandatory quality gates. Report those
as NOT TESTED until observed. No new global token definitions or automatic
changes to source files, approvals, Git, deployment or installed clients.
