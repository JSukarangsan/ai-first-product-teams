# Context Infrastructure for PMs

Most teams miss the most important part of AI adoption: the infrastructure that makes AI useful.

AI tools are widely available and roughly equivalent. The competitive advantage isn't which model you use — it's the organizational context that feeds it. Teams that invest in context infrastructure get AI outputs that are specific, accurate, and strategically grounded. Teams that don't get generic outputs that require heavy revision and erode trust in the tools.

The PM is the natural owner of this infrastructure. The PM has cross-functional visibility, owns the written artifacts that capture team knowledge, and is the person most affected when AI outputs are wrong.

---

## The PM is the team's context engineer

Context engineering is the discipline of curating and structuring organizational knowledge so AI systems can use it reliably. It's not documentation. Documentation is for humans — it's written to be read once. Context engineering is for AI — it's written to be retrieved repeatedly and used as input.

The difference matters practically. A traditional product brief tells the story of a feature decision. A context-engineered brief provides: the problem statement in a format that feeds a PRD generation prompt, the relevant background that prevents the AI from making wrong assumptions, the constraints (technical, business, regulatory) that the AI needs to respect, and the related decisions that establish the pattern.

When a PM writes this way, every artifact is double-purpose: it communicates to humans and feeds the team's AI workflows. The overhead doesn't double — it shifts. The PM writes the same artifacts but writes them in a way that serves both audiences.

Over time, the context compounds. More context → better AI outputs → better decisions → clearer context documentation → even better AI outputs. Teams that start this flywheel in 2025 will be operating at a qualitatively different level in 2026.

---

## The brief as infrastructure (not a document, a live feed)

The project brief is the most important piece of context infrastructure the PM maintains. Not as a document that gets written once at project kickoff — as a live feed that reflects the current state of the project's context.

**What the brief contains:**

- **Problem statement:** Specific, user-grounded, updated as understanding develops
- **Target user:** Who we're building for, and who we're explicitly not building for
- **Success metrics:** How we'll know if this worked (measurable, time-bounded)
- **Constraints:** Technical, business, regulatory, resource — anything that bounds the solution space
- **Decisions made:** A running log of decisions and their reasoning (this prevents re-litigation)
- **Open questions:** What we don't know yet, who owns resolving each question
- **Related context:** Links to relevant past PRDs, customer research, competitor analysis

**How it gets used:**

Every time the PM prompts AI for project-related work — synthesis, PRD sections, stakeholder updates — they include the brief as context. The AI output reflects the current state of the project, not a generic understanding of the problem.

The brief also gets used by designers, engineers, and other PMs working on related problems. When it's well-maintained, it eliminates the "catch me up on where we are" conversation. The answer is always in the brief.

**Who maintains it:**

The PM. Updating the brief is not a separate task — it's part of every decision cycle. When a decision is made, the PM adds it to the decisions section (2 minutes). When a new constraint surfaces, it goes in the constraints section (1 minute). When research produces a new insight, it goes in the problem statement or open questions (5 minutes). The brief is never done; it's always current.

---

## CLAUDE.md: the PM owns this

`CLAUDE.md` is the system-level context file for Claude Code — the file that tells Claude who this team is, what they're building, and how they work. In projects that use Claude Code for development, this file shapes every AI interaction in the codebase.

The PM should own the CLAUDE.md, not because it's a technical artifact, but because it encodes product context. The CLAUDE.md answers: What is this product? Who is it for? What are the design principles? What decisions have been made about scope and approach? What should Claude not do?

A well-written CLAUDE.md means every engineer on the team gets Claude outputs that reflect the product's direction, not generic best practices. A missing or stale CLAUDE.md means engineers are prompting without context — getting technically correct code that doesn't fit the product.

**What belongs in the product CLAUDE.md:**

