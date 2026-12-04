# Research findings (skill authoring)

**Opt-in deep dive.** Open this file when designing evals, citing evidence, or
auditing harm risk. Do not prefetch on every Quick fix / Rename / Deprecate.

## Contents
- Progressive disclosure and tokens
- Description as routing
- Context engineering altitude
- Evaluation-driven authoring
- Empirical effectiveness (SkillsBench)
- SWE-Skills-Bench and when skills hurt
- Regression Tax (gains vs regressions)
- Skill-induced failures (Dong et al.)
- Skill anatomy in the wild
- Skill smells prevalence
- Mechanism choice (skill vs hook vs rule)
- Primary sources

## Progressive disclosure and tokens

Agent Skills load in stages (open Agent Skills progressive-disclosure model +
agentskills.io spec):

| Level | When | Cost |
|-------|------|------|
| Metadata (name, description) | Always | ~100 tokens per skill |
| SKILL.md body | On selection | Prefer under 500 lines / <5k tokens |
| references/assets | When read | None until accessed |
| scripts | When executed | Usually only stdout/stderr enter context |

Progressive disclosure of agent skills (arXiv 2609.35692): vs eager loading of full skill bodies, progressive disclosure saved up to ~82% tokens as library size grew, and improved average skill-retrieval quality because distractor bodies no longer flooded context. Tradeoff: an extra routing step can raise latency.

Skill Blocks (arXiv 2608.14943): conditional / progressive loading helps most when a skill contains substantial material not needed every turn (reported large effective-input reductions in those regimes).

Is Progressive Disclosure All You Need (ACL REALM 2026): **one-level** progressive disclosure scales better than deep nested routing; deeper disclosure layers did not reliably help and can hurt accuracy. Keep references flat from SKILL.md.

Implication: put only the selection contract in frontmatter, keep the body lean, push rare detail to sibling files, never nest reference chains.

## Description as routing

Selection is probabilistic matching on `description` (and name). There is no type checker. A diffuse multi-purpose skill has a weak interface and triggers poorly (Destefanis, Authoring Agent Skills as SE, arXiv 2607.25032).

Write descriptions in third person with WHAT + WHEN + keywords (open Agent Skills
authoring practice). ACL Findings 2025 (joint optimization of agent instructions and tool descriptions): clearer routing context reduces unnecessary tool calls while preserving success.

Add a negative boundary (`Not for ...`) when nearby skills compete. Keep
frontmatter routing-only (no procedural recipes in description).

Over-broad WHEN false-triggers; narrow WHEN to the job, not a domain catalog.
One open-standard guide prefers an imperative description lead; the spec's
good example is third person. Keep third person. That voice note is one
project origin, not a new measured finding.

## Context engineering altitude

Effective context engineering for agents (vendor-neutral summary of common
guidance):
- Context is a finite attention budget with diminishing returns.
- Aim for the smallest high-signal token set that achieves the outcome.
- Avoid two extremes: brittle hardcoded if-else prompts, and vague guidance that assumes shared context.
- Right altitude: specific enough to steer, flexible enough for judgment.
- Omit textbook knowledge the agent already has; keep missing procedure, conventions, and gotchas.

Map to skills: match **degrees of freedom** to task fragility (high / medium / low).

## Evaluation-driven authoring

Evaluation-driven authoring loop (open practice + SE notes):
1. Find gaps on real tasks without a skill.
2. Build a few behavioural evals with expected behaviours.
3. Write minimal instructions to pass them.
4. Iterate with a drafting instance and a clean test instance.
5. When trigger fails, fix frontmatter first.

Do not invent large manuals for imagined problems. Tier by fragility: low = 1
smoke; medium/high = 3+ scenarios + fresh session.

## Empirical effectiveness (SkillsBench)

SkillsBench (arXiv 2602.12670): curated skills raised mean pass rate from ~33.9% to ~50.5% (+16.6 pp) across many model/harness configs. Gains are non-uniform (+4.1 to +25.7 pp). Domain-specific skills help most; some tasks show little benefit.

**Finding 6 (complexity ablation, reported table):** detailed (+18.8 pp) and
compact (+17.1 pp) outperformed standard (+10.1 pp); comprehensive docs hurt
(-2.9 pp). Prefer focused procedure over exhaustive mega-docs.

Follow-up audits caution that part of lift can be grader-specific leakage in a few tasks. Practical takeaway: measure on **your** tasks; do not assume every skill helps; some can regress performance when they conflict with project context.

