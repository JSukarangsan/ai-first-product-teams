# Anti-Patterns

The PM anti-patterns with AI aren't about using the wrong tool or not knowing the right prompts. They're about fundamentally misunderstanding where the leverage is — and where the responsibility still sits with the human.

These patterns appear consistently across teams at different stages of AI adoption. Naming them is useful because they all look reasonable from the inside.

---

## Treating AI as personal productivity (not team leverage)

The most common anti-pattern: the PM uses AI to write their own tickets faster, synthesize their own research faster, draft their own status updates faster. Individual productivity improves 20-30%. The team's workflows don't change.

This feels like success. The PM is saving time. But the leverage model is wrong.

The PM's job is not to be individually productive — it's to make the team productive. When the PM's AI adoption is entirely personal, the team is still running old workflows. Design is still waiting for the PM to finish writing specs. Engineering is still waiting for the PM to manually review and prioritize tickets. Stakeholders are still waiting for the PM to build deck updates.

The AI-native PM's first question isn't "how do I use AI in my work?" It's "which of our team's workflows have the highest ROI if we redesign them for AI?" These are different questions and they produce different outcomes.

The tell: if the PM is the only person on the team who talks about how much AI they're using, it's individual productivity. If the team's delivery cadence, research quality, or spec completeness has measurably improved — that's team leverage.

---

## Skipping the context investment

Teams that skip context infrastructure get mediocre AI outputs. They prompt generically. The AI responds generically. The PM revises heavily. The team concludes "AI requires too much cleanup to be worth it."

The problem is almost never the AI. It's the lack of context.

A PRD generated from a well-structured brief with 6 months of product context will require 30 minutes of PM review. A PRD generated from "write a PRD for a user authentication feature" will require 3 hours of PM rewriting. These are not equivalent situations, but teams that experience the second conclude that AI doesn't work for PRD generation.

The irony: teams that skip context investment because it feels like overhead end up doing more work than teams that invest in it. The revision cycles from context-poor AI outputs cost more time than building the infrastructure would have.

**The specific skip that costs the most:** Not maintaining a decisions log. Teams that don't track decisions in writing spend 15-20% of meeting time re-litigating settled questions. The same AI tools that could be eliminating this overhead are instead being used to help prepare for meetings that shouldn't need to happen.

<!-- [NEEDS JON: Specific client example of context debt in action — what it looked like, what it cost, what changed when the team addressed it] -->

---

## Abdicating judgment (accepting AI output uncritically)

The inverse of the individual productivity trap: the PM who delegates too much. AI generates a PRD; the PM reviews it for 10 minutes and sends it. AI generates a synthesis of user interviews; the PM forwards it to stakeholders as "the research findings." AI generates a prioritized roadmap; the PM presents it as "the plan."

This looks like efficiency. It's actually skill erosion and organizational risk.

**The skill erosion problem:** PRD writing, research synthesis, and roadmap prioritization are the skills that make a PM valuable. Using AI to generate these without engaging the judgment muscle means the PM stops developing the skills that justify their role. After 12 months of critical AI review, the PM is better at problem framing and strategic judgment. After 12 months of passive AI acceptance, the PM is an AI output reviewer.

**The organizational risk:** AI outputs are plausible. They're formatted correctly, use the right vocabulary, and cover the expected ground. This makes it easy to accept wrong outputs. The PRD that misses a critical constraint looks like a PRD. The research synthesis that over-weights recency looks like a synthesis. The PM who doesn't apply judgment won't catch these, and the team will build to the wrong spec.

**The signal to look for:** If your edit pass on AI-generated artifacts takes less than 20-30 minutes, you're either generating very short artifacts or not applying enough scrutiny. A thorough judgment pass on a full PRD takes 1-2 hours. That time is not overhead — it's the PM doing the job.

---

## Prompt chaos: every PM prompting differently, no shared context

In teams where AI is used ad hoc — different PMs prompting differently, no shared context files, no documented prompt patterns — the outputs are inconsistent and the learning doesn't compound.

One PM has figured out that including the last three decisions in every PRD prompt produces significantly better first drafts. Another PM on the same team is still prompting generically. The team produces AI-assisted work at two different quality levels and nobody knows why.

**The compounding failure:** The PM who found the better approach doesn't document it. There's nowhere to put it. The knowledge sits in one person's workflow and never transfers. The next time someone joins the team, they start from zero.

**What this costs in aggregate:** If five PMs each spend 30 minutes independently figuring out how to prompt Claude for competitive analysis, the team has spent 2.5 hours producing five different approaches. If one PM figures it out, documents it, and shares it — the team spends 1 hour total and everyone has a better approach.

Shared context and shared prompts are the team-level version of the individual PM's context library. They make the entire team's AI outputs more consistent and spare everyone the redundant learning investment.

**The fix:** A shared "how we use AI" document — not a policy, a practical reference. Specific prompts that work, the context that should go in every product-related AI interaction, the formats that produce useful output for the team's specific workflows. Updated by whoever discovers something that works.

---

## The "AI-first PM" who can't ship (over-automating, under-deciding)

The rarest but most interesting anti-pattern: the PM who has become so interested in AI workflow design that they've stopped shipping product.

This PM has a beautiful synthesis workflow. Their briefings are AI-generated and polished. Their decisions log is comprehensive. Their context infrastructure is exemplary. And the product hasn't moved in two months because every decision goes through an increasingly elaborate analysis framework.

AI lowers the cost of analysis dramatically — which means teams that don't manage this actively will produce more analysis than they can act on. The synthesis workflow runs every week and produces 15 insights. The PM reviews all 15 and wants to investigate 6 of them further before making a decision. The "further investigation" produces 12 more insights. The decision isn't made.

**The root cause:** Mistaking analysis infrastructure for decision-making. Analysis is preparation for a decision; it is not the decision. The AI-native PM who has great analysis infrastructure but doesn't convert it into decisions is building better and better preparation for calls they never make.

**The signal:** If a synthesis report is running every week and has never directly caused a roadmap change, the synthesis isn't connected to decision-making. If product reviews are primarily used to discuss what was learned rather than to make decisions, the operating model has slipped into analysis-mode.

**The correction:** Every synthesis cycle produces exactly one prioritized decision. Every product review ends with a decision logged. The analysis infrastructure serves the decision cadence — not the other way around.

<!-- [NEEDS JON: 2-3 additional anti-patterns from direct experience. These could be from client work or from observing PM teams. The most credible anti-patterns are specific enough that a PM reading them recognizes a colleague or themselves.] -->

<!-- [NEEDS JON: The "what PMs get wrong" section was called out specifically as the most important section for credibility in the original source material. These five are the framework version — Jon's version would be more textured, more specific, possibly more uncomfortable. If any of these are wrong from direct experience, correct them.] -->
