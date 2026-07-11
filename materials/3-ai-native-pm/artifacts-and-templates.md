# Artifacts and Templates

These are the working artifacts for the AI-native PM. Not frameworks to admire — tools to use. Each one is designed to serve two purposes simultaneously: communicating to humans and feeding the team's AI workflows.

Use them as starting points. Adapt to your team's context, cadence, and tool stack.

---

## 1. Context Brief Template

The context brief is the foundation of everything else in this section. It's the document that feeds your AI workflows, orients new team members, and prevents the "catch me up" conversation. It's never done — it's always current.

**When to use it:** At the start of every significant initiative. Update continuously as context changes.

**What makes it different from a regular brief:** It's structured for AI retrieval, not human reading. Each section uses consistent format so AI systems can extract specific information reliably.

---

```markdown
# Context Brief: [Feature/Initiative Name]

**Last updated:** [Date]
**PM owner:** [Name]
**Status:** [Discovery / Shaping / Building / Shipped]

---

## Problem statement

[1-2 sentences. Specific, user-grounded. Write it as if you're explaining it to Claude without any other context.]

**User:** [Who experiences this problem]
**Situation:** [When/where they encounter it]
**Friction:** [What specifically goes wrong]
**Current workaround:** [What they do instead]

---

## Why now

[Why is this worth solving this quarter vs. deprioritizing? Specific data or strategic context. This is the section AI will never write for you.]

---

## Success metrics

| Metric | Baseline | Target | Timeline |
|---|---|---|---|
| [Primary metric] | [Current value] | [Goal] | [By when] |
| [Secondary metric] | [Current value] | [Goal] | [By when] |

---

## Constraints

- **Technical:** [Specific architectural, performance, or integration constraints]
- **Business:** [Budget, resource, timeline, or contractual constraints]
- **Regulatory:** [Any compliance or legal constraints]
- **Scope:** [What this explicitly does not include]

---

## Decisions made

| Date | Decision | Reasoning | Decided by |
|---|---|---|---|
| [Date] | [What was decided] | [Why — 1-2 sentences] | [Who] |

---

## Open questions

| Question | Owner | Due |
|---|---|---|
| [Specific question] | [Name] | [Date] |

---

## Related context

- **Previous related work:** [Links to past PRDs, research, or decisions]
- **Research:** [Links to relevant user research or competitive analysis]
- **Competitors:** [How competitors solve this problem, if relevant]
- **Design:** [Links to relevant design files or prototypes]
```

---

## 2. AI-Native PRD Template

Structured for ticket generation and downstream AI workflows, not just human reading. The formatting choices are intentional — consistent structure enables the ticket generation workflow to produce reliable output.

**When to use it:** After shaping, before sharing with engineering. Generate the first draft from Claude using this template + the context brief.

**Generation prompt (paste this + the context brief into Claude):**
> "Generate a PRD using the template below. Use the context brief as your primary source. Do not add features or requirements not in the brief. Flag open questions rather than making assumptions. For edge cases, only include ones you can infer from the problem statement and constraints — do not speculate."

---

