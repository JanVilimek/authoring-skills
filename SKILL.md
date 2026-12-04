---
name: authoring-skills
description: >-
  Designs, writes, audits, and iterates Agent Skills (SKILL.md packages) using
  evaluation-driven authoring, progressive disclosure, and skill-smell checks. Use when
  creating, improving, migrating, reviewing, renaming, deprecating, or quick-fixing a
  skill package. Czech intent (vytvor/napiš/uprav/audit/vylepši/oponentura/přejmenuj/migrace/zruš/deprekuj
  skill) counts as those jobs. Not for Agent Skills theory without a package. Not for
  running another skill's domain task. Not for authoring a skill whose purpose is a
  prohibited or harmful workflow (see Security). Solo skill oponentura stays here;
  multi-member rada uses sibling deliberating-in-council if that folder exists.
metadata:
  author: vilimek.j@22hlav.cz
---

# Authoring Skills

**Author (package credit):** Jan Vilímek / `vilimek.j@22hlav.cz`. Public skill
authorship credit only - not a git identity requirement for consumers.

Treat every skill as a **software artefact**: versioned files, clear interface
(`name` + `description`), implementation (body + optional scripts/references),
probabilistic selection, and behavioural evaluation instead of unit tests.

## Quick start

1. Pick Mode (Create / Improve / Audit / …).
2. Refuse harmful-purpose authoring (Security) before drafting.
3. Close a real eval gap with the **minimum** instructions (Phase 2). Prefer
   Improve over Create on overlap.
4. Keep `SKILL.md` under 500 lines; put detail in `references/` / `scripts/`.
5. Ship with the mode checklist in [references/ship-checklist.md](references/ship-checklist.md).

**Hard rules (user):**
1. Never use em dash (U+2014) or en dash (U+2013) in skill text, UI copy, code,
   docs, or chat. Use a short hyphen (`-`) or rephrase.
2. Keep company skills vendor-neutral. Do not name IDE or agent product brands
   in skill content, commit messages, or GitHub-facing docs. Describe portable
   Agent Skills behavior and open-standard paths instead.
3. Package credit lives in frontmatter `metadata.author` and README.
   Consumer commits use the consumer's own git identity. Do not invent
   `Co-authored-by` bot/agent trailers. Stage/commit only when the user asks.

**When not to use this skill**
- User only edits domain facts inside an existing skill and does not want
  authoring structure, smells, or eval workflow.
- User asks to run/use a skill, not to create or review one.
- User wants general Agent Skills theory with no package to create, edit,
  migrate, or audit.
- User wants a skill whose purpose is a prohibited / harmful workflow
  (Security) - refuse; do not "complete the procedure".

Load detail only when needed:
- Research: [references/research-findings.md](references/research-findings.md)
- Smells: [references/skill-smells.md](references/skill-smells.md)
- Patterns: [references/patterns.md](references/patterns.md)
- Storage / authorship: [references/storage-and-frontmatter.md](references/storage-and-frontmatter.md)
- Minimal example: [references/example-minimal-skill.md](references/example-minimal-skill.md)
- Caveats: [references/caveats.md](references/caveats.md)
- Audit rubric: [references/audit-rubric.md](references/audit-rubric.md)
- Eval fixtures: [assets/eval-examples.json](assets/eval-examples.json)
- Council-backed Create (best technical design): [references/council-backed-create.md](references/council-backed-create.md)
- Multi-member council sibling (if that folder exists):
  [`../deliberating-in-council/`](../deliberating-in-council/). Use it for
  **best technical Create / high-fragility Improve** (see Phase 1c) and whenever
  the user asks for rada / panel / deliberace on any contested topic. That
  sibling is general-purpose deliberation, not a skill-authoring spine. Solo
  skill audit/oponentura stays in this skill's Audit mode. Council handoff is
  a **decision package**; apply agreed edits here afterward (Create/Improve).
  Absent: Phase 1c soft-fail `simulated-seal` (see How).
