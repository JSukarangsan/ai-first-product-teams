# Artifacts & Tools

The context infrastructure made concrete. These are the actual files, configs, and templates used in production.

---

## Context Brief Template

A structured starting point for project-level context. Set up at project kickoff, update continuously throughout.

<!-- [CREATE: Build the actual template. Sections: project overview, constraints, design system reference, decisions log, what not to do.] -->

---

## System Instruction Library

A collection of CLAUDE.md templates organized by use case:
- Product team (general)
- Design workflow
- Engineering workflow
- Content production
- Cross-functional coordination

<!-- [CREATE: Pull from Evissa CLAUDE.md patterns and Jon's global CLAUDE.md. Each template should be immediately usable.] -->

---

## MCP Server Configurations

Working MCP setups for the most common integrations:
- Notion (HTTP) — knowledge base, decisions, research
- Figma (via MCP) — design system, component access
- GitHub — codebase context

Reference the project's MCP standards (`/docs/WEBSITE_INFRA_PLAN.md` and global CLAUDE.md) for setup patterns.

<!-- [PARTIAL: Jon's global CLAUDE.md has the MCP best practices. Extract the setup patterns. The Figma MCP note (returns 405) needs to be verified current.] -->

---

## Claude Skills Collection

Production-ready skills organized by pattern:

**Knowledge Capture**
- `consultation-pattern-miner` — extract recurring patterns from client calls
- `framework-extractor` — surface implicit mental models from client work

**Thinking Partner**
- `riff-on-it` — divergent → convergent dialogue for exploration
- `inversion-exercise` — flip assumptions to expose constraints

**Interface Enforcement**
- `acceptance-criteria-enforcer` — PM→Engineering handoff validation
- `design-spec-readiness` — Design→Engineering handoff check
- `brand-voice` — content quality gate

<!-- [PARTIAL: Blueprint exists in Evissa claude-skills-repo-outline.md. Need to create actual SKILL.md files. questionnaire-to-csv in nyt-product is the only current production example — use as format reference.] -->