```markdown
# PRD: [Feature Name]

**Status:** Draft | Review | Approved
**Author:** [PM name]
**Last updated:** [Date]
**Engineering review:** [Date of kickoff]

---

## TL;DR

[2-3 sentences. What this does, who it's for, why we're building it now. Written for an engineer who hasn't seen the context brief.]

---

## Problem

[The problem statement from the context brief, expanded with any additional context from research or customer conversations.]

**User impact:** [Specific, measurable description of how this problem affects users today]
**Business impact:** [Why this matters for the product/company]

---

## Goals

**We will know this succeeded when:**
- [ ] [Specific, measurable outcome 1]
- [ ] [Specific, measurable outcome 2]
- [ ] [Specific, measurable outcome 3]

**Non-goals (explicitly out of scope):**
- [Thing 1 we are not building]
- [Thing 2 we are not building]

---

## User stories

[Each story follows: As a [user type], I want to [action], so that [outcome].]

### Must have (P0)
- As a [user], I want to [action], so that [outcome].
  - **Acceptance criteria:** [Specific, binary conditions for done]

### Should have (P1)
- As a [user], I want to [action], so that [outcome].
  - **Acceptance criteria:** [Specific, binary conditions for done]

### Nice to have (P2)
- As a [user], I want to [action], so that [outcome].
  - **Acceptance criteria:** [Specific, binary conditions for done]

---

## Edge cases and error states

| Scenario | Expected behavior |
|---|---|
| [User has zero items] | [What the UI shows] |
| [Network error mid-action] | [Error state, retry behavior] |
| [User lacks permission] | [Error message, next action] |

---

## Technical notes

[PM-visible constraints the engineering team should know. Not implementation decisions — those belong to engineering. This section contains: known dependencies, performance requirements, integration constraints, data requirements.]

---

## Design requirements

[What design needs to specify. Not the design itself — the requirements design needs to address. Link to relevant design files once available.]

---

## Open questions

| Question | Impact | Owner | Due |
|---|---|---|---|
| [Question] | [Blocks what?] | [Name] | [Date] |

---

## Decisions log

| Date | Decision | Reasoning |
|---|---|---|
| [Date] | [What was decided in this spec] | [Why] |

---

## Resources

- Context brief: [link]
- Research: [link]
- Design file: [link]
- Related PRDs: [links]
```

---

## 3. Workflow Design Canvas

A one-page template for designing or auditing any PM workflow. Use this when a workflow is consuming too much time, producing inconsistent output, or hasn't been examined since before AI tools were available.

**When to use it:** Quarterly workflow audit. Before building a new workflow from scratch. When a team member complains that a process takes too long.

---

```markdown
# Workflow Design Canvas: [Workflow Name]

**Date:** [Date]
**Owner:** [PM name]

---

## Current state

**Trigger:** [What starts this workflow?]
**Steps (in order):**
1. [Step 1] — [Time: X hours] — [Owner: Name]
2. [Step 2] — [Time: X hours] — [Owner: Name]
3. [etc.]

**Total time:** [Hours] over [Days]
**Frequency:** [Daily / Weekly / Monthly / Per-initiative]
**Current pain points:** [What's slow, inconsistent, or manual?]

---

## AI opportunity assessment

For each step, assess:

| Step | Automatable? | AI tool | PM time before | PM time after |
|---|---|---|---|---|
| [Step 1] | ✅ / 🔄 / ❌ | [Tool] | [X hrs] | [Y hrs] |
| [Step 2] | ✅ / 🔄 / ❌ | [Tool] | [X hrs] | [Y hrs] |

**Legend:** ✅ = fully automatable, 🔄 = AI-augmented (human-in-loop), ❌ = stays human

---

## Redesigned workflow

**New trigger:** [Same or different?]
**New steps:**
1. [Step 1] — [Time: X hours] — [Owner: Name / AI] — [Tool]
2. [Step 2] — [Time: X hours] — [Owner: Name / AI] — [Tool]

**Context required:** [What context does the AI need to run this? Where does it live?]
**Human review point:** [Where does the PM make the judgment call?]

**New total time:** [Hours] over [Days]
**Time savings:** [Hours saved per cycle] × [Frequency] = [Hours/month]

---

## Implementation

- [ ] Write/update the context brief for this workflow
- [ ] Build and test the prompts
- [ ] Run a pilot cycle with PM review of all outputs
- [ ] Document the workflow and share with team
- [ ] Set a review date to evaluate quality and adjust

**Review date:** [4-6 weeks from implementation]
```

---

## 4. Skills Assessment Rubric

For self-assessment, team hiring, or performance evaluation. Covers the skills that matter for the AI-native PM — both the new ones and the evolved versions of traditional PM skills.

**When to use it:** Annual skill assessment. Hiring evaluation. Identifying development priorities.

---

