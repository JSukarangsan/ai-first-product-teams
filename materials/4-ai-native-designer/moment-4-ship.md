# Moment 4: Ship — Handoff

*The shareable prototype link IS the handoff.*

---

## Handoff as a ceremony is dead

Max Stoiber at Shopify: "The hard part of making prototypes real is not 'turning static drawings in Figma into HTML & CSS' anymore. AI can do that perfectly in seconds. What's left is: backend implementations, wiring up the data fetching, handling state. None of which is 'handoff.'"

What this looks like in practice:
- Run design system compliance check before anything touches a developer
- Share the branch — 80% production-ready
- Developer forks, owns the remaining 20% of polish
- They start from code, not from a Figma comp. They refine — they don't translate.

The translation step — the thing that "handoff" was built to manage — is gone. What remains is the integration step: wiring data, state, backend. That's engineering work, not design-to-engineering coordination.

---

## Design system compliance before anything ships

The compliance check is the moment where context infrastructure pays off. Before the designer's branch touches a developer:

- Component usage aligns with the design system
- Tokens match — spacing, color, type scale
- No bespoke styles that will drift from production over time
- Accessibility requirements met

This is where teams that skipped design system alignment pay the price. AI-generated prototypes that don't know your token system produce components that look right but don't compile against your actual codebase. The compliance check catches this before it costs engineering time.

---

## The three-layer bridge (advanced)

For teams running full design-system infrastructure:

1. **Figma MCP** — pulls component structures and variants directly from Figma
2. **Design System MCP** — defines how components behave in code, their tokens, their variants
3. **Code Connect** — bridges both into unified mapping files

Diana Wolosin set up the entire configuration with a single prompt: "Help me set up Code Connect. I have the Figma API key, you have access to the Design System MCP and Figma MCP. Here's the design system link — identify the components, pair them, create the mappings."

The output: AI writes code from designs *within* the design system's governance structure, validated at each step. The output matches the design system not by luck but by infrastructure.

This isn't a requirement to ship. It's the ceiling — what the workflow looks like at full maturity. Teams can start with a manual compliance check and work toward the three-layer bridge as their design system infrastructure matures.

<!-- [NEEDS: Jon to add a real example from Summer Friday or client work of the handoff workflow in practice] -->

**→ Continue to [Context Infrastructure for Designers](./context-infrastructure-for-designers.md)**
