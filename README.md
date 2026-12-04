# authoring-skills

A skill that writes other skills - without turning every urge into a bloated
`SKILL.md`.

Most public Agent Skills do almost nothing on hard software tasks. Some hurt.
This package treats a skill as a **software artefact**: clear interface, thin
body, evals before prose, smell checks before ship. Create, Improve, Audit,
Migrate, Rename, Deprecate, Quick fix - one mode at a time.

Use it when you are building or fixing a reusable skill package. Skip it for
theory essays, for running someone else's skill, or for packaging a harmful
workflow.

## Install

Drop this folder into your Agent Skills directory. Folder name must match
`authoring-skills`. Open `SKILL.md` and pick a mode.

Optional frontmatter check:

```bash
python scripts/check-frontmatter.py path/to/SKILL.md
python scripts/check-frontmatter.py --max-lines 500 path/to/SKILL.md
```

## How to steer it

| Say this | Mode |
|----------|------|
| "Create a skill for …" / "vytvoř skill" | **Create** (Phase 0→6; Phase 1c council when high fragility) |
| "Improve this skill" / "uprav skill" | **Improve** |
| "Audit this skill" / solo oponentura | **Audit** |
| "Migrate this rule into a skill" | **Migrate** |
| Typo / one-line description fix | **Quick fix** |
| Rename or soft-retire | **Rename** / **Deprecate** |
| Multi-member rada on contested design | Sibling `deliberating-in-council` if present (not required) |

## Recipes

**New skill from a real gap**

```text
Create a skill for extracting tables from PDFs.
Baseline without a skill fails on merged cells. Keep SKILL.md under 500 lines.
```

**Improve triggers that misfire**

```text
Improve the description on skills/foo so it stops stealing bar tasks.
Keep WHAT + WHEN + Not for. Prefer ~250-400 characters.
```

**Solo quality pass**

```text
Audit skills/foo for skill smells and progressive disclosure.
Keep-list first. Edit only if I ask.
```

**High-fragility Create (design before body growth)**

```text
Best technical design for a skill that does X.
Run Phase 1c (council-backed) before writing a large SKILL.md.
```

## What you get

A portable skill folder: `SKILL.md`, optional `references/`, `scripts/`,
`assets/`. Mode-scoped checklists. Smell vocabulary. Eval-first loop. Harmful
purpose refuse on the hot path. Template-vs-task smoke when you ship copy-paste
workflows.

## Honesty note

Skill smells and progressive disclosure come from open Agent Skills practice
and published benches (see `references/research-findings.md`). This package
does not invent the genre. It packages the fail-closed authoring loop:
minimum instructions, disclosure budgets, and no fake "public-ready" claim
without a paired Absolute Δ.

Optional sibling tips (soft-fail if absent): `deliberating-in-council` for
multi-member design councils; `multi-source-web-analysis` for open-web
evidence packs. Neither is required to run this skill.

## License

MIT. Author: Jan Vilímek.