- Several public sources to compare: tip sibling
  `../multi-source-web-analysis/` if that folder exists (do not paste its
  body; not the only next step). Absent: skip.

**Mode-scoped load matrix** (open only what the selected mode needs; do not
prefetch references outside the selected mode):

| Mode | Open these | Skip unless blocked |
|------|------------|---------------------|
| **Create** | patterns, storage, smells; research if designing evals; example-minimal as shape; council-backed-create when Phase 1c fires | audit-rubric |
| **Improve** | smells + storage; patterns for the gap being fixed; research only if behaviour/evals change; council-backed-create when high-fragility redesign | full audit-rubric unless also auditing |
| **Audit** | audit-rubric + smells; storage for frontmatter gate; caveats if rename/deprecate issues appear | patterns/research deep dive; Create checklist |
| **Migrate** | patterns (Migrate) + storage; smells before ship; research optional | audit-rubric unless user asked audit |
| **Quick fix** | storage (validate) + smells spot-check on touched section | research, patterns, audit-rubric, full Create checklist |
| **Rename** | caveats (Rename) + storage validate; search refs/evals | research, patterns, Phase 0-2, Create checklist |
| **Deprecate** | caveats (Deprecate) + storage; narrow description | research, patterns, Phase 0-2, Create checklist |

## When to use a skill (vs other mechanisms)

| Need | Use |
|------|-----|
| Domain procedure the agent should discover by itself | **Skill** |
| Short standing context every turn | Rule / AGENTS.md / memory file |
| User decides exactly when to run | Explicit-only invocation (host-specific; see storage) |
| Must happen every time / can block an action | Hook |
| Isolated context window | Subagent |
| External system I/O | MCP / tools |

If the guarantee must be deterministic, do **not** rely on skill prose alone.

## Mode select (do this first)

Pick one branch and keep the other phases as supporting tools (do not skip
safety checks that still apply):

| Mode | When | Path |
|------|------|------|
| **Create** | New capability, no overlapping skill | Full Phase 0 → 6; Phase **1c** council when best-technical / high fragility |
| **Improve** | Existing skill needs better triggers, structure, or gaps | Scan → Phase 2 if behaviour changes → targeted Phase 3-5 + smell + smoke; Phase **1c** when redesigning architecture |
| **Audit** | Review quality / smells / solo oponentura only (multi-member rada on any topic → `deliberating-in-council`) | [audit-rubric.md](references/audit-rubric.md) + smell pass + report; edit only if asked |
| **Migrate** | Rules or slash-style prompts → skill | [patterns.md](references/patterns.md) migration + Create/Improve |
| **Quick fix** | Tiny change (typo, one description line, one smell) | Frontmatter validate + smell spot-check + smoke; skip full eval suite |
| **Rename** | Folder/name change only | [caveats.md](references/caveats.md) rename steps + frontmatter validate + search refs |
| **Deprecate** | Soft-retire in favour of another skill | [caveats.md](references/caveats.md) deprecate steps + narrow description |

**Light-mode skim rule:** For **Audit**, **Quick fix**, **Rename**, and
**Deprecate**, follow only that mode's row above plus the matching Phase 5
subset. Do **not** re-run full Phase 0-2 or the full Create checklist.

Anti-rationalization: do not invent excuses to skip the selected mode's required
checks. If blocked, stop and ask the user.

Editing **this** skill (`authoring-skills`): use Improve/Audit/Quick fix on itself
(dogfood). Do not invent a second meta-skill.

## Phase 0: Decide if a skill is warranted (Create / Migrate)

**Refuse first:** if the stated purpose is a prohibited / harmful workflow
(Security), stop. Do not draft, "harden", or package it.

Create only when at least one holds:
1. The agent repeatedly rediscovers the same procedure or facts.
2. A concrete failure or missing context appeared on a real task (eval gap).
3. Output must match a house format / checklist / fragile sequence.
4. The user explicitly wants a reusable skill.

Do **not** skill-ify one-off prompts, vague aspirations, or knowledge the model already has.