```markdown
# AI-Native PM Skills Assessment

**Name:** [Name]
**Date:** [Date]
**Assessed by:** [Self / Manager / Peer]

---

## Scoring guide
- **1 — Not started:** Minimal exposure, not part of current practice
- **2 — Developing:** Using occasionally, still learning fundamentals
- **3 — Proficient:** Consistent use, produces reliable outputs, can teach the basics
- **4 — Advanced:** Strong track record, handles complex cases, coaches others
- **5 — Expert:** Defines best practice for the team, thought leader in this area

---

## New skills (didn't exist before AI)

### Context engineering
*Building and maintaining the information infrastructure the team's AI runs on*

| Skill | Score (1-5) | Evidence | Development priority |
|---|---|---|---|
| Maintains a current context brief for active initiatives | | | |
| Writes artifacts that serve both human and AI audiences | | | |
| Owns and updates team CLAUDE.md / system context files | | | |
| Maintains a decisions log with consistent entries | | | |

### Workflow design
*Architecting processes that assume AI exists*

| Skill | Score (1-5) | Evidence | Development priority |
|---|---|---|---|
| Can map current workflow and identify AI automation opportunities | | | |
| Has redesigned at least one team workflow for AI | | | |
| Measures workflow impact (time savings, quality delta) | | | |
| Documents and shares workflow designs with team | | | |

### AI output review
*Knowing when to accept, edit, or reject AI-generated work*

| Skill | Score (1-5) | Evidence | Development priority |
|---|---|---|---|
| Reviews AI outputs for missing strategic context | | | |
| Catches factual errors and wrong assumptions in AI drafts | | | |
| Maintains appropriate skepticism without excessive revision | | | |
| Can articulate what AI consistently misses in their workflows | | | |

### Prompt fluency
*Getting useful output from AI tools consistently*

| Skill | Score (1-5) | Evidence | Development priority |
|---|---|---|---|
| Maintains a personal prompt library for common PM tasks | | | |
| Uses context briefs and background as prompt inputs | | | |
| Runs multi-perspective / parallel agent prompts | | | |
| Iterates on prompts to improve output quality | | | |

---

## Evolved skills (existed before, work differently now)

### Strategic synthesis
*Now applied to AI-generated summaries rather than raw data*

| Skill | Score (1-5) | Evidence | Development priority |
|---|---|---|---|
| Converts AI-generated synthesis into clear decisions | | | |
| Identifies gaps and errors in AI-produced analysis | | | |
| Adds strategic interpretation the AI can't provide | | | |

### Stakeholder communication
*Now prototype-driven rather than deck-driven*

| Skill | Score (1-5) | Evidence | Development priority |
|---|---|---|---|
| Uses prototypes in product reviews instead of static decks | | | |
| Generates AI-assisted briefings with strong PM framing | | | |
| Conducts decisions-first roadmap reviews | | | |

### Prioritization
*Now assisted by AI pattern detection, anchored by human judgment*

| Skill | Score (1-5) | Evidence | Development priority |
|---|---|---|---|
| Uses AI to surface prioritization data; makes the call themselves | | | |
| Can articulate why AI-recommended prioritization is or isn't correct | | | |

---

## Unchanged skills (still the core job)

| Skill | Score (1-5) | Evidence |
|---|---|---|
| Problem framing — writes clear, specific, user-grounded problem statements | | |
| Strategic judgment — makes confident calls with incomplete information | | |
| Cross-functional relationships — trusted by design, engineering, and leadership | | |
| User empathy — has direct exposure to users, not just synthesized feedback | | |

---

## Summary

**Strongest areas:** [Top 2-3 skills]
**Development priorities:** [Top 2-3 skills to improve]
**Recommended next steps:** [Specific actions for the next 90 days]
```

<!-- [NEEDS JON: Review the skills rubric against your direct experience of what separates strong AI-native PMs from average ones. Are the right skills included? Are the descriptions accurate? Any skills missing that you've seen matter in practice?] -->
