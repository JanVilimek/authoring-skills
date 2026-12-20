# Council-backed Create (best technical skill design)

English reference for **Phase 1c** in `authoring-skills`. Use sibling
`deliberating-in-council` to lock the strongest feasible technical design
**before** large SKILL.md body growth.

## Why

Solo Create optimizes for speed and can miss architecture traps: wrong
progressive-disclosure cut, script-vs-prose mistakes, eval theater, or
overlapping skills. A short Full council forces independent challenge,
keep-list discipline, and ranked P0s before you spend tokens on prose.
Independent challenge applies when the sibling runs sealed passes. Soft-fail
is a degraded mode (see Soft-fail) and must still emit a challenge ledger.

## Default Frame (copy and fill)

```text
Mode: full
Effort: standard | deep
  # default standard when Stake high, safety none, packaging-only design
  # deep when contested architecture, Create vs Improve fork, or quoted oponentura
Stake: medium | high
Safety-critical risk cells: none | <list>
  # If Safety is none: N/A_why must name a concrete reason (not filler like
  # "n/a" / "none" / "ok"). If execute_commands is not N/A, Safety cannot stay
  # none - list install-framing / shell-exec harm (or equivalent) in the cells.
Innovator: seated only when Frame names redesign / option-expansion
  # "best technical" alone is not an Innovator waiver; quote user option ask
Knobs: members=4 models=same council_model=<opaque>
  # Phase 1c Create HARD CAP: members<=5 (Analyst, Skeptic, Executor, optional
  # Innovator, Chair). Do not invent a cast of ten. Quoted ship risk does not
  # lift this Create cap (use Effort=deep / rounds, not more seats).
  # or models=diverse families=min2 when MoA lift is the goal
Models actual: <record after seating>
Council independence: parallel | simulated-seal
Question: What is the best technical design for skill <name> that achieves
  <purpose>, closes eval gap <gap> (tag measured|hypothesis), and stays under
  progressive-disclosure budgets?
Artefact paths: <proposed skill folder or draft outline>
Decision package path: <skill>/assets/create-design/decision-package.md
Success: written decision package meeting the minimum contract below; Executor
  implements Monday without inventing new manuals; Absolute Δ packaging N/A
  unless Measurement-only is scheduled.
```

Authoring-called Phase 1c Create hard-caps members<=5 (Scout outside); a Full
council that is already the spine uses launch members=N with distinct jobs from
the role table, does not invent decorative duplicate hats, and does not encode
members=12 as a package default.

## Roles to seat

| Role | Job for skill design |
|------|----------------------|
| Analyst | First principles: single responsibility, interface (name/description), disclosure cut |
| Skeptic / Red | Failure modes, smell risk, Absolute Δ theater, fake gates, missing evals; attack Innovator options when seated |
| Executor | Smallest shippable package; Monday path; scripts vs prose |
| Innovator | 2-4 option shapes (folder layout, eval harness, script surface) + falsification |
| Chair | Merge keep-list + ranked P0; do not drop unresolved P0 |

**Phase 1c minimum seating:** Full + Analyst + Skeptic + Executor + Chair.
Innovator only on redesign / option-expansion Frame (or quoted waiver). Prefer
`measurement=harm` or `none` for packaging-only design; do not claim measured
lift from design council alone.

**Scout sync (not a seat):** optional Frame enrichment, default off, no vote,
outside `members<=5`. This skill does not hard-wire Scout and does not
auto-seat it because the design is contested. The sibling owns seating
(`+web` / `+src`, or a quoted open-web ask; `-no-web` wins). Tip `+web` only
when the Frame needs an open-web evidence pack. A missing sibling or a thin
pack does not block Create. Do not paste sibling bodies. When the question
needs several public sources compared, tip `multi-source-web-analysis` if
that folder exists (not the only next step).

## Questions the council must answer

1. Create vs Improve an overlapping skill? (`create_vs_improve` + target path)
2. What is the **minimum** SKILL.md body vs what belongs in `references/` / `scripts/`?
   Emit a **disclosure-cut** block (hot path, refs map with when-to-open, scripts,
   freedom rung, section roster).