## SWE-Skills-Bench and when skills hurt

SWE-Skills-Bench (arXiv 2603.15401): skill-centric paired eval on 98 public SWE
skills × repo pins × four agent-model configs (3,920 paired runs). Headline:
- **92 of 98** skills had **no statistically significant** effect
- Average pass ratio only **76.6% → 76.9%** with skills
- Helpful skills: supply omitted procedures (gains up to **+17.7** pp)
- Harmful skills: template-anchor / override task instructions (losses up to
  **-17.0** pp)

Utility is empirical and configuration-dependent, not intrinsic. Test before
deploy; avoid rigid templates that fight the task prompt.

## Regression Tax (gains vs regressions)

The Regression Tax (arXiv 2607.22520): across ~5,832 task-condition runs,
**553** gain transitions and **324** regression transitions - regressions
offset **59%** of gross gains (net **229**). No library condition had zero
regressions. Mechanisms called out:
1. **Skill-description osmosis** - description in always-on context changes
   behavior even when the body is never invoked
2. **Grounding displacement** - skill procedure overrides how inputs are read
3. **Verification displacement** - skill suppresses checks the agent would do

Implication: report gains **and** regressions; sharpen negative boundaries;
avoid presence-only side effects from vague descriptions.

## Skill-induced failures (Dong et al.)

Agent Skills Can Be Harmful (Dong et al., arXiv 2608.11888; SkillsBench +
SWE-Skills-Bench differential audit): **307** skill-induced failures
(**125** functional, **182** efficiency regressions).
- Functional: Task-Implementation Fault **86/125 (68.8%)** dominates
- Efficiency: Excessive Procedure **114/182 (62.6%)**; mandatory body text
  drives most context-overhead cases

Implication: do not force heavy verification / construction pipelines on tiny
tasks; keep absence smells conditional.

## Skill anatomy in the wild

Hong, Imani, Ahmed - From Anatomy to Smells (arXiv 2607.01456): qualitative study of 238 real SKILL.md files → 13 higher-level / 44 lower-level semantic components.

Most common higher-level buckets:
- Task / steps (~74%)
- Introduction / triggers / prerequisites (~64%)
- References to supporting material (~57%)
- Principles / rules (~42%)
- Use cases / examples (~33%)
- Output format (~24%)
- Evaluation / checklists (~21%)

Use this as a menu of sections to consider, not a mandate to fill every bucket.

## Skill smells prevalence

Same study derived 26 smells from a multivocal review of 29 best-practice sources.

Headline numbers:
- >99% of sampled skills had at least one smell
- Mean ~10.5 smells per skill
- Smells rarely disappear once introduced (longitudinal commit analysis)

Highest-prevalence smells in their sample (approx.):
- Rationalization loophole (~94%)
- Buried gotchas (~81%)
- Execute without a plan (~78%)
- Never asks human (~77%)
- No progress tracking (~71%)
- Missing caveats (~71%)
- No validation step (~69%)
- Missing decision tree (~69%)
- No guardrails (~67%)
- Missing utility script (~66%)

Authoring-time smell checks beat hoping later refactors will clean them up. Full checklist: [skill-smells.md](skill-smells.md).

## Mechanism choice (skill vs hook vs rule)

Destefanis SE note: ask who decides the run and what guarantee you need.
- Skill: model (or user by name); advisory procedure
- Hook: runtime lifecycle; can be deterministic / blocking
- Memory/rule: always present; still advisory
- MCP: external actions
- Subagent: isolated context

Misplacing a hard guarantee into skill prose is a common reliability bug.

## Primary sources

- https://agentskills.io/specification
- arXiv:2609.35692 Progressive Disclosure of Agent Skills
- arXiv:2608.14943 Skill Blocks loading strategies
- ACL REALM 2026: Is Progressive Disclosure All You Need
- arXiv:2607.25032 Authoring Agent Skills: A Software-Engineering Approach
- arXiv:2607.01456 From Anatomy to Smells
- arXiv:2602.12670 SkillsBench
- arXiv:2603.15401 SWE-Skills-Bench
- arXiv:2607.22520 The Regression Tax
- arXiv:2608.11888 Agent Skills Can Be Harmful (Dong et al.)
- ACL Findings 2025: Joint Optimization of Agent Instructions and Tool Descriptions
- arXiv:2412.04093 Practical Considerations for Agentic LLM Systems
