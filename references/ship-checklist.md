# Ship checklist

Run the subset for the selected mode before handoff. Do not run the full
Create list on Audit, Quick fix, Rename, or Deprecate.

**All modes**
```text
- [ ] Mode chosen
- [ ] Harmful-purpose refuse considered (Security); stop if purpose is disallowed
- [ ] Synced / pull considered (or N/A)
- [ ] Frontmatter validate if SKILL.md changed (script or manual)
- [ ] No vendor product names in edited text
- [ ] No secrets in skill files
- [ ] Authorship: consumer/org git identity by default; no Co-authored-by bot trailers; upstream credit ≠ consumer identity
```

**Audit only**
```text
- [ ] Follow audit-rubric.md passes
- [ ] Smell pass + frontmatter validate
- [ ] Report with evidence paths + Keep list
- [ ] No edits unless user asked
```

**Quick fix / Rename / Deprecate**
```text
- [ ] Only intended files touched
- [ ] Smell spot-check on touched section
- [ ] Smoke if description/triggers changed
- [ ] Rename: old name searched and updated; Deprecate: replacement named
```

**Create / Improve / Migrate** (full)
```text
- [ ] Monorepo scanned for overlap (or N/A)
- [ ] Phase 1c council-backed design done (or N/A only if When-skippable: low fragility + fragility_why; never N/A for medium/high or contested); decision package keep-list + P0 applied
- [ ] Decision package file at assets/create-design/decision-package.md (or N/A low-fragility); grep shows required ## headings; Design cells filled (incl. harm_cells when execute_commands not N/A; no high+N/A_packaging illegal pair; no medium/high+smoke_1 illegal pair); every P0 has Done when; Absolute Δ matches eval plan (N/A vs measured); packaging N/A did not rewrite Claim/Status
- [ ] Single responsibility; name matches folder
- [ ] Description: third person; WHAT+WHEN+keywords; WHEN is the job, not a domain catalog; negative boundary if needed; bilingual if needed; routing-only (no procedure recipes); prefer ~250-400 chars (1024 ceiling)
- [ ] Scripts vs prose affirmed in Design cells (prose-only | borrow-checker | new-scripts | hook-not-skill)
- [ ] SKILL.md under 500 lines; details delegated; cut/move before ADD near the cap
- [ ] References one level deep; TOC on long refs; conditional "when to open"
- [ ] One default tool/approach (not an option buffet)
- [ ] Freedom level matches fragility
- [ ] Forward-slash paths; consistent terms; no dated main-path advice
- [ ] Medium/high fragility: progress tracking, anti-skip line, and validate→fix→revalidate when the workflow needs them (not optional theater on low-fragility smoke)
- [ ] Destructive/batch work plans to a file + validates before apply when applicable
- [ ] Guardrails + when to ask the human + when-not-to-use
- [ ] Scripts: deps documented, useful errors, constants justified (if scripts exist)
- [ ] Location correct - see storage-and-frontmatter.md
- [ ] Fresh-session smoke: near-miss must not trigger; if templates/Examples/Output exist, task instruction wins over template (trigger near-miss alone does not close that cell)
- [ ] Smell pass done - see skill-smells.md
- [ ] Measured behaviour claim: paired Absolute Δ or Absolute Δ N/A labeled packaging-only (no invented public-ready Claim)
```
