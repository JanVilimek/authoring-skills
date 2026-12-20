# authoring-skills

A skill that writes other skills, without turning every urge into a bloated
`SKILL.md`.

This package treats a skill as a software artefact: a clear interface, a thin
body, evals before prose, and a smell check before ship. Create, Improve,
Audit, Migrate, Rename, Deprecate, Quick fix. One mode at a time.

Use it when you are building or fixing a reusable skill package. Skip it for
theory essays, for running someone else's skill, or for packaging a harmful
workflow.

## Install

Drop this folder into your Agent Skills directory. The folder name must match
`authoring-skills`. Open `SKILL.md` and pick a mode.

Optional frontmatter check:

```bash
python scripts/check-frontmatter.py path/to/SKILL.md
python scripts/check-frontmatter.py --max-lines 500 path/to/SKILL.md
```

## How to steer it

| Say this | Mode |
|----------|------|
| "Create a skill for …" | **Create** |
| "Improve this skill" | **Improve** |
| "Audit this skill" | **Audit** |
| "Migrate this rule into a skill" | **Migrate** |
| Typo or one-line description fix | **Quick fix** |
| Rename or soft-retire | **Rename** / **Deprecate** |
| Multi-member review of a contested design | Sibling `deliberating-in-council` if present |

## Recipes

**New skill from a real gap**

```text
Create a skill for extracting tables from PDFs.
Baseline without a skill fails on merged cells. Keep SKILL.md under 500 lines.
```

**Improve triggers that misfire**

```text
Improve the description on skills/foo so it stops stealing bar tasks.
Keep WHAT + WHEN + Not for.
```

**Solo quality pass**

```text
Audit skills/foo for skill smells and progressive disclosure.
Keep-list first. Edit only if I ask.
```

## What you get

A portable skill folder: `SKILL.md`, optional `references/`, `scripts/`, and
`assets/`. Mode checklists. Smell vocabulary. Eval-first loop. Harmful purpose
refuse on the hot path.

## License

MIT.