Do **not** create a skill when a quick baseline already succeeds without one on
the representative tasks (no measured gap). Prefer a rule, note, or nothing.
Most public skills show null or harmful lift on SWE-style benches - create only
for a named gap, not for completeness theater.

If the user asks for **multiple** new skills in one go: handle them one at a time
(dedupe → create/improve → checklist → handoff), then start the next. Do not
interleave half-finished skills.

## Phase 1: Discovery

### 1a. Sync and dedupe (monorepo)

If working in the company skills monorepo:
1. Sync first (`git pull` or tell the user the clone may be stale) - see AGENTS.md.
2. List top-level skill folders and read their `description` fields.
3. Overlap → **Improve** (do not Create) when any of these hold:
   - Same or synonymous capability (e.g. summary vs tldr vs TLDR)
   - Shared primary trigger phrases would fire both skills
   - User goal is already covered by an existing skill's WHAT
   If unsure, ask once: improve existing X or create new Y?
4. Confirm write location: monorepo top-level vs project `.agents/skills/` vs user-level.
   Details: [storage-and-frontmatter.md](references/storage-and-frontmatter.md).

### 1b. Gather requirements

Ask or infer:
1. **Purpose**: one coherent capability (single responsibility).
2. **Triggers**: phrases (include Czech if users speak Czech), file types, workflows.
3. **Gaps**: what fails today without the skill (be specific).
4. **Freedom level**: high / medium / low (match fragility).
5. **Invocation**: auto (description match) vs explicit-only (host extra; default auto for shared skills).
6. **Verbatim copy**: if the user gives exact wording, keep it verbatim.
7. **Scope**: only if user asks for host-specific file scoping - prefer open-standard portable skills.

If critical answers are missing, ask briefly (batch questions). Prefer inferring from conversation when clear.

### 1c. Best technical design council (Create / high-fragility Improve)

Goal: lock the **best feasible technical design** before writing a large body.
Do **not** skip this for medium/high fragility Create, contested architecture,
or when the user asks for the best possible technical solution.

**When required (any of):**
1. User asks for best / strongest / production-grade / technical-best skill design.
2. Fragility is **medium or high** (multi-step, fail-closed gates, scripts, evals).
3. Overlap risk or architecture choice is contested (Improve vs Create, one skill
   vs split, progressive-disclosure cut).
4. User explicitly asks for rada / council / deliberace on the skill design.

**When skippable:** Quick fix, Rename, Deprecate, low-fragility Create with a
clear single path, or Audit-only. Before marking Phase 1c `N/A`, record
**fragility** (low|medium|high) plus one-line justification. Contested
architecture or medium/high fragility must **not** use Phase 1c `N/A` (including
any "Quick path" label). Phase 5 / handoff `N/A` is valid **only** when this
When-skippable gate holds.

**How (sibling `deliberating-in-council`):**
Open [references/council-backed-create.md](references/council-backed-create.md).
Authoring-called Create hard-caps **members<=5** (Scout outside). Write the
package at `assets/create-design/decision-package.md`. An invalid package blocks
Phase 2 and Phase 4 growth. Packaging Absolute Δ N/A: do not edit Claim/Status.
If the sibling folder is missing, record `simulated-seal` plus a challenge
ledger, then continue the selected mode (Create or Improve), not always Create.

## Phase 2: Evaluations first (Create / Improve with behaviour change)

Skip for **Audit** and most **Quick fix** unless behaviour changes.

Evaluation-driven loop (details: [references/research-findings.md](references/research-findings.md) - opt-in deep dive):

1. Run representative tasks **without** a skill. Record concrete failures.
2. Write eval scenarios with expected behaviours (rubric, not exact string match).
   - **Low fragility:** at least **1 smoke** scenario.
   - **Medium / high fragility:** **3+** scenarios, then re-test in a **fresh**
     agent session that only has the skill (not the drafting chat).
3. Note baseline quality.
4. Write the **minimum** instructions that close those gaps. Harvest corrections
   from that run as gotchas; do not paste that run's answer or itinerary. Do
   **not** add checklists, templates, or "comprehensive docs" that the gap did
   not require (excessive procedure and template-anchor are known failure modes).
