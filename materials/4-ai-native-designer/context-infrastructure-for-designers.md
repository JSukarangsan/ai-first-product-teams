# Context Infrastructure for Designers

The non-linear process only works if context is treated as infrastructure, not an afterthought.

---

## The Context Kit

A designer's context kit is the graph of how they work — not just code and components, but everything the AI needs to be a real collaborator on this specific project:

- **Project brief** (plain language, updated continuously) — the AI's understanding of what you're solving and why
- **Design decisions log** — what you tried, what you rejected, and why
- **Design system alignment** — tokens, variables, and components mapped between Figma and code
- **Skill library** — reusable Claude Code commands that encode how you work

The brief isn't static. It's the living document that accumulates everything the model needs to know. Update it when you make a significant decision. Update it when you reject a direction. By the end of the project, it's both a record and a prompt.

Marie-Claire Dean built 63 design skills for Claude Code: `/discover` runs a full research cycle, `/strategize` builds a UX strategy, `/handoff` generates a developer handoff package. Her insight: "The structure matters more than the content. Claude doesn't need paragraphs of theory. It needs clear frameworks, decision criteria, and an understanding of when to apply what."

---

## Design Systems as AI Infrastructure

Design systems are at a defining moment. Iasonas Georgiadis: "Design systems are now proving their value not only to humans but also to machines. Structure will always take time and it's not always appreciated since it's invisible — but it remains a small yet crucial investment toward a much greater opportunity."

Without aligned design system infrastructure, AI generates beautiful prototypes that are "totally disconnected from the codebase and practically useless."

The investment: align your Figma variables with CSS tokens. Every color, type scale, and component should carry the same meaning in both environments. This is invisible infrastructure work — but it determines whether everything downstream produces real output or throwaway demos.

Jesse Gardner (NY State) frames it directly: design systems should be reframed as **AI infrastructure**, not just human reference tools.

---

## The Bidirectional Pipeline

The design-to-code pipeline is now bidirectional:
- Build in Claude Code → capture to Figma for exploration and team review → return to code
- Start in Figma → generate code via MCP → iterate in code → bring back to Figma
- The source of truth can live in either place at different moments

Figma's framing: "Code is powerful for converging on a solution. The canvas is powerful for diverging, exploring, and deciding."

The implication: you're not choosing between Figma and code. You're choosing which tool to use for which moment. The pipeline flows in both directions. What makes that work is having your design system aligned across both environments so nothing gets lost in translation.

---

## What "good" looks like

An AI-native designer at a high-performing team:
- Starts every project with a written brief that feeds directly into their first prompt
- Maintains a context kit that grows with the project — the AI gets smarter, not dumber, over time
- Generates working prototypes before touching Figma
- Facilitates product reviews with live prototypes, not decks
- Has a skill library of reusable commands that encode their design process
- Treats the design system as AI infrastructure, not just a style guide
- Hands off a branch, not a spec

<!-- [NEEDS: Jon to add Summer Friday / client examples of what this context kit looks like in practice, especially the decisions log] -->
