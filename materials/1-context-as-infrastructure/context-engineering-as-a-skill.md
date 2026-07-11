# Context Engineering as a Skill

Context engineering is what separates teams getting 2x from teams getting 10x. It's not about knowing more prompting tricks. It's a distinct practice: designing, building, and maintaining the information infrastructure that makes AI work well for your specific organization.

---

## What it is

Context engineering is the practice of deliberately constructing and curating what AI systems know, when they know it, and how it's structured.

It's different from prompt engineering (which is about the individual interaction) and different from AI operations (which is about running AI systems). Context engineering is the work between the two: building the infrastructure that makes every interaction start from a position of real organizational knowledge.

---

## Three patterns that work

### 1. System Instructions (What to Remember Always)

Version-controlled CLAUDE.md files in your repo root. Claude Code reads them automatically. Every team member gets the same context. Update once, everyone pulls the change.

The key shift: instead of every person re-explaining your design system, your code conventions, your quality standards — you encode it once and it's always there.

One team maintains a shared context repo for 20+ projects. Each project's CLAUDE.md references shared standards. Core guidelines stay consistent; project specifics vary. A new team member opens the repo and the AI already knows how the team works.

### 2. Skills (How to Do It)

Skills are institutional knowledge encoded as executable commands. `/review-design` isn't just a shortcut — it runs a complete design review workflow: reads the Figma file, checks against the component library, validates brand guidelines, flags deprecated patterns, generates a spec in the team's format.

The designer gets a complete review in 30 seconds. They didn't need to know the steps. The skill encoded the institutional knowledge.

This is what "Skills as Governance" means: non-experts invoke a command and get senior-level process applied automatically. The institution's knowledge becomes accessible to anyone on the team.

### 3. Golden Datasets (Safe Practice Environment)

Curated datasets with realistic edge cases. Why: AI-generated flows trained on sanitized data won't reveal real production problems. Golden datasets give you:
- Products with edge cases: 200-character names, special characters, emoji, out-of-stock, 47 variants
- User profiles that break things: 15 saved payments, 10-year history, unicode characters
- Cart states: expired codes, $0.37 gift card balances, out-of-stock items added during checkout
- Error scenarios: declined payments for 5 different reasons, address validation failures, API timeouts

One PM discovered AI-generated error messages were unhelpful for fraud declines specifically — found it using a golden dataset before customers did.

---

## Writing for models vs. writing for humans

Documentation written for humans is organized to be read. Documentation written for AI is organized to be retrieved.

The differences:
- **Chunking:** Smaller, more specific units. AI retrieves chunks, not documents.
- **Explicitness:** Spell out what humans would infer. "Use 4-space indentation" not "follow standard formatting."
- **Structure over narrative:** Tables, lists, and headers over paragraphs. The model needs to extract information, not follow a story.
- **Examples over explanations:** "Here's what a good PRD looks like" is more useful than "PRDs should be comprehensive and specific."

The practical test: if you gave this document to an AI and asked it to follow the guidelines, would it know exactly what to do? If not, the document is written for humans. Rewrite it for both.

---

## Context hygiene

Context decays. A CLAUDE.md file that was accurate 6 months ago may be misleading today. A decisions log that references a direction you abandoned creates confusion.

What to maintain:
- **Decisions log:** Add entries when you make decisions. Archive (don't delete) when you change direction — the history matters.
- **CLAUDE.md files:** Version control them. Review when the project significantly changes.
- **Knowledge base:** Remove stale documents. Outdated context is worse than no context.

The anti-pattern: treating context as write-once. Teams that add to the context kit but never update it end up with an AI that knows contradictory things — confident in outdated information.

<!-- [NEEDS: Jon to add specific examples of context hygiene failures from client work — the "confidently wrong because of stale context" scenario] -->
