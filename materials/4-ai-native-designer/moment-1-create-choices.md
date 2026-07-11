# Moment 1: Create Choices — Early Exploration

*The messy start. This is where most designers underuse AI.*

---

## What this looks like

- Write the problem brief in plain language first — this becomes the AI's context, not just your own thinking
- Talk through the problem with the model before drawing anything. Let it ask clarifying questions.
- Spin up vanilla HTML to *feel* the form before touching the design system — unconstrained, fast, disposable
- Run three directions simultaneously without committing to any of them
- Pull screenshots from references, annotate specifically what's interesting — not just inspiration dumps, but highlighted details that tell the AI what you care about

---

## The key insight: the brief is the first prompt

Written problem statements replace wireframes as the initial design artifact. When Josh Armantrout was designing for DOSS, he pointed Claude at the product website and had it build a complete database of SKUs, personas, and workflows before sketching anything. A 6-week design research phase took 2 hours.

Most designers treat the brief as a document they hand off. AI-native designers treat it as the live context that feeds everything downstream. The brief doesn't end when design starts — it grows throughout the project.

---

## Why Claude Code over Cursor here

Claude Code's project memory means your context compounds across sessions. When you're in early exploration — generating three directions simultaneously, holding the entire project in mind — that persistence matters.

Cursor is better at focused, real-time component work. For exploration, where the model needs to remember a conversation from three days ago and what you decided then, Claude Code's architecture fits better.

This distinction matters enough to be intentional about it. Reach for the right tool for the moment.

---

## What to avoid

**Jumping straight to Figma.** Starting in a design tool before exploring the problem in language means you're constraining the problem before you understand it. Write first. Build something rough in HTML. Then design.

**Dumping inspiration without annotation.** Sending a Pinterest board and asking the AI to "make something like this" produces generic outputs. The model doesn't know what specifically interests you. Annotate your references: "The navigation pattern here, not the color treatment" or "This density, this feel for spacing."

**Committing too early.** The point of this moment is to generate options, not to converge. If you've only built one direction, you haven't done exploration — you've just started execution.

**→ Next: [Moment 2: Iterate](./moment-2-iterate.md)**
