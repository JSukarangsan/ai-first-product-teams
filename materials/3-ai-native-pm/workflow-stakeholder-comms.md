# Workflow: Stakeholder Communication

Stakeholder communication has always been one of the PM's highest-leverage activities and one of its biggest time drains. The AI-native PM doesn't just make communication faster — they change the format entirely.

The three shifts that matter most: prototype over deck, AI-generated briefings with PM framing (not AI framing), and async decisions infrastructure that replaces the sync meetings that consume 30% of a PM's week.

---

## Prototype over deck

The most important stakeholder communication change isn't AI — it's format. The deck is a translation artifact. The PM translates product thinking into slides, stakeholders translate slides back into product thinking, and something gets lost in both translations.

Working prototypes eliminate the double translation. A stakeholder who can click through a flow understands the proposal in two minutes. A stakeholder who reads a 20-slide deck spends 20 minutes and still asks "what does the button look like?"

**How AI enables this shift:**

Before AI, prototype-not-deck was aspirational advice that required engineering time most PMs didn't have. With Claude Code, Cursor, and V0, a PM can produce a working prototype in hours. The bar isn't production code — it's a working demonstration of the decision being made.

The typical prototype for a product review is 4-6 screens, all the happy path, interactive enough to click through the main flow. This takes 2-4 hours with Claude Code starting from a design brief. Compare that to a 20-slide deck that takes 6-8 hours to produce.

The prototype isn't just faster. It produces better decisions. Stakeholders react to what they see, which is more accurate feedback than what they imagine from a description.

**When to still use decks:**

Executive summaries for context-setting (not decision-making). Regulatory or compliance reviews where documentation format is required. Strategic proposals where the argument structure matters more than the visual demonstration. Historical documentation after decisions are made.

The default in product reviews should be prototype. The deck should be the exception that requires justification.

---

## AI-generated briefings: what to trust, what to rewrite

Pre-meeting briefings — status updates, roadmap context, background for new stakeholders — are high-volume, low-differentiation work that AI handles well. The PM's job shifts from writing them to framing them.

**The workflow:**

1. Provide Claude with the raw inputs: decisions log excerpts, sprint status, key metrics, upcoming decisions. 2-3 paragraphs of source material.
2. Specify the audience and their relevant context: "This briefing is for the VP of Sales who hasn't seen the product since Q4. She needs to understand what changed and what decisions are coming in the next two weeks."
3. Claude generates the briefing. The PM reviews for two things: factual accuracy and strategic framing.

**What to trust:**

The structure. The comprehensiveness. The ability to synthesize input from multiple sources into a coherent narrative. The factual description of what happened.

**What to rewrite:**

The strategic framing. AI tends to present all facts with equal weight — it doesn't know what you want the stakeholder to take away. The PM adds: the one thing this briefing is trying to communicate, the implicit ask embedded in the update, the signal about what needs attention vs. what's tracking fine.

The AI writes the facts; the PM writes the meaning. This division produces briefings faster and better than either AI or PM working alone.

**The tone problem:**

AI briefings tend toward a neutral, comprehensive voice that reads as bureaucratic when it should read as confident. The PM's edit pass always includes a tone pass: is this the voice of someone who knows what they're doing, or the voice of someone covering all the bases? Stakeholders trust the former.

---

## Roadmap reviews: using live data instead of static slides

The traditional roadmap review: the PM builds a slide deck with the current roadmap, presents it, gets questions, takes notes, updates the roadmap offline, repeat next quarter.

The AI-native roadmap review: the PM opens a live view of the current roadmap, shows real-time data on what's on track and what's at risk, and the conversation is about decisions, not status.

**What makes this possible:**

The PM has built and maintained decisions infrastructure — a decisions log, a live roadmap view (Notion, Linear, or similar), and automated synthesis of what's changed. Instead of building the roadmap deck, the PM's prep time goes into the strategic framing: what are the two or three decisions this review needs to make?

**The format that works:**

Start with the synthesis: "Since last review, three things changed. Here's what they are, here's the relevant data, here's what I think they mean for the roadmap." Then surface the decisions: "Given that, I'm recommending we do X over Y. Here's why. What am I missing?"

The PM walks in having already done the synthesis and having already formed a recommendation. The meeting is for stakeholders to add context the PM doesn't have and make the decision — not for the PM to present and wait for feedback.

This format requires the PM to have a view. Many PMs resist it because "I don't want to seem like I'm pushing my agenda." That's exactly backwards. The stakeholder's job is to add context and decide. The PM's job is to come with a recommendation grounded in data. The PM who doesn't have a recommendation wastes everyone's time.

---

## The decisions log as async communication infrastructure

The single highest-leverage piece of PM communication infrastructure is a decisions log — a persistent, searchable record of what was decided, when, who decided it, and why.

**What it solves:**

The most expensive recurring meeting in most product orgs is the meeting that re-litigates a decision that was already made. The team doesn't remember the decision. Or they remember the conclusion but not the reasoning. Or the reasoning has changed and nobody knows whether the decision should change too.

The decisions log answers all of these questions before the meeting is scheduled.

**How to maintain it:**

One entry per significant decision. Each entry: date, decision made, who made it, the 2-3 reasons, what was considered and rejected, and any conditions that would cause the decision to be revisited. Entries take 3-5 minutes to write. Total time investment: 15-20 minutes per week.

**How AI helps:**

After product reviews or significant meetings, Claude can draft decisions log entries from meeting notes or a quick voice memo. The PM reviews and approves. This takes the friction out of the habit — the PM no longer has to remember to document, or to find time after a full meeting day.

**The multiplier effect:**

The decisions log becomes the context for every subsequent conversation. When an engineer asks "why did we decide not to build X?" the answer is one Notion search away. When a new stakeholder wants to understand the product strategy, they read the last 3 months of decision entries. When the team wants to revisit a decision, they start from a documented set of reasoning rather than reconstructed memory.

PMs underestimate how much meeting time is spent reconstructing context that could have been written down. The decisions log eliminates most of it.

---

## Vibe coding for demos

One specific workflow that belongs here: building live demos for stakeholder reviews using AI coding tools, without involving engineering.

**When this matters:**

The stakeholder conversation requires seeing a working demo, not wireframes. The feature is early enough that engineering hasn't started. The PM needs to validate a direction before asking engineering to invest in it.

**How it works (from ccforpms Module 4 pattern):**

The PM starts with a brief: what is this demo supposed to show? What decisions should it enable? What's explicitly out of scope? Then opens Claude Code or Cursor and describes the prototype in plain language. The AI produces working code. The PM reviews, iterates through natural language ("make the button blue, add a loading state, remove the sidebar"), and has a working demo in 2-4 hours.

The output is not production code. It's a conversation piece. The PM is not building a feature; they're building evidence for a decision.

**What PMs underestimate:**

The psychological effect of a working demo in a product review is disproportionate to the effort. Stakeholders who would abstract-argue over a wireframe for an hour will align on a working prototype in 15 minutes. The "vibe" of a working product — even a rough one — short-circuits a lot of unproductive speculation.

This isn't about the code quality. It's about changing the conversation from "what would it feel like to use this" to "now that you've used it, what do you think."

<!-- [NEEDS JON: Specific examples from client work where prototype-not-deck changed a stakeholder conversation. Any specific demo tools or techniques that worked particularly well? The ccforpms reference is directional — Jon's direct examples would make this section credible.] -->
