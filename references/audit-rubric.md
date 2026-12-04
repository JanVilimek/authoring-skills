# Audit rubric (multi-pass)

Use in **Audit** mode (and optionally after Create/Improve). Report findings;
edit only if the user asks.

## Contents
- Passes
- Severity
- Report shape
- Stop conditions

## Passes

Run in order. Keep existing content unless a smell forces a rewrite request.

1. **Spec / routing** - `name` matches folder; description third person; WHAT + WHEN +
   keywords; length limits; no XML; bilingual triggers if audience needs them;
   negative boundary when nearby skills compete; no procedural recipes in frontmatter.
2. **Skill smells** - [skill-smells.md](skill-smells.md) presence + relevant absence smells.
   Not every absence smell applies; skip items that would lengthen/slow the same outcome.
3. **Progressive disclosure** - body under ~500 lines / prefer <5k tokens; refs one level
   deep; rare detail delegated; no fake/broken links; conditional "when to open" for refs.
4. **Utility / harm** - check for:
   - rigid quotas that force padding
   - **template anchoring** (skill template overrides task-specific instructions)
   - missing when-not-to-use / negative boundary
   - **mandatory verification** or heavy pipelines on tiny tasks
   - **mega-skill** (exhaustive / multi-domain dump that should be split)
   - **description osmosis** risk (vague always-on description that steers unrelated work)
   - broken or dangling reference paths
5. **Security** - scan `scripts/`, outbound network calls, and credential handling:
   no secrets in files; env-var names only; unaudited third-party scripts called out;
   surprise downloads / shell that exfiltrate data flagged critical.
6. **Company gate** - vendor-neutral text; authorship metadata; no secrets; overlap with
   siblings; AGENTS.md commit rules respected in handoff advice.
7. **Consensus** - drop false positives; rank remaining fixes P0/P1/P2; say what is
   already strong (do not propose deleting working sections without cause). Include a
   **Keep:** list in the handoff.

## Severity

| Level | Meaning |
|-------|---------|
| critical | Will not trigger, unsafe, or ships secrets / bot authorship advice |
| important | Likely wrong routing, overlap, missing guardrails, broken links |
| nice | Clarity, examples, bilingual polish, checklist ergonomics |

## Report shape

Use the Audit handoff template in `SKILL.md` (Findings + **Keep:**). Each finding
needs evidence path and a one-line fix. Include a short keep list so the author
does not rip out good structure.

## Stop conditions

- User asked audit-only → stop after report.
- Only nice findings → optional polish; do not block ship.
- critical/important → list fixes; apply when user says to repair.
