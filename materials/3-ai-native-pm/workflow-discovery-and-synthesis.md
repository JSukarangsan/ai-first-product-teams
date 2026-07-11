# Workflow: Discovery and Synthesis

The discovery workflow is where AI-native PMs see the biggest single time savings — and where the failure mode is most dangerous. The tools are fast enough to give you false confidence. Forty interviews synthesized into a coherent theme map in two hours looks authoritative. It might be right. It might miss the one thread that changes everything.

The AI-native discovery workflow isn't faster research. It's **more research, faster** — with the PM's judgment concentrated at the point where it actually matters.

---

## The old workflow: 40 hours → insight deck

Traditional discovery ran something like this: conduct 8-12 user interviews (scheduling alone: 3-4 days), transcribe or review recordings (6-8 hours), manually code themes (8-10 hours), write up synthesis (4-6 hours), build insight deck for stakeholders (4-6 hours), present and discuss. Total: 5-8 weeks from kick-off to insights.

The bottleneck wasn't the interviews — it was the translation work between raw input and usable output. The PM became a transcription and synthesis machine, with strategic judgment jammed into the last 10% of the process.

---

## The new workflow: synthesis → judgment → decision

**Step 1: Data collection (unchanged in structure, expanded in scope)**

Interviews still happen. But the raw input set is larger. You're not limited to 10 interviews when synthesis takes 2 hours instead of 40 — you can cover 30-50 data sources: interview transcripts, support tickets, NPS responses, Slack feedback threads, app store reviews, competitor reviews on G2. The PM's judgment goes into deciding what data sources matter, not into transcribing them.

**Step 2: Synthesis prompt (30-60 minutes)**

The PM writes a synthesis brief for Claude — not just "summarize these interviews" but a structured prompt that directs the analysis:
- What themes to look for (problem areas, workarounds, emotional signals)
- What to ignore (noise, off-topic feedback, one-off complaints)
- What format the output should take (theme map, quote collection, pain point ranking)
- What the PM already knows (don't re-tell me what I briefed in; tell me what's new)

The quality of this prompt determines the quality of the output. This is the judgment input — done before the AI runs, not after.

**Step 3: AI synthesis (2-4 hours, unattended)**

Claude processes the inputs and produces: a theme map with supporting quotes, a pain point ranking, unexpected signals that don't fit the expected narrative, and a summary of what the data doesn't say (gaps in the coverage).

The multi-source synthesis is the AI's advantage. A PM manually reviewing 50 data sources would flatten and average them. The AI can hold all of them simultaneously and surface patterns that only appear across the full set.

**Step 4: PM validation pass (1-2 hours)**

This is the irreplaceable part. The PM reviews the synthesis against their direct knowledge:
- Does this match what I heard? Any quotes taken out of context?
- What did the AI miss that was obvious in the room?
- Which insights are strategically significant vs. operationally interesting?
- What does this mean for the roadmap specifically?

The output of this pass is not a revised synthesis document — it's a set of decisions. The synthesis is evidence; the decisions are the PM's job.

**Step 5: Strategic commentary (30-60 minutes)**

The PM writes the "so what" layer: three sentences on what this means for the product direction, what it confirms, what it challenges, and what the next decision point is. This is what goes to stakeholders — not the synthesis itself.

---

## Running parallel agents for multi-perspective analysis

One of the most powerful patterns from the ccforpms framework: instead of a single synthesis pass, run parallel agents with different analytical lenses simultaneously.

**How it works:**

Run the same interview transcripts through three separate prompts in parallel:

1. **The problem analyst:** "Identify the core user problems. What's preventing users from accomplishing their goal? What are the workarounds they've built? Don't editorialize — stick to what the data says."

2. **The pattern challenger:** "What in this data contradicts the conventional assumptions about this user segment? What should surprise us? Where is the synthesis likely to be wrong?"

3. **The competitive interpreter:** "Given these user problems, where are competitors most vulnerable? What would a competitor who read this data do differently in the next 6 months?"

Each agent produces a different output. The PM's job is to triangulate — where do all three agree? Where do they diverge? The divergence is usually where the strategic insight lives.

This takes an additional 30-60 minutes of PM time to set up and interpret. It routinely catches things a single synthesis pass misses.

---

## What AI can't do: deciding what the research means for your product

The synthesis tells you what users said. It tells you patterns and themes and pain points. It does not tell you:

- Which pain points your team can actually solve in the next cycle
- Which insights fit your product's current strategic direction vs. require a pivot
- Which users are worth solving for (not all feedback is equal)
- What the tradeoffs are between solving problem A vs. problem B given current constraints
- Whether the research is telling you to build something new or fix something existing

These decisions require context the AI doesn't have: your company's strategy, your team's capabilities, your technical constraints, your competitive position, your revenue model. No synthesis framework, no matter how good, can substitute for the PM who holds all of this simultaneously.

The failure mode is PM-as-synthesis-reviewer rather than PM-as-strategist. The AI produces a beautiful synthesis. The PM validates it and sends it to stakeholders. Everyone nods. Nobody makes a decision. Three months later, the research is still sitting in Notion and the roadmap reflects whatever the loudest stakeholder wanted.

The synthesis is not the deliverable. The decision is.

---

## Tooling

**Primary synthesis tool:** Claude (claude.sonnet-4-6 or claude-opus-4-6 for complex synthesis). Upload transcripts directly or paste in chunks. Use Projects to maintain context across sessions.

**Research aggregation:** NotebookLM for multi-source synthesis with citation tracking. Useful when you need to cite specific sources in the output (legal, regulatory, or stakeholder contexts where provenance matters).

**Competitive intelligence:** Perplexity for real-time web synthesis. Set up recurring searches for competitor releases, pricing changes, and review sentiment. Output feeds the weekly synthesis agent.

**Automated weekly synthesis:** Build a lightweight agent (Claude with a weekly trigger) that pulls from: new support tickets (Zendesk/Intercom export), app store reviews (weekly), competitor news (Perplexity), and produces a 1-page weekly brief for the PM's Monday morning review. Setup: 3-4 hours. Time saved: 3-4 hours/week ongoing.

<!-- [NEEDS JON: Specific tool stack you've used in client engagements — especially the Cursor for PMs transcript references the Cursor-for-PMs approach. Any specific synthesis prompts that work particularly well from direct experience?] -->

---

## Success metrics for this workflow

- **Time from data collection to insight document:** Target <2 days (vs. 2-3 weeks traditional)
- **Data coverage:** 30+ sources per synthesis (vs. 8-12 interviews traditionally)
- **Decisions produced per synthesis cycle:** At least 1 concrete prioritization decision (not just "insights to explore")
- **PM review time on AI synthesis:** 1-2 hours per synthesis cycle — if it's taking more, the prompt quality needs work