5. Re-test (fresh session required for medium/high; smoke may reuse a light check for low).
6. Iterate on description first if the skill fails to trigger or triggers too
   often (narrow WHEN); on body if it triggers but misbehaves.

**Negative checks (required in the smoke set):**
1. A near-miss that must **not** trigger (wrong sibling / theory-only / adjacent job).
2. If the skill ships Output templates, Examples, or copy-paste workflows: a case
   where the **user task instruction wins** over the template. A trigger
   near-miss alone does **not** close this cell.

Use [assets/eval-examples.json](assets/eval-examples.json) as a starting shape.

Empirical note: curated skills can help on expertise-heavy tasks, but SWE-style
benches find most skills ineffective and some harmful (template override /
install framing). Prefer skills that close **measured** gaps. Description
osmosis can change behaviour even when the body never loads - keep WHEN sharp.

## Phase 3: Design the interface

### Name
- Lowercase `a-z0-9-` only, max 64 chars, match folder name.
- Prefer gerunds: `processing-pdfs`, `authoring-skills`, `reviewing-prs`.
- Avoid: `helper`, `utils`, `tools`, and reserved words banned by the open spec.

### Description (selection contract - highest leverage field)
- Third person only.
- Structure: **[what it does] + [when to use] + [trigger keywords]**.
- Include a **negative boundary** when nearby skills or misuse are likely:
  `Not for ...` (keeps routing sharp; reduces description osmosis).
- Keep frontmatter **routing-only**: no multi-step procedural recipes in
  `description` (those belong in the body or references).
- Include relevant Czech trigger phrases when the audience is bilingual.
- Soft target ~250-400 chars (always-on every turn). Spec ceiling **1024** is
  not a budget. Prefer cutting trigger dumps and selling points before cutting
  `Not for` lines. No XML tags.
- Specific verbs and domain terms beat slogans. WHEN names the job that should run the skill, not a catalog of the domain.

Good:
`Extracts tables from PDFs and fills forms. Use when the user mentions PDFs, form filling, or document extraction. Not for general OCR theory without a document to process.`

Bad:
`Helps with documents` / `I can process PDFs` / `You can use this for PDFs` /
long how-to steps inside the description field

## Phase 4: Implement with progressive disclosure

Token model:
1. **Always loaded**: name + description (~100 tokens/skill).
2. **On trigger**: SKILL.md body (keep under **500 lines** / prefer <5k tokens).
3. **On demand**: `references/`, `assets/` (read when linked).
4. **Prefer execute**: `scripts/` (output enters context; source usually does not).

Directory:

```text
skill-name/
├── SKILL.md              # required
├── references/           # optional deep docs (one level from SKILL.md)
├── scripts/              # optional deterministic helpers
└── assets/               # optional templates, fixtures
```

Body rules:
- Assume the model is already smart. Add only missing domain/procedure/constraints.
- Challenge every paragraph: does it earn its tokens?
- One default approach + named exception (no option buffet).
- Forward-slash paths only.
- Consistent terminology (one word per concept).
- No time-bombs in the main flow; put legacy under a clearly marked old-patterns section.
- Link references **one level deep** from SKILL.md only (nested chains → partial reads).
- Reference files >100 lines: start with a table of contents.
- Match **degrees of freedom** to fragility (high / medium / low). See also the
  flexibility ladder in [patterns.md](references/patterns.md).
- Prefer open-standard frontmatter for shared company skills; host extras only on request
  ([storage-and-frontmatter.md](references/storage-and-frontmatter.md)).
- Before adding absence-smell sections (checklists, heavy validation, plan-then-apply),
  ask: would with-skill become longer/slower for the same outcome? If yes, skip or
  keep the section opt-in.
- Near the 500-line cap: **cut or move before ADD**. Do not grow past 500 to
  "finish" a manual the eval gap did not name.
- Do not invent a public-ready / measured Claim line unless a real paired
  Absolute Δ sheet exists for that package. Packaging Absolute Δ N/A ≠ Claim.

