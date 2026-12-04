# Handoff copy blocks

Fill the block for the selected mode.

**Create / Improve / Migrate / Quick fix** (after file changes):

```text
Skill: <name>
Path: <repo-relative path>/
Files: <list>
Mode: create | improve | migrate | quick fix | rename | deprecate
Phase 1c council: sibling-done | soft-fail-simulated-seal | N/A (<fragility_why>)
Decision package path: <path or N/A>   # required when Phase 1c fired
Eval claim: packaging_Absolute_Delta_N/A | measured_post_ship | deferred | waived(<quote>)
Council independence: parallel | simulated-seal | N/A
Monday next (when Phase 1c done): Who | Does what | Path | Done when | First action today
Suggested commit: feat(<name>): <summary>
Author for commit: consumer/org identity (no Co-authored-by bot trailers)
Next: review diff; commit/push yourself unless you asked the agent to commit
```

**Rename**

```text
Mode: rename
Old name: <old>
New name: <new>
Path: <new-folder>/
Files: <list>
Frontmatter + refs/evals updated: yes | notes
Suggested commit: feat(<new>): rename from <old>
Author for commit: consumer/org identity (no Co-authored-by bot trailers)
```

**Deprecate**

```text
Mode: deprecate
Skill: <name>
Replacement skill: <other-skill>
Description narrowed: yes
Deprecated banner in body: yes
Suggested commit: chore(<name>): deprecate in favour of <other-skill>
Author for commit: consumer/org identity (no Co-authored-by bot trailers)
```

**Audit** (report only unless user asked to edit):

```text
Mode: audit
Target: <path>/SKILL.md
Findings:
- [severity] <title> - evidence: <path:lines> - fix: <one line>
Keep:
- <working section or strength to preserve>
Summary: <n critical / important / nice>
Edits: none | applied after approval
```
