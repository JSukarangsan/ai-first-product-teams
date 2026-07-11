# Anti-Patterns

What goes wrong, and how to fix it.

---

**Prompt-dumping without context.**
Describing what you want visually without giving the model any project context. Output looks generic because it is. The model doesn't know your design system, your constraints, your past decisions — so it defaults to something that looks fine and works for nothing specific.

Fix: invest in the context kit before the first prompt. Write the brief. Give it your design system. Give it a decisions log entry from the last session. Even 10 minutes of context setup changes the quality of everything downstream.

---

**Recreating production UI from scratch.**
Building prototypes disconnected from the real codebase. The output can't touch production — it uses different tokens, different component patterns, different naming conventions. It looks right but can't be used.

Fix: give designers a fork of the actual repo, or at minimum ensure your design system tokens are available as context. The prototype should start from the real codebase, not from scratch.

---

**Staying in Figma too long.**
Spending weeks on static comps before building anything interactive. AI removes the cost of building — use it. Static comps answer visual questions but don't answer interaction questions, edge case questions, or engineering feasibility questions.

Fix: spin up vanilla HTML to feel the form before you design it. Build something rough and interactive early. Figma for diverging and aligning, code for converging and validating.

---

**Treating the prototype as the deliverable.**
The code is disposable. The design decisions are what matter. When the team treats a prototype as if it's going to production, it creates pressure to polish the wrong thing — the implementation rather than the design reasoning.

Fix: frame prototypes explicitly as "living proposal documents" in reviews. The question is "does this solve the problem well" not "is this production-ready."

---

**Skipping design system alignment.**
Using AI for prototyping without aligning design tokens to code. The fix is front-loading the design system ↔ code alignment as the first step of any new project. This is the prerequisite — without it, every prototype you build is disposable by definition.

Fix: before you build anything, establish that your Figma variables and CSS tokens carry the same meaning. It's invisible infrastructure work. It's also the difference between a prototype that can become production and one that can't.
