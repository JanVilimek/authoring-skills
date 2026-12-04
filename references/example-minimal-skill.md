# Example: minimal good skill

## Contents
- Good minimal skill
- What is wrong in common bad variants
- How to use this example

## Good minimal skill

Folder: `drafting-release-notes/`

~~~~markdown
---
name: drafting-release-notes
description: >-
  Drafts release notes from merged pull requests between two version tags.
  Use when cutting a release, updating a changelog, writing release notes,
  or when the user asks for poznamky k releasu / changelog.
metadata:
  author: vilimek.j@22hlav.cz
---

# Drafting release notes

## Quick start
1. Confirm the two version tags (or commit range).
2. Collect merged PR titles and labels in that range.
3. Group into Added / Changed / Fixed / Internal.
4. Write short user-facing bullets; omit empty groups.

## Rules
- Prefer user impact over implementation detail.
- Do not invent PRs or dates.
- If the range is ambiguous, ask once, then proceed.
- Do not skip grouping to dump a flat PR list unless the user asks for raw.

## Output

Use this shape:

    ## Added
    - ...

    ## Fixed
    - ...
~~~~

Why this works:
- Third-person description with WHAT + WHEN + EN/CZ keywords
- Single responsibility
- Short body; no option buffet
- Guardrail + ask-human
- Anti-skip line for the fragile step (grouping)

## What is wrong in common bad variants

1. **Vague description:** `Helps with releases.` → will not route reliably.
2. **First person:** `I can write your changelog.` → discovery POV problems.
3. **Option buffet:** lists five release-note styles with no default.
4. **No overlap check:** creating `writing-changelog` when this skill already exists.
5. **Padding quota:** forces 25 bullets even when there were three fixes.

## How to use this example

When authoring, copy the shape (frontmatter + quick start + rules + output),
not the release-notes domain. Replace triggers and steps with the user's domain.