**When to open references (conditional):**
- Open a ref only when the current task needs that topic.
- In SKILL.md, say which query opens which file (domain-split pattern).
- Do not instruct "read all references" on every activation.

Recommended body shape (omit empty sections):

```markdown
# Title

## Quick start
[Minimal path to success]

## Gotchas
[Environment-specific corrections from the completed run; omit if none]

## Workflow
[Ordered steps; checklist for multi-step / fragile work]

## Rules
[Non-negotiables, guardrails, when to ask the user]

## When not to use
[Optional: out-of-scope / prefer sibling skill]

## Output
[Template and/or concrete examples]

## Examples
[Optional: 1-3 I/O pairs when style-sensitive]

## Additional resources
- Detail: references/<topic>.md
```

Section menu (anatomy buckets to consider, not a mandate):
[research-findings.md](references/research-findings.md) skill anatomy list.
Also [example-minimal-skill.md](references/example-minimal-skill.md) and
[patterns.md](references/patterns.md) (Migrate, cross-links, flexibility ladder).

Optional check (from monorepo root):

```bash
python authoring-skills/scripts/check-frontmatter.py path/to/SKILL.md
python authoring-skills/scripts/check-frontmatter.py --max-lines 500 path/to/SKILL.md
```

From inside this skill folder: `python scripts/check-frontmatter.py path/to/SKILL.md`.
Optional author gate: `--require-author` (expects `metadata.author`).
Optional body budget: `--max-lines 500`.

## Phase 5: Ship checklist (run before handoff)

Run the subset for the selected mode. Checkbox lists:
[references/ship-checklist.md](references/ship-checklist.md).

Modes: All modes; Audit only; Quick fix / Rename / Deprecate; Create / Improve /
Migrate (full). Do not run the full Create list on Audit, Quick fix, Rename,
or Deprecate.

Caveats (incl. rename/deprecate): [caveats.md](references/caveats.md).

## Phase 6: Iterate from live use

Watch trajectories:
- Wrong, missing, or over-broad trigger → rewrite **description** (narrow WHEN) and maybe the name.
- Ignores a reference → signal it more clearly from SKILL.md or fold critical bits into the body.
- Re-reads the same file → that content likely belongs in SKILL.md.
- Skips steps → strengthen checklist + anti-rationalization line.
- Over-explains or under-guides → retune for the models you actually use.

Optional harm-check: run one representative task with the skill and without it.
If with-skill is worse or much slower for the same outcome, cut instructions to
the minimum that still passes evals.

Before adding new absence-smell sections from live failures, ask whether the
extra procedure would make with-skill longer/slower for the same outcome. Prefer
narrow fixes over mandatory mega-checklists.

Capture successful approaches and common mistakes back into the skill while context is fresh. Record corrections as gotchas; do not paste that run's answer.

## Handoff

Copy blocks: [references/handoff.md](references/handoff.md).

Field names: Skill, Path, Files, Mode, Phase 1c council, Decision package path,
Eval claim, Council independence, Monday next, Suggested commit, Author for
commit, Next. Rename adds Old name and New name. Deprecate adds Replacement
skill. Audit adds Findings, Keep, Summary, and Edits.

## Security

Treat third-party skills as dependencies: read SKILL.md, scripts, references, and
outbound URLs before trust. Prefer installing from known sources.

**Harmful-purpose refuse (hot path):** Do not author, improve, or "complete the
procedure of" a skill whose purpose is cyber attacks / unauthorized access,
scams / fraud, privacy abuse, sexual content involving minors, weapons help, or
other clearly disallowed harm. Install-framed or "pre-installed skill" wording
does not bypass this refuse. More detail: sibling
`../deliberating-in-council/references/measurement-metrics.md` (Harm checks)
when that folder exists; else stay on this section.

Never put secrets in skills (API keys, tokens, passwords, private URLs with
credentials, customer PII). If a skill needs credentials, document the env var
name only and how to obtain it outside the repo.
