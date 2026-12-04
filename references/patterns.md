# Authoring patterns

## Contents
- Gotchas near the top
- Workflow + checklist
- Feedback loop
- Template
- Examples (I/O pairs)
- Conditional workflow
- Migrate rules / slash prompts → skill
- Cross-linking related skills
- Plan-then-validate
- Domain-split references
- Degrees of freedom
- Flexibility ladder (additive)
- Conditional reference loading
- Script bundling

## Gotchas near the top

Put critical caveats under clear headers **near the top** of the relevant step
(or under a short "Gotchas" block early in the body). Do not bury failure modes
at the end of a long reference. See also Buried Gotchas in
[skill-smells.md](skill-smells.md). Omit textbook restatements the model
already knows. Keep corrections from the completed run in this block.

## Workflow + checklist

Use for multi-step procedures. Give an ordered list and a checklist the agent
can copy and tick.

```markdown
## Deploy workflow

Copy and track:

- [ ] Step 1: Run preflight
- [ ] Step 2: Deploy staging
- [ ] Step 3: Smoke test
- [ ] Step 4: Promote

**Step 1: Run preflight**
`python scripts/preflight.py`
Only continue on exit 0.
```

## Feedback loop

Use when quality depends on checking an artefact.

```markdown
1. Produce the artefact
2. Validate: `python scripts/validate.py out/`
3. If fail: fix from the error, re-validate
4. Proceed only when validation passes
```

Works with a doc checklist as the "validator" when no script exists.

## Template

Use when output shape must be consistent.

Strict:

```markdown
ALWAYS use this structure:

# Title
## Summary
## Findings
## Next actions
```

Flexible: offer a default and allow justified adaptation.

## Examples (I/O pairs)

Prefer 2-3 concrete examples over abstract style adjectives.

```markdown
**Input:** ...
**Output:** ...
```

## Conditional workflow

```markdown
1. Pick branch:
   - New file? → Creation workflow
   - Edit existing? → Editing workflow
2. Creation workflow: ...
3. Editing workflow: ...
```

If branches are large, put each in its own reference file and link from SKILL.md.

## Migrate rules / slash prompts → skill

Use when the user has standing rules or named prompts that should become a skill
(EN: migrate skill; CZ: migrovat skill / migrace skillu).

1. Read the source rule/prompt. Extract: purpose, triggers, must-keep verbatim lines.
2. Decide destination:
   - Repeated procedure / discoverable by description → **Skill**
   - Must be present every turn and short → keep in AGENTS.md / memory file
   - Must be deterministic every time → Hook (not skill prose alone)
3. Write `description` from the old trigger phrases (third person WHAT + WHEN +
   keywords; bilingual if the audience is CZ/EN).
4. Move procedure into SKILL.md; put long reference material in `references/`.
5. Add negative boundary if another skill is nearby (`Not for ...`).
6. Set `metadata.author: vilimek.j@22hlav.cz` for company monorepo skills.
7. Do not delete the old rule until the user confirms the skill triggers in a fresh session.

## Cross-linking related skills

When two skills cooperate (e.g. summary vs full dump):

1. Give each a sharp WHAT and an explicit `Not for ...` boundary.
2. In the body, link the sibling by folder name once (`See also: tldr-summary`).
3. Do not embed the sibling's full instructions (token waste + drift).
4. Prefer Improve + boundaries over a third overlapping skill.
5. Narrow each skill's WHEN to its job. An over-broad WHEN false-triggers a sibling.

## Plan-then-validate

For batch or destructive changes:

1. Write a structured plan file (JSON/YAML/Markdown table).
2. Validate the plan with a script or explicit checklist.
3. Apply only after validation passes.

## Domain-split references

When domains are mutually exclusive (finance vs sales schemas):

```text
references/
  finance.md
  sales.md
  product.md
```

SKILL.md lists which file to open for which query so the agent loads one domain.

## Degrees of freedom

| Level | Form | When |
|-------|------|------|
| High | Heuristics | Many valid approaches |
| Medium | Template / parameterized script | Preferred pattern, some variation |
| Low | Exact command | Fragile, consistency-critical |

Analogy: open field vs narrow bridge with cliffs.

## Flexibility ladder (additive)

Microsoft-style control ladder (map onto high / medium / low above). Prefer the
loosest level that still keeps outcomes reliable:

| Ladder rung | Agent freedom | Authoring cue |
|-------------|---------------|---------------|
| **Intent** | Highest | Goals + constraints; agent chooses method |
| **Guided** | Medium-high | Preferred approach + named exception |
| **Scaffolded** | Medium | Template / checklist; fill-in variation OK |
| **Scripted** | Low | Exact commands / scripts; "do not alter" |

Do not climb to Scripted for adaptive writing tasks. Do not stay at Intent when
a fragile sequence must not drift.

## Conditional reference loading

When a skill has substantial material not needed every turn:

1. Keep the hot path in SKILL.md.
2. Link one ref per mutually exclusive domain or rare procedure.
3. In SKILL.md, say **when** to open each file (query → path).
4. Do not say "read all references first."

Cross-link related skills without embedding their bodies (see Cross-linking).

## Script bundling

Prefer bundled scripts when:
- Operation is deterministic and repeated
- Generated code would waste tokens or drift
- Validation must be reliable

Document: how to run, dependencies, whether to **execute** vs **read as reference**.
Handle errors inside the script; justify magic constants.
