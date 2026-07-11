---
source_for: Section 4 — The AI-Native Designer
contributes_to:
  - The Four Moments in Depth (all four moments)
  - Context Infrastructure for Designers
  - Anti-Patterns
status: research (not a draft)
---

# Emerging Techniques in AI-Augmented Product Design

Research compiled for the Golden Handshake prototyping workflow video. Organized by the four phases of the non-linear design process, plus cross-cutting practices.

---

## 1. Early Exploration & Sketching

### Scraping real-world data to create design-ready hypothetical customers
**Josh Armantrout, Product Designer at DOSS** — [Dive Club, Feb 2026](https://www.dive.club/ideas/turning-a-6-week-design-project-into-2-hours-with-claude-cowork)

Before designing anything, Josh pointed Claude at the Thursday Boots website and had it scrape the entire site to build a complete database of SKUs, user personas, daily workflows per persona, and which parts of DOSS each persona would likely touch. This gave him a synthetic but realistic customer to design against, without waiting on real customer data access. He then used Claude Cowork to cross-reference this hypothetical customer with documentation from a real complex customer install (Verve Coffee), identifying gaps in his understanding and generating a revised data model. What previously would have been a 6-week project took approximately 2 hours.

**The technique:** Use AI to synthesize a realistic "design scenario" from public data before you sketch anything. The exploration phase starts with data modeling, not wireframes.

---

### Writing a problem description as the first prompt, not a design spec
**Edwin Morris, Designer at Jane Street** — [Jane Street Blog, Feb 2026](https://blog.janestreet.com/i-design-with-claude-code-more-than-figma-now-index/)

Edwin's workflow starts with writing something describing the problem and his proposal in plain language. He then opens his editor, starts a build and Claude, using that written description as the prompt. The key insight: instead of translating a problem into Figma mockups and spec docs first, the written problem description *is* the starting artifact — and it feeds directly into code exploration. He reports that for some new apps he now skips Figma entirely, iterating on the visual design from the beginning with Claude.

**The technique:** The "brief" becomes the first prompt. Written problem statements replace wireframes as the initial design artifact.

---

### Decomposing the product into fundamental components before prompting
**Meng To, Design+Code** — [Dive Club](https://www.dive.club/ideas/how-to-build-your-ideas-with-claude-cursor)

Meng found that you can't ask Claude to "build a video editor." You have to deconstruct the app into its fundamental components from first principles, then tackle each element one at a time using simple prompts (he recommends staying under 3 sentences per prompt). For his app DreamCut, he focused just on the timeline, then just on the video player, specifying at each step exactly where video data comes from, how uploads work, etc. Claude Artifacts was the tipping point where he realized he could build his own ideas.

**The technique:** Designers need to think in system decomposition, not feature requests. The exploration phase is about breaking the problem into promptable units.

---

### Aligning Figma variables with code tokens before any AI generation
**Iasonas Georgiadis, Lead Product Designer** — [UX Collective, Oct 2025](https://uxdesign.cc/designing-with-claude-code-and-codex-cli-building-ai-driven-workflows-powered-by-code-connect-ui-f10c136ec11f)

Before generating any prototypes, Iasonas invested time in aligning his Figma variables with CSS tokens so that the MCP server, Claude Code, and Codex CLI all spoke the same design language. Every color, type scale, and component carries the same meaning in both Figma and code. His argument: AI tools produce useless prototypes when they're disconnected from the codebase. The prep work to create this shared language *is* the exploration phase.

**The technique:** Front-load the design system ↔ code alignment as the first step of exploration. This is invisible infrastructure work, but it determines whether everything downstream produces real output or throwaway demos.

---

### Building a `/setup` skill to onboard designers into AI prototyping
**Clinton Halpin, Product Designer** — [clintonhalpin.com, 2026](https://clintonhalpin.com/blog/using-claude-code-for-product-design/)

Clinton built a Claude Code skill (invoked via `/setup`) that configures a complete development environment for designers and PMs — SSH keys, Node.js, pnpm, shell prompt, and a shortcut to scaffold new prototypes. The skill works across both Claude Code and Cursor by leveraging the agentSkills open format. His key insight: "you can use agentic tools to configure themselves. Don't learn complex syntax, just ask the model to set it up for you."

**The technique:** Codify the environment setup itself as a reusable AI skill. Reduce the barrier to entry from "learn terminal commands" to "type /setup."

---

## 2. Iteration & Rapid Variation

### Forking production as a designer playground
**Stephen Haney (founder of Paper), via Dive Club** — [Dive Club, Jan 2026](https://www.dive.club/ideas/2026-ai-design-field-report)

Stephen's field research across teams at Shopify, Notion, and others found that most companies now have some level of top-down AI investment that means forking production so designers can have their own copies of the repo to use as a playground. Designers gravitate toward Claude Code and Cursor over standalone prototyping tools like v0 or Replit because there's real value in using the current app as a starting point rather than recreating production UI from scratch.

**The technique:** Give designers a fork of the production codebase. They iterate against the real thing, not a from-scratch recreation.

---

### Living with the prototype before reviewing it
**Edwin Morris, Jane Street** — [Jane Street Blog, Feb 2026](https://blog.janestreet.com/i-design-with-claude-code-more-than-figma-now-index/)

Edwin describes building a prototype that added LLM prompting to a JSQL input — and then spending *days* living with it and testing it. Claude gave him "free, unlimited iteration, unbothered when I changed my mind for the 50th time or asked for a small tweak." He refined the Submit button, added keyboard shortcuts, tweaked copy, adjusted the prompt, and added generated confirmation messages. These refinements would have taken days or weeks of engineering and design back-and-forth at a previous job, or more likely would just never have happened.

**The technique:** AI removes the social cost of iteration. When there's no engineer waiting on your decision, you can change your mind 50 times. Design polish happens through compounding micro-adjustments, not one big handoff review.

---

### Using Figma Make for component-level code handoff, not full-page prototyping
**Ridd (Michael Rittering), Dive Club / Inflight** — [Dive Club, Jan 2026](https://www.dive.club/ideas/how-figma-make-is-changing-the-way-i-do-handoff)

Instead of using Figma Make to generate full-page prototypes, Ridd zooms into specific components and interactions — like a progress bar that turns into a character counter — explores the concept in Make, then asks Make to print only the CSS required for the animation directly underneath the prototype. He sends that publish link to the developer with everything they need at a glance. His developer copied code straight into their IDE and it worked in one shot. "I'm no longer making concept cars. This component is the design."

**The technique:** Use Figma Make at the component level for targeted, production-ready code snippets — not as a whole-page prototyping tool. The granularity matters.

---

### Treating ChatGPT as CTO, Cursor as engineer
**Ridd, via Figmalion** — [Figmalion](https://figmalion.com/topics/ridd)

For projects with lots of moving parts and unknowns, Ridd treats one AI (ChatGPT/Claude) as a "CTO" that keeps all context about the project and breaks it down into implementable chunks, then hands those chunks to Cursor (the "engineer") to execute. The CTO maintains the big picture and makes architectural decisions; the engineer writes the code.

**The technique:** Use a dual-AI workflow — one for planning/context, one for execution. This maps naturally to how designers think (vision vs. implementation).

---

### Encoding 63 design skills as reusable Claude Code commands
**Marie-Claire Dean, Designer** — [Substack, Mar 2026](https://marieclairedean.substack.com/p/i-built-63-design-skills-for-claude)

Marie-Claire created an open-source collection of 63 design skills and 27 commands for Claude Code, covering research, systems, strategy, UI, interaction design, prototyping/testing, design ops, and everyday toolkit functions. Type `/discover` and Claude runs a full research discovery cycle. Type `/strategize` and it builds a UX strategy. Type `/handoff` and it generates a developer handoff package. Her insight: "the structure matters more than the content. Claude doesn't need paragraphs of theory. It needs clear frameworks, decision criteria, and an understanding of when to apply what."

**The technique:** Codify design knowledge as skills with clear decision criteria, not as reference documents. The skill format is how designers teach AI to think like them.

---

## 3. Product Reviews & Stakeholder Feedback

### Prototypes as "living proposal docs" — not final designs
**Edwin Morris, Jane Street** — [Jane Street Blog, Feb 2026](https://blog.janestreet.com/i-design-with-claude-code-more-than-figma-now-index/)

When Edwin submits a prototype as a code review (Jane Street calls them "features"), he writes a short reminder in the description: "prototypes are living proposal docs, the code is disposable, and a reviewer's job is to give feedback about the design and user experience." Engineers still take over the idea and implement it in a separate feature, referencing the prototype but owning the production code. The prototype is the communication medium — not an artifact to be approved.

**The technique:** Frame code prototypes explicitly as proposal documents, not deliverables. Set the expectation that the code is disposable; the *design decisions* are what reviewers should respond to.

---

### Perplexity's "80/20 everything, every week" iteration cadence
**Henry Modisett, VP of Design at Perplexity** — [Linear Conversations on Quality](https://linear.app/quality/04), [Dive Club](https://www.dive.club/deep-dives/henry-modisett-2), [Design Better Podcast](https://designbetterpodcast.com/p/henry-modisett)

Henry and the Perplexity design team design in React rather than Figma. Their approach: "We 80/20 everything, but we do that every week." Launch fast, iterate continuously. Henry's hiring filter is designers who can code — not because they ship PRs, but because they can prototype ideas and test them with real users without waiting for engineering. At Perplexity, Modisett has said he'll "go back and fix things or make things better just because I have an hour."

**The technique:** The product review cadence is continuous, not stage-gated. When designers can prototype in code, the review loop compresses from "present a deck" to "use the thing and respond."

---

### The "new localhost problem" — sharing coded prototypes is broken
**Stephen Haney & Ridd, Dive Club** — [Dive Club, Jan 2026](https://www.dive.club/ideas/2026-ai-design-field-report)

When Figma replaced Sketch, design moved from local files to web-based collaboration. But as designers start coding with Claude and Cursor, they've taken a step backward — prototypes live on localhost and sharing them for feedback is surprisingly tricky. Ridd noted that "my last 4-5 design artifacts were created entirely in Claude Code" and getting stakeholder feedback on them requires custom tooling. Several teams have started building internal sharing tools to solve this. Dessn and Inflight are two products emerging to address this gap.

**The technique:** If your team is adopting design-in-code workflows, you need a sharing/feedback solution or you'll lose the collaboration gains Figma gave you. This is a known unsolved problem as of early 2026.

---

## 4. Handoff & Production

### Shopify: Designers vibe-code in playground repos, no traditional handoff
**Max Stoiber, Shopify** — [X/Twitter](https://x.com/mxstbr/status/1969467134691721688), [Figmalion](https://figmalion.com/topics/developer-handoff)

At Shopify, designers vibe-code prototypes of their ideas in playground/"baby" versions of the product. They then work with devs to implement the prototypes for real. There is no "handoff" along the way. Max notes: "the hard part of making prototypes real is not 'turning static drawings in Figma into HTML & CSS' anymore. AI can do that perfectly in seconds. What's left is: backend implementations, wiring up the data fetching, handling state. None of which is 'handoff.'" The Shopify design team has fully adopted Cursor.

**The technique:** Handoff as a ceremony is dead. What remains is collaboration on the parts AI can't do — backend logic, data wiring, state management. The designer's prototype *is* the starting point for engineering.

---

### Code Connect + Figma MCP + Design System MCP as a three-layer bridge
**Diana Wolosin, Design Systems Collective** — [Medium, Nov 2025](https://www.designsystemscollective.com/set-up-code-connect-with-cursor-a9d8fc222c4d)

Diana describes a three-layer architecture: (1) Figma MCP pulls component structures, variants, and text layers from Figma, (2) Design System MCP defines how components behave in code (prop types, imports, accessibility, interaction states), (3) Code Connect bridges both metadata streams into unified mapping files. She set up the entire Code Connect configuration through Cursor using a single prompt: "Hey, help me set up Code Connect. I have the Figma API key, and you already have access to the Design System MCP and Figma MCP. Here's the design system link on Figma, identify the component names, pair them, and create the Code Connect mappings."

**The technique:** Use AI to configure the bridge layer itself. The setup that used to take days starts with one prompt. Code Connect becomes the machine-readable handoff document.

---

### Claude Code to Figma: Going from code back to the canvas
**Figma Official** — [Figma Blog, Mar 2026](https://www.figma.com/blog/introducing-claude-code-to-figma/)

Figma now supports capturing live UI from a browser (production, staging, or localhost) and converting it into editable design layers in Figma via the MCP server. The workflow: build something in Claude Code, capture it, bring it to Figma for exploration, refinement, and team review — then go back into code. Figma's framing: "Code is powerful for converging on a solution. The canvas is powerful for diverging, exploring, and deciding."

**The technique:** The design-to-code pipeline is now bidirectional. Designers can start in code, bring it to canvas for exploration, and return to code. The source of truth can live in either place at different moments.

---

### "Vibe coding with zero drift: from Figma to Storybook to Production"
**Shuaiqi "Mr. Biscuit" Sun** — [Into Design Systems Conference, Mar 2026](https://www.intodesignsystems.com/agenda)

This talk (scheduled for March 19-20, 2026) describes a workflow that goes from Figma design to Storybook component documentation to production code with zero drift — meaning the code output matches the design system at every step. This is the emerging ideal: a pipeline where design system governance is maintained through automated tooling, not manual QA.

**The technique:** The end state isn't "AI writes code from designs." It's "AI writes code from designs *within* the design system's governance structure," validated at each step by Storybook and linting.

---

### Into Design Systems Conference: Emerging talks to watch (Mar 19-20, 2026)
Several talks at [Into Design Systems 2026](https://www.intodesignsystems.com/agenda) directly address techniques in this space:

- **"Context > Probability: Design systems as AI infrastructure"** — Jesse Gardner (NY State). Argues that design systems should be reframed as AI infrastructure, not just human reference tools.
- **"Machine-Readable Design Systems for MCP and LLMs"** — Diana Wolosin (Indeed). Making design systems legible to AI agents.
- **"Agentic Design Systems"** — Romina Kavcic. Design systems that participate in the generation process rather than just constraining it.
- **"Encoding governance on agentic design systems"** — Cristian Morales Achiardi (Enara Health). How to bake compliance and governance into AI-driven design system workflows.
- **"I'm not an engineer but I ship code"** — Freya Stockman. A framework for deciding which projects benefit from designer-led vibe-coding vs. traditional handoff.

---

## 5. Cross-Cutting: Context Infrastructure for Designers

### Design systems are "at a defining moment — proving their value not only to humans but also to machines"
**Iasonas Georgiadis** — [UX Collective, Oct 2025](https://uxdesign.cc/designing-with-claude-code-and-codex-cli-building-ai-driven-workflows-powered-by-code-connect-ui-f10c136ec11f)

Iasonas's core argument: "Design systems are now at a defining moment, proving their value not only to humans but also to machines. Structure will always take time, and it's not always appreciated since it's invisible, but it remains a small yet crucial investment toward a much greater opportunity — one where AI aligns with both the designer's and developer's intent to produce maintainable code and realistic, production-ready prototypes."

**Why it's cross-cutting:** A well-structured design system with aligned tokens is the prerequisite for every AI-assisted design technique listed above. Without it, AI generates beautiful prototypes that are "totally disconnected from the codebase and practically useless."

---

### AI performance reviews are now standard at top companies
**Stephen Haney (Paper), via Dive Club** — [Dive Club, Jan 2026](https://www.dive.club/ideas/2026-ai-design-field-report)

AI usage is being explicitly evaluated in performance reviews at many top companies. For designers, using tools like Claude Code, Cursor, and Lovable is no longer optional. This organizational mandate creates the forcing function for the techniques above.

---

### Claude Code's project memory makes it better suited for early design phases than Cursor
**Multiple sources** — [Blake Crosley](https://blakecrosley.com/blog/claude-code-cursor-workflow), [Codeaholicguy](https://codeaholicguy.com/2026/01/10/claude-code-vs-cursor/)

The emerging consensus from practitioners: Claude Code excels at breadth — architecture, multi-file reasoning, project memory, planning. Cursor excels at depth — single-file edits, inline suggestions, visual diff review. For early exploration (phases 1 and 2), Claude Code's ability to maintain context across sessions and reason about system architecture makes it the better tool. For iteration on specific components (phases 2 and 3), Cursor's real-time preview and inline edit flow is faster. Blake Crosley measured a ~40% time reduction using both tools together vs. either alone, but only when tasks are allocated to each tool's strength.

---

### The "Rosetta Stone" metaphor: Design engineering as overlapping languages
**Yann-Edern Gillet, via Figmalion** — [Figmalion](https://figmalion.com/topics/developer-handoff)

"The real Rosetta Stone didn't solve languages, it overlapped them. Design engineering is the same: we're constantly trying to express intent twice — once visually, once in code, without losing the meaning in between. When the languages don't match, the wall gets thick. When they overlap, the wall becomes translucent. And when the overlap is high enough... the wall disappears. It becomes glass."

**Why it's cross-cutting:** Every technique in this document is ultimately about increasing the overlap between design language and code language. MCP, Code Connect, design tokens, skills, and context files are all mechanisms for making that wall thinner.

---

## Sources Index

| Person | Role | Source |
|--------|------|--------|
| Josh Armantrout | Product Designer, DOSS | Dive Club |
| Edwin Morris | Designer, Jane Street | Jane Street Blog |
| Meng To | Founder, Design+Code | Dive Club |
| Stephen Haney | Founder, Paper | Dive Club |
| Ridd (Michael Rittering) | Founder, Dive Club / Inflight | Dive Club |
| Henry Modisett | VP of Design, Perplexity | Dive Club, Linear, Design Better Podcast |
| Max Stoiber | Shopify | X/Twitter, Figmalion |
| Clinton Halpin | Product Designer | clintonhalpin.com |
| Iasonas Georgiadis | Lead Product Designer | UX Collective |
| Diana Wolosin | Design Systems | Design Systems Collective / Into DS Conference |
| Marie-Claire Dean | Designer | Substack |
| Blake Crosley | Developer | blakecrosley.com |
| Yann-Edern Gillet | Design Engineer | Figmalion |
| Freya Stockman | Designer, Relevance AI | Into Design Systems Conference |
| Jesse Gardner | Director, User Research, NY State | Into Design Systems Conference |
| Shuaiqi "Mr. Biscuit" Sun | Independent | Into Design Systems Conference |
| Figma (official) | — | Figma Blog |
