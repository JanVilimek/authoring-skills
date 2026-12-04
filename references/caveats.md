# Caveats and recovery

## Contents
- When skills hurt
- Name or folder conflicts
- Description problems
- Overlap with an existing skill
- Rename / deprecate
- Host-specific fields
- Access / sync problems
- Eval and smoke failures

## When skills hurt

Prefer no skill (or a narrower one) when:
- Baseline already succeeds without a skill on the target tasks
- With-skill is slower or fails more often than without (harm-check)
- Description is vague enough to steer unrelated work (osmosis)
- Body forces a heavy template/pipeline that fights the task prompt
- Mega-skill dumps multiple domains that should be separate skills
- Absence smells would add mandatory procedure for tiny adaptive tasks

## Name or folder conflicts

**Symptom:** folder exists, or `name` does not match folder, or name fails charset rules.

**Do:**
1. Prefer **Improve** the existing skill if the capability matches.
2. If truly new, pick a distinct gerund name; rename folder to match `name`.
3. Re-run frontmatter validate in [storage-and-frontmatter.md](storage-and-frontmatter.md).

## Description problems

**Symptom:** will not trigger, triggers too often, or exceeds 1024 chars.

**Do:**
1. Rewrite to third person WHAT + WHEN + keywords (add CZ if needed).
2. Cut slogans; keep concrete verbs and domain nouns.
3. Remove XML/HTML.
4. Smoke in a fresh session with 2-3 realistic prompts (including one Czech if bilingual).

## Overlap with an existing skill

**Symptom:** two skills could claim the same user request.

**Do:**
1. Stop Create.
2. Merge into the stronger skill (**Improve**) or sharpen both descriptions with
   explicit negative boundaries (`Not for ...`).
3. Do not ship near-duplicates.

## Rename / deprecate

**Rename**
1. Choose new `name` (charset rules); rename folder to match.
2. Update frontmatter `name`, any self-references, and eval fixtures
   (`assets/eval-examples.json` and any other fixtures that list the old name).
3. Search monorepo for old skill name in docs/other skills; update or note break.
4. Prefer `feat(new-name): rename from old-name` (or `chore`) after user confirms.
5. Handoff must include Old name / New name fields.

**Deprecate**
1. Do not delete immediately unless the user asks.
2. At top of SKILL.md body add: `Deprecated: use <other-skill> instead.` and why.
3. Narrow `description` WHEN so it rarely auto-triggers; point to replacement keywords.
4. Handoff must name the **Replacement skill**.
5. Remove in a later change after replacement is proven.

## Host-specific fields

**Symptom:** user or agent wants path scoping / explicit-only invocation on a
shared company skill.

**Do:**
1. Default: keep portable open-standard frontmatter only.
2. Add host extras only if the user explicitly asks; note that they may not
   transfer across runtimes. See [storage-and-frontmatter.md](storage-and-frontmatter.md).

## Access / sync problems

**Symptom:** cannot write, clone is behind, nested `.git` inside a skill folder.

**Do:**
1. Ask the user for access or correct path.
2. `git pull` / refresh before retrying.
3. Never commit a nested `.git` under a skill directory.

## Eval and smoke failures

**Symptom:** skill loads but agent ignores steps, or with-skill is worse than without.

**Do:**
1. Fix description if it never loads.
2. If it loads but misbehaves: shorten body; add checklist + anti-skip; move rare
   detail to references.
3. Run optional paired harm-check (with/without) on one task; keep only the
   minimum that still passes.

## Authorship / commit

**Symptom:** pressure to commit as bot or with co-author trailers.

**Do:** refuse bot authorship. Stage changes; use `vilimek.j@22hlav.cz` only if
the user asked for a commit. See storage authorship section.

## Secrets accidentally added

**Symptom:** key, token, password, or credentialed URL landed in a skill file.

**Do:**
1. Remove immediately from the working tree.
2. Tell the user to rotate the secret if it was ever real.
3. Replace with env-var documentation only.
4. Do not commit the secret; if already committed, user must scrub history.