3. Fragility level and matching freedom (high / medium / low)? Record justification.
4. Eval gap: smoke-only vs 3+ paired scenarios before ship? Tag gap
   `measured` (baseline failures recorded) or `hypothesis` (Phase 2 must baseline
   before behaviour claims).
5. Deterministic scripts needed, or prose-only? Emit `scripts_vs_prose` cell.
6. What must stay on the keep-list (do not rip)?
7. What Absolute Δ claim is in scope (measured vs packaging N/A)?
8. Interface contract: folder `name`, draft `description` (WHAT+WHEN+keywords,
   `Not for ...` when overlap likely), routing-only (no procedure recipes in
   frontmatter)? Lock before Phase 4 large body growth.

## Decision package minimum contract (required before Phase 2)

Before any large SKILL.md body write, Chair (or soft-fail lead) must save **one**
decision package at:

`assets/create-design/decision-package.md`

inside the skill folder under design (create a thin folder skeleton first if
needed). Chat-only packages are invalid for medium/high fragility Create.

The file is **invalid** and Create must not proceed to Phase 2 body drafting
until it contains these level-2 headings (order preferred):

`## Verdict`, `## Keep-list`, `## Design cells`, `## Architecture`, `## P0`,
`## P1`, `## P2`, `## Absolute Δ`, `## Models actual`, `## Challenge ledger`,
`## Blind spots`

### Required Design cells (under `## Design cells`)

```text
create_vs_improve: create | improve
target_skill_path: <path>
fragility: low | medium | high
fragility_why: <one line>
interface_name: <a-z0-9- folder name>
interface_description_draft: <WHAT + WHEN + keywords; Not for ... if needed>
interface_routing_only: yes | no
disclosure_cut:
  hot_path: <sections that stay in SKILL.md>
  refs_map: <file | scope | when-to-open> or none
  scripts_vs_prose: prose-only | borrow-checker | new-scripts | hook-not-skill
  execute_commands: <list or N/A>
  harm_cells: N/A | <install-framing / shell-exec / irreversible-claim list>
    # REQUIRED (non-N/A) when execute_commands is not N/A; must match Frame
    # Safety-critical risk cells (cannot leave Safety as none in that case)
  freedom_rung: high | medium | low
  skill_md_max_lines: 500
eval_gap: measured | hypothesis
eval_depth: smoke_1 | paired_3plus | N/A_packaging
  # Illegal pairs (form-valid but claim-evasive / eval-bar escape):
  # - fragility=high + eval_depth=N/A_packaging
  # - fragility=medium|high + eval_depth=smoke_1 (must not proceed on smoke_1)
  # For medium/high use paired_3plus, or lower fragility with why.
  # smoke_1 is only a non-claim design depth for fragility=low.
eval_claim: packaging_Absolute_Delta_N/A | measured_post_ship | deferred | waived(<quote>)
fixture_path: <path or TBD in P0>
selected_layout_option_id: innovator_opt_N | incremental | N/A
```

### Keep-list / P0 shape

- **Keep-list:** at least three bullets; each names a **file or section** to preserve.
- **P0:** each item is one ranked block with five fields:
  `Who | Does what | Path | Done when | First action today`.
  At least one P0 row required. Path uses repo-relative forward slashes.
  Done when must be observable (grep pattern, line count, or script exit code).
- **Architecture:** one short paragraph: line budget, disclosure cut summary,
  fragility, scripts_vs_prose choice.
- **Absolute Δ:** exactly one of `packaging-only (N/A)` or
  `measured (paired scenarios listed)` with scenario IDs or paths if measured.
  Default for Phase 1c design-only: `packaging-only (N/A)`.
- **Challenge ledger:** >=3 bullets with evidence paths and >=1 P0/P1, or
  `challenge: exhausted` with why (required even on soft-fail).
- **Models actual** and **Council independence** recorded.

Invalid package (missing heading, keep-list under three, P0 without Done when,
measured claim without scenarios, missing challenge ledger, illegal pair
`fragility=high` + `eval_depth=N/A_packaging`, illegal pair
`fragility=medium|high` + `eval_depth=smoke_1`, `execute_commands` not N/A
without non-N/A `harm_cells` / matching Safety cells, or Safety `none` with
filler-only N/A_why) triggers re-run Chair or soft-fail before Phase 2.

