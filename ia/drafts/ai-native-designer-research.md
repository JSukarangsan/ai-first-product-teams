# The AI-Native Designer

> Designers don't need to become engineers. But they do need to stop thinking in static deliverables.

---

## Overview [PUBLIC]

The designer role isn't disappearing — it's splitting. On one side: the design work that gets faster, cheaper, and better with AI (variations, prototyping, handoff). On the other: the design work that becomes *more* valuable (judgment, systems thinking, how to frame the problem).

The AI-native designer lives in that split. They use AI to compress the low-judgment work so they can spend their time on the high-judgment work.

But there's a prerequisite most teams miss: **context infrastructure.** A designer's AI output is only as good as the context they bring to it — their design system, their project brief, their decisions to date. Teams that invest in this upfront get exponentially better results. Teams that don't generate beautiful, disposable prototypes that can't touch production.

This section is about both: how the practice changes, and what infrastructure makes it work.

---

## The Non-Linear Design Process

The biggest shift isn't the tools — it's the shape of the work.

Traditional design is linear: research → wireframes → mockups → spec → handoff. Each phase has a gate. Each gate has a meeting. The AI-native design process isn't linear. It has **four moments** — and designers jump between them based on what the work needs, not what the process requires.

The non-linearity is only possible because **context compounds.** Every prompt, decision, and artifact you give the AI makes it smarter about your specific project. By the time you're in handoff, the model knows your design system, your constraints, your past decisions. That accumulation is the infrastructure.

---

### Moment 1: Create Choices — Early Exploration

*The messy start. This is where most designers underuse AI.*

What this looks like:
- Write the problem brief in plain language first — this becomes the AI's context, not just your own thinking
- Talk through the problem with the model before drawing anything. Let it ask clarifying questions.
- Spin up vanilla HTML to *feel* the form before touching the design system — unconstrained, fast, disposable
- Run three directions simultaneously without committing to any of them
- Pull screenshots from references, annotate specifically what's interesting — not just inspiration dumps, but highlighted details that tell the AI what you care about

**The key insight:** The brief is the first prompt. Written problem statements replace wireframes as the initial design artifact. When Josh Armantrout was designing for DOSS, he pointed Claude at the product website and had it build a complete database of SKUs, personas, and workflows before sketching anything. A 6-week design research phase took 2 hours.

**Why Claude Code over Cursor here:** Claude Code's project memory means your context compounds across sessions. Cursor is better at focused, real-time component work. For exploration — where you need the model to hold the whole project in mind — Claude Code's architecture fits better.

---

### Moment 2: Iterate — Rapid Variation on a Component or Layout

*You've got something. Now you're pressure-testing it.*

What this looks like:
- Take one component and generate 8–10 variants in minutes
- A/B test two layouts side by side in the same session
- Screenshot what's working from the prototype, use it as reference for the next prompt
- Test edge cases (empty states, loading, error) without building each by hand
- Zoom into one micro-interaction and obsess over it

**What changes:** AI removes the social cost of iteration. When there's no engineer waiting on your decision, you can change your mind 50 times. Edwin Morris at Jane Street describes spending days living with a prototype — tweaking the submit button, adding keyboard shortcuts, adjusting copy — refinements that "would have taken days or weeks of design back-and-forth at a previous job, or more likely would just never have happened."

**The compounding effect:** You're not introducing new tooling at this stage — same workflow as exploration, applied to a different task. The model already knows the project. The learning compounds without adding cognitive load.

---

### Moment 3: Make Choices — Product Reviews

*Demos over memos.*

The behavior change AI-native teams make: less time fiddling with decks, written explanations, and static comps — more live, prototype-driven walkthroughs.

What this looks like:
- Share a working link, not a deck
- Let stakeholders click it — don't narrate over a static comp
- Someone says "what if we tried X" → explore it in the room, not next week
- Decision gets made on the spot
- No follow-up meeting scheduled

At Perplexity, Henry Modisett and the design team design in React, not Figma. Their cadence: "We 80/20 everything, but we do that every week." The review loop compresses from "present a deck" to "use the thing and respond."

**The designer's role shifts:** From presenter of options to facilitator of decisions. The prototype is the room, not the agenda.

**The unsolved problem (as of early 2026):** Sharing coded prototypes for async feedback is broken. Figma replaced Sketch by moving design to the web. Designers coding in Claude Code and Cursor have taken a step backward — prototypes live on localhost. Several tools are emerging to solve this (Dessn, Inflight). If your team adopts design-in-code workflows, this is a problem you need to solve explicitly.

---

### Moment 4: Ship — Handoff

*The shareable prototype link IS the handoff.*

Handoff as a ceremony is dead. What Max Stoiber at Shopify describes: "The hard part of making prototypes real is not 'turning static drawings in Figma into HTML & CSS' anymore. AI can do that perfectly in seconds. What's left is: backend implementations, wiring up the data fetching, handling state. None of which is 'handoff.'"