- Product description and target user (2-3 sentences each)
- Core design principles and constraints
- Key technical decisions (what stack, what patterns, what's out of scope)
- Link to the current brief and decisions log
- AI behavior instructions: what the team wants Claude to do by default, what to avoid

**Keeping it current:**

CLAUDE.md should be reviewed quarterly and updated when major decisions change. The PM is responsible for initiating these reviews. This takes 30-60 minutes per quarter.

---

## The decisions log: what it is, how to maintain it, why it prevents meetings

The decisions log is the PM's highest-leverage context investment because it solves the most expensive recurring problem in product teams: re-litigating settled questions.

**What a decisions log entry looks like:**

```
## 2026-03-22: Mobile-first over responsive web

Decision: New features ship mobile-first. Responsive web is a constraint but not the primary
design surface.

Why: 73% of active users are on mobile. Three consecutive quarters of web feature requests
have come from <10% of the user base. Engineering estimated 40% more time per feature to
build parity — not justified by usage data.

What was considered: Build responsive web simultaneously (rejected: capacity), delay mobile
features to build web parity first (rejected: user impact), build web-only (rejected:
product direction).

Who decided: Product + Design + Engineering leads in March planning session.

Conditions for revisiting: Web traffic exceeds 30% of active sessions, or enterprise segment
(web-primary) exceeds 25% of revenue.
```

This entry takes 5-10 minutes to write. It eliminates every future meeting that starts with "I thought we decided to build for web too."

**How AI helps maintain it:**

After any significant product meeting, paste the meeting notes into Claude with: "Extract decisions made in this meeting and format them as decisions log entries. Include: what was decided, why, what was considered and rejected, and any conditions for revisiting." The PM reviews and approves. The habit is established with half the friction.

**Where to keep it:**

Notion works well — it's searchable, linkable, and accessible to stakeholders without access to the codebase. Engineers who use Claude Code can reference it via the CLAUDE.md link. The decisions log doesn't need to live in the same place as the code; it needs to be findable by everyone who makes decisions.

---

## Context debt: what happens when you skip this

Context debt accumulates when teams skip the investment in context infrastructure. The symptoms are recognizable: AI outputs that require heavy revision, engineering teams building the wrong thing, repeated meetings that re-litigate the same questions, new team members who take months to understand the product's direction.

The root cause is the same: the context exists in people's heads, not in structured artifacts that AI and new team members can access.

**The compounding problem:**

Context debt is worse than technical debt because it grows in proportion to team size and project age. A 5-person team with no context infrastructure can function because everyone knows everything. The same team at 15 people has lost 60% of the context in informal communication, and every AI interaction reflects this — outputs are generic because the context that would make them specific doesn't exist.

**The missed leverage:**

Teams without context infrastructure are getting 20-30% of the value of their AI tools. The AI is producing generic outputs based on what it knows generally about product development. The team's specific context, hard-won through months of customer research and strategic decisions, isn't feeding the AI. They're leaving the majority of the potential value on the table.

**Diagnosing context debt:**

Ask these five questions:
1. Can a new PM understand the product's current direction from written artifacts alone, without asking anyone?
2. Can Claude produce a relevant PRD section without the PM writing multiple paragraphs of context first?
3. When a decision is revisited in a meeting, is the original decision and reasoning findable in under 2 minutes?
4. Do engineers who use Claude Code get outputs that reflect the product's design principles without explicit prompting?
5. When a new stakeholder needs to understand the roadmap, is there something to send them?

If the answer to any of these is "no," there's context debt to address.

---

## Quick audit: 5 questions to assess your team's context infrastructure

Run this audit now. Each "no" is a starting point.

**1. Does your team have a CLAUDE.md (or equivalent system context file)?**
If no: Write one. Takes 2-3 hours the first time. Template in the artifacts section.

**2. Do you maintain a decisions log with at least the last 90 days of decisions?**
If no: Start one today. Backfill the last 3 major decisions from memory. Let AI fill in the structure from meeting notes.

**3. Is there a current project brief for your highest-priority initiative?**
If no: Write the brief before the next planning session. Use the template in the artifacts section.

**4. Can anyone on the team find the reasoning behind the top 5 most significant product decisions from the last year without asking someone?**
If no: The decisions log is incomplete. The answers exist somewhere — in email threads, Slack messages, Notion pages. Extract and standardize.

**5. When you prompt AI for project-related work, does your prompt include the brief and any relevant decisions?**
If no: This is the fastest-leverage change. Start including the brief every time. Watch the output quality difference.

The team that answers "yes" to all five is running a context infrastructure that compounds. Every AI interaction is grounded. Every new team member ramps faster. Every meeting focuses on new decisions rather than reconstructing old ones.

<!-- [NEEDS JON: Any specific examples from client engagements where context debt was causing visible problems — and what the impact was when it got addressed? The more specific, the better. This section is strong on framework but could use a real case.] -->
