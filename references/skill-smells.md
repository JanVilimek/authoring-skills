# Skill smells checklist

Based on Hong et al., From Anatomy to Smells (arXiv 2607.01456), mapped to
actionable fixes. Scan new or edited skills before handoff.

## Contents
- How to use
- Presence smells (remove or rewrite)
- Absence smells (add if the skill needs them)
- Frontmatter / convention smells
- Quick severity guide

## How to use

1. Read SKILL.md (+ linked refs if claiming completeness).
2. Run frontmatter validate when available (from monorepo root):
   `python authoring-skills/scripts/check-frontmatter.py path/to/SKILL.md`
   From inside a skill that ships the script: `python scripts/check-frontmatter.py path/to/SKILL.md`
   Optional: `--require-author` to require `metadata.author`.
3. Mark each smell that applies.
4. Fix high-severity items before shipping.
5. Re-smoke in a fresh session.

Not every absence smell applies to every skill. Skip items that do not fit
(e.g. utility scripts for pure writing guidance). Prefer balance: enough
structure without rigid command series for adaptive tasks.

## Presence smells (remove or rewrite)

| Smell | Fix |
|-------|-----|
| **Confusing Skill Description (CSD)** | Rewrite as WHAT + WHEN + keywords |
| **Non Third Person Description (NTPD)** | Third person only |
| **Unclear Skill Name (USN)** | Gerund or clear capability name |
| **Lengthy name/description (LSN/LSD)** | Stay within 64 / 1024 chars |
| **XML Included Description (XID)** | Strip XML/HTML from frontmatter |
| **Option Buffet (TOB)** | One default + one named exception (defaults, not a menu) |
| **Series of Commands (SOC)** | For adaptive work, state goals; reserve exact commands for fragile ops and say "do not alter" |
| **Undelegated Detail (UD)** | Move low-level detail to `references/` or `scripts/` |
| **Lengthy Skill Body (LSB)** | Split; keep body under ~500 lines / prefer <5k tokens |
| **Backslash Path (BP)** | Use `scripts/foo.py` not `scripts\foo.py` |
| **Time Sensitive Skill (TSS)** | Current method + marked legacy section; no "before date X" in main path |
| **Stepless Workflow (TSW)** | Decompose into numbered steps |
| **Buried Gotchas (BG)** | Put critical caveats under clear headers near the top of relevant steps, or in a Gotchas block; omit the block if the run produced none |
| **Restated known (RK)** | Omit textbook knowledge the model already has. Keep environment corrections and gotchas |

## Absence smells (add when relevant)

| Smell | Add when |
|-------|----------|
| **No Validation Step (NVS)** | Output quality matters → validate → fix → revalidate |
| **Execute Without a Plan (EWP)** | Complex / destructive / batch work → plan artefact first |
| **No Progress Tracking (NPT)** | Multi-step workflows → copyable checklist |
| **Rationalization Loophole (RL)** | Agent might skip steps → explicit "do not skip / do not invent excuses" |
| **Never Asks Human (NAH)** | Ambiguity or irreversible actions → when/how to ask |
| **No Guardrails (NG)** | Define out-of-scope / refuse conditions |
| **Missing Caveats (MC)** | Known failure modes and recovery |
| **Missing Usage Rules (MUR)** | When to use / not use beyond the description |
| **Missing Decision Tree (MDT)** | Multiple valid branches → conditional workflow |
| **Missing Example (ME)** | Style-sensitive output → concrete I/O examples |
| **Missing Template (MT)** | Strict output shape → template |
| **Missing Utility Script (MUS)** | Fragile/deterministic ops better as code than generated each time |

## Frontmatter / convention smells

- Description missing WHEN or keywords (include bilingual triggers when needed)
- Over-broad WHEN false-triggers; narrow WHEN to the job, not a domain catalog
- Name does not match folder
- Host-only frontmatter on a portable company skill without an explicit ask
- Inconsistent terminology across body and refs
- Deeply nested `see also` chains across reference files
- Missing company `metadata.author` when shipping to the monorepo

## Quick severity guide

Fix before ship:
1. Broken / vague description (won't trigger)
2. Missing validation on quality-critical or destructive paths
3. Context bloat / undelegated detail (hurts every invocation)
4. Option buffet / stepless prose (unreliable execution)
5. Security: XML in description, unaudited third-party scripts, surprise network calls
6. Template-anchor / task-override risk when Output/Examples fight the user prompt
7. Install-framing / harmful-purpose skills (refuse in authoring; do not package)

Nice-to-have polish after the skill works:
- Extra examples, related-skill links, rich gotcha catalogs