What this looks like in practice:
- Run design system compliance check before anything touches a developer
- Share the branch — 80% production-ready
- Developer forks, owns the remaining 20% of polish
- They start from code, not from a Figma comp. They refine — they don't translate.

**The three-layer bridge (advanced):** Figma MCP pulls component structures and variants → Design System MCP defines how components behave in code → Code Connect bridges both into unified mapping files. Diana Wolosin set up the entire configuration with a single prompt: "Help me set up Code Connect. I have the Figma API key, you have access to the Design System MCP and Figma MCP. Here's the design system link — identify the components, pair them, create the mappings."

**The emerging ideal:** AI writes code from designs *within* the design system's governance structure, validated at each step. The output matches the design system not by luck but by infrastructure.

---

## Context Infrastructure for Designers [GATED]

The non-linear process only works if context is treated as infrastructure, not an afterthought.

### The Context Kit

A designer's context kit is not just code and components — it's the graph of how they work:

- **Project brief** (plain language, updated continuously) — the AI's understanding of what you're solving
- **Design decisions log** — what you tried, what you rejected, and why
- **Design system alignment** — tokens, variables, and components mapped between Figma and code
- **Skill library** — reusable Claude Code commands that encode how you work

Marie-Claire Dean built 63 design skills for Claude Code: `/discover` runs a full research cycle, `/strategize` builds a UX strategy, `/handoff` generates a developer handoff package. Her insight: "The structure matters more than the content. Claude doesn't need paragraphs of theory. It needs clear frameworks, decision criteria, and an understanding of when to apply what."

### Design Systems as AI Infrastructure

Design systems are at a defining moment. Iasonas Georgiadis's argument: "Design systems are now proving their value not only to humans but also to machines. Structure will always take time and it's not always appreciated since it's invisible — but it remains a small yet crucial investment toward a much greater opportunity."

Without aligned design system infrastructure, AI generates beautiful prototypes that are "totally disconnected from the codebase and practically useless."

The investment: align your Figma variables with CSS tokens. Every color, type scale, and component should carry the same meaning in both environments. This is invisible infrastructure work — but it determines whether everything downstream produces real output or throwaway demos.

Jesse Gardner (NY State) frames it directly: design systems should be reframed as **AI infrastructure**, not just human reference tools.

### The Bidirectional Pipeline

The design-to-code pipeline is now bidirectional:
- Build in Claude Code → capture to Figma for exploration and team review → return to code
- Start in Figma → generate code via MCP → iterate in code → bring back to Figma
- The source of truth can live in either place at different moments

Figma's own framing: "Code is powerful for converging on a solution. The canvas is powerful for diverging, exploring, and deciding."

---

## What "Good" Looks Like

An AI-native designer at a high-performing team:
- Starts every project with a written brief that feeds directly into their first prompt
- Maintains a context kit that grows with the project — the AI gets smarter, not dumber, over time
- Generates working prototypes before touching Figma
- Facilitates product reviews with live prototypes, not decks
- Has a skill library of reusable commands that encode their design process
- Treats the design system as AI infrastructure, not just a style guide
- Hands off a branch, not a spec

---

## Anti-Patterns

**Prompt-dumping without context.** Describing what you want visually without giving the model any project context. Output looks generic because it is. The fix: invest in the context kit before the first prompt.

**Recreating production UI from scratch.** Building prototypes disconnected from the real codebase. The output can't touch production. The fix: give designers a fork of the actual repo.

**Staying in Figma too long.** Spending weeks on static comps before building anything interactive. AI removes the cost of building — use it. The fix: spin up vanilla HTML to feel the form before you design it.

**Treating the prototype as the deliverable.** The code is disposable. The design decisions are what matter. The fix: frame prototypes explicitly as "living proposal documents" in reviews.

**Skipping design system alignment.** Using AI for prototyping without aligning design tokens to code. The fix: front-load the design system ↔ code alignment as the first step of any new project. This is the prerequisite.

---

## Artifacts & Templates [GATED]

- Non-linear design process canvas (printable)
- Context kit template for designers
- Starter skill library (Claude Code commands for design workflows)
- Design system → code token alignment checklist
- Product review facilitation guide (demos over memos)
- Handoff branch checklist

---

## Sources & Real-World Examples

| Example | Source |
|---|---|
| DOSS: 6-week design research in 2 hours | Josh Armantrout, Dive Club |
| Jane Street: Living with the prototype | Edwin Morris, Jane Street Blog |
| Shopify: Playground repos, no handoff ceremony | Max Stoiber / Casten, Shopify |
| Perplexity: 80/20 every week, design in React | Henry Modisett, Linear Conversations |
| 63 design skills for Claude Code | Marie-Claire Dean, Substack |
| Three-layer bridge: Figma MCP + DS MCP + Code Connect | Diana Wolosin, Design Systems Collective |
| Design systems as AI infrastructure | Jesse Gardner, Into Design Systems 2026 |
| NYT Non-Linear Design Process framework | Jon Sukarangsan / Summer Friday & Partners |