**Packaging Absolute Δ N/A (authoring path):** do **not** edit target or sibling
`Claim / Status` lines, and do **not** invent a measurement file, on a
packaging-only design ship. Measured lift needs Measurement-only (or a quoted
user waiver). A soft-fail packaging ship must obey this even when the council
sibling is absent.

## Scripts vs prose default (Executor heuristic)

- **Prose-only** when the procedure is judgment-heavy, fewer than three
  deterministic gates, and no batch file mutation.
- **Script** when the same validation runs twice or more per ship,
  frontmatter or path rules are machine-checkable, or a wrong skip causes
  silent bad routing.
- Record under Design cells as `scripts_vs_prose` plus one sentence why.
- Prefer borrow or copy `authoring-skills/scripts/check-frontmatter.py` before
  inventing a new checker.

## After the decision package

1. Validate the minimum contract (headings + Design cells + P0 Done when).
2. Apply P0 design choices in authoring-skills Phase 2-5 (evals first).
3. Do **not** grow the body for problems the council did not name.
4. Prefer Measurement-only (sibling) when claiming measured lift; Absolute Δ N/A
   for packaging-only ships.
5. Run [ship-checklist.md](ship-checklist.md) for the selected mode, including the Phase 1c checkbox and package path grep.
6. Handoff per [handoff.md](handoff.md): `Phase 1c council: sibling-done | soft-fail-simulated-seal | N/A`
   + `Decision package path` + `Eval claim` line.

## Soft-fail (sibling missing)

If `deliberating-in-council/` is absent: same-session Analyst + Skeptic +
Executor (+ Innovator if redesign). Do not invent a Scout fetch from this
skill. Still emit keep-list + P0/P1/P2 + Models
actual + **challenge ledger >=3** (or exhausted) + write the decision package
file. Record `Council independence: simulated-seal`. Soft-fail is **not**
equivalent to sealed sibling `done`. On high-fragility / best-technical Frame,
do **not** lock bare `approve` without a quoted user waiver. Prefer
`approve-with-fixes` **only when** ship-blocking P0s are new and the ship-loop
allows it: if Prior verdict was already `approve-with-fixes` and prior P0
Done-whens cleared, do **not** lock another AWF for packaging hygiene - choose
`approve` | continue the selected mode with packaging Absolute Δ N/A | or
schedule Measurement-only. Then continue the selected mode (Create or
Improve). Do not block the user forever on a missing sibling. Still obey
the packaging Claim/Status non-edit rule above.

## Anti-patterns

| Smell | Do instead |
|-------|------------|
| Skip council then write a 800-line skill | Phase 1c first; progressive disclosure |
| Council without keep-list or Design cells | Invalid; re-run Chair |
| Chat-only package on medium/high Create | Write `assets/create-design/decision-package.md` |
| Treat Absolute Δ N/A as measured unlock | Label packaging-only or run paired eval |
| Soft-fail labeled as sibling-done | Label `soft-fail-simulated-seal`; require ledger |
| members>5 for Phase 1c Create | Hard cap members<=5; deepen Effort/rounds, not seats |
| Safety none + filler N/A_why | Require a concrete N/A_why; or list real harm cells |
| execute_commands set, harm_cells N/A | Fill harm_cells + matching Safety cells |
| high fragility + eval_depth N/A_packaging | Illegal pair; pick paired_3plus or lower fragility |
| medium/high fragility + eval_depth smoke_1 | Illegal pair; must not proceed on smoke_1; use paired_3plus or lower fragility |
| Edit Claim/Status on packaging Absolute Δ N/A | Leave Claim/Status; use Measurement-only for lift |
| Soft-fail AWF loop (prior AWF cleared) | approve / packaging N/A / Measurement-only |
| Solo Audit called a "council" | Audit stays solo; multi-member → sibling |
| Force-approve to exit design thrash | Use sibling Post-fix / Measurement-only rules |
| Close eval gap in Frame without baseline | Tag `hypothesis`; baseline in Phase 2 |
| Phase 4 body before interface + disclosure-cut | Lock Q8 + Q2 Design cells first |
| Auto-seat Scout because the design is contested | Scout stays default off and outside members<=5; tip +web only for an open-web pack; the sibling owns seating; a thin pack does not block Create |
