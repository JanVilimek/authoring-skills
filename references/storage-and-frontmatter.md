# Storage and frontmatter

## Contents
- Where skills live
- This company monorepo
- Sync before edit
- Commit authorship (required)
- Frontmatter (open standard)
- Optional host extras
- Never commit

## Where skills live

Follow the open Agent Skills layout: a directory named after the skill that
contains `SKILL.md`, plus optional `scripts/`, `references/`, `assets/`.

| Scope | Typical location | Who sees it |
|-------|------------------|-------------|
| Shared team / company | This repo: top-level `<skill-name>/` | Everyone with the repo |
| Project-local | `.agents/skills/<skill-name>/` (or the host's project skills dir) | Anyone using that project |
| Personal / user-level | Host user skills directory | Only that user |

Prefer company skills in **this monorepo** as top-level folders so they stay
portable across hosts that support the Agent Skills standard.

## This company monorepo

Per `AGENTS.md`:

```text
skills/
├── AGENTS.md
├── authoring-skills/
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── assets/
├── know-how-dump/
└── tldr-summary/
```

- One skill = one top-level folder matching `name` in frontmatter
- Do not nest a second `.git` inside a skill folder
- Commit message style: `feat(<skill-name>): ...`

## Sync before edit

Before creating or editing skills in the monorepo:

1. `git pull` (or warn the user that the local clone may be behind `origin`)
2. Re-list skill folders if the tree may have changed
3. Then write files

## Commit authorship (required)

For commits in this company skills repo:

- **Author email:** `vilimek.j@22hlav.cz` only
- **Author name:** use the user's preferred name with that email (e.g. Jan Vilimek)
- **Forbidden:** any `Co-authored-by:` trailer; bot/agent/automation as author or committer
- **Default delivery:** stage files and let the user commit/push
- If the user explicitly asks the agent to commit, set author via one-off git
  `-c user.email=vilimek.j@22hlav.cz` (and matching name) for that commit only.
  Do not rewrite global git config unless the user asks.

Example:

```bash
git -c user.name="Jan Vilimek" -c user.email="vilimek.j@22hlav.cz" commit -m "feat(skill-name): summary"
```

## Frontmatter (open standard)

Required (agentskills.io):

- `name` - lowercase, hyphens, max 64 chars, must match folder name
- `description` - WHAT + WHEN + keywords, max 1024 chars, third person, no XML

Optional:

- `license`
- `compatibility` - env requirements when needed
- `metadata` - string map (e.g. `author: vilimek.j@22hlav.cz`)
- `allowed-tools` - experimental

Example:

```yaml
---
name: reviewing-prs
description: >-
  Reviews pull requests against team standards. Use when reviewing PRs,
  examining diffs, or when the user asks for a code review.
metadata:
  author: vilimek.j@22hlav.cz
---
```

### Frontmatter validate (quick)

Manual:

- [ ] `name` matches folder; `^[a-z0-9]+(-[a-z0-9]+)*$`; length 1-64
- [ ] `description` non-empty; <= 1024 chars; no XML/HTML tags; third person
- [ ] description has WHAT + WHEN + trigger keywords (add CZ if bilingual audience)
- [ ] `metadata.author` set for company skills when known
- [ ] no em/en dash characters in the file

Script (prefer monorepo-root path so every skill uses the same checker):

```bash
python authoring-skills/scripts/check-frontmatter.py path/to/SKILL.md
```

From inside a skill that ships `scripts/check-frontmatter.py`:

```bash
python scripts/check-frontmatter.py path/to/SKILL.md
```

Optional author gate (company monorepo):

```bash
python authoring-skills/scripts/check-frontmatter.py path/to/SKILL.md --require-author
```

`--require-author` fails if `metadata.author` is missing. Default runs stay
lenient so personal/project skills without author still validate.

## Optional host extras

Some agent hosts add extra frontmatter, for example:

- file path scoping (only surface the skill on matching files)
- explicit-only invocation (user must call the skill by name)
- UI badge fields

These are **not** part of the portable open standard core. For **shared company
skills**, prefer `name` + `description` + `metadata` only. Add host-only knobs
only when the user explicitly asks for a host-specific skill, and document them
as host-specific in the skill body or a short note.

## Never commit

- Secrets, tokens, private URLs with credentials
- Nested `.git` directories inside skill folders
- Vendor product marketing names in skill text (keep content tool-agnostic)
- Commits authored by bots or with `Co-authored-by` trailers
