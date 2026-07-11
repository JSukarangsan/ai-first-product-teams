# Decision: Ship Executable Products, Not a Static Playbook

**Date:** 2026-04-18
**Status:** Decided
**Decision maker:** Jon Sukarangsan

---

## The Decision

Stop building a static content site (Next.js + Nextra with gated markdown). Instead, ship the playbook as **executable Claude Code products** backed by a **workshop + consulting wrapper**.

The written content doesn't go away — it becomes course material inside the skills, not a standalone website.

---

## Why

### The market signal is clear

The Compass research (April 2026) confirms what the landscape already shows:

- Static paywalled content (Notion hubs, PDF libraries, gated markdown sites) is collapsing toward zero defensibility. Any competent user can regenerate a "guide to AI for product teams" with Claude in an afternoon.
- The creators producing $20K–$100K+/month are running: **free executable tool → paid training/community → high-ticket consulting**.
- The "course that runs inside Claude Code" format (Carl Vellotti, Brian Casel) is the breakout product shape of 2025–2026. It commands 10x the pricing of static content with real completion rates.

### We already built the hard part

| Asset | Status | What it is |
|---|---|---|
| **product-context-system** | Beta/production-ready | PM Kit Builder — guided interview + context kit generation, 8 bundled skills |
| **9 Claude Skills** in `github-artifacts/` | Complete, documented | Competitive analysis, design review, PRD analysis, research synthesis, sprint planning, user feedback, weekly review |
| **NYT Product engagement** | Phase 3 complete, extension pending | Real metrics: 50-70% faster prototyping, 50% fewer revisions, 70% reduction in handoff meetings |
| **NYT Marketing engagement** | Phase 1 complete | $60K engagement proving the methodology at enterprise scale |
| **2,500+ lines of playbook content** | 48% complete across 37 files | 4Cs framework, 8 agentic patterns, PM workflows, designer workflows |

The product-context-system is 80% generic already. The NYT-specific parts are a thin layer (mission context files, Glean integration, slide styling) that can be extracted in 2-3 days.

### The static site has the wrong economics

Building the Nextra site as currently planned means:
- Writing 19 more partial pages (10-15 hours of Jon's time on content)
- Scaffolding and deploying a Next.js site (2-3 hours)
- Building email capture gating (1-2 hours)
- Result: a content site competing with every other AI playbook, defended only by Jon's voice

That same time spent on packaging the executable products yields:
- An open-source tool that proves competence (not claims it)
- A workshop product at 10-50x the implied value of a gated blog
- A consulting pipeline fed by people who installed the tool and want help

---

## What To Build (Three Layers)

### Layer 1: Free — Open-Source Claude Code Plugin

**What:** Generic version of the product-context-system, published as an installable Claude Code plugin.

**Scope of work (2-3 days):**
- Make `missions/` a user-populated directory with a `_template/` and one anonymized example
- Replace Glean hardcoding with pluggable search integration ("if an MCP search tool is available, use it")
- Strip NYT styling from slide-builder, ship with clean defaults
- Bundle 3-4 of the 9 skills as the free tier
- Write a README that positions it as "the PM Kit Builder for AI-native teams"
- Publish to GitHub, Claude Skills directory

**Why give it away:** The empty kit is free. The filled kit is consulting. Every PM who installs it realizes they need help building their context stack — and some percentage will pay for that.

### Layer 2: Mid-Ticket — Workshop ($1,500–$3,000)

**What:** "Ship Your AI-Native Stack in 10 Days" — 2-3 live sessions where attendees install the plugin, build their team's context library and prompt infrastructure, and leave with working artifacts.

**Format:** Workshop, not course. Workshops convert where courses leak — "90% of people who buy a course never finish it; people actually finish workshops" (2025-2026 creator data).

**Distribution:** LinkedIn (where the ICP lives), not Substack or a newsletter Jon hasn't built yet.

**Pricing basis:** Vellotti's comparable cohort is application-only at $500-$3,000. Jon's version includes more enterprise-ready tooling and real engagement proof.

### Layer 3: High-Ticket — Productized Consulting ($15K–$50K)

**What:** "AI-Native Operating System Install for Product Teams" — hands-on delivery of the same playbook, customized to the client's stack, team, and workflows.

**This already exists.** The NYT engagements are exactly this. The decision is to name it, price it, and make it repeatable:
- Context stack build-out (missions, team standards, decision frameworks)
- Skill suite customization (role-specific skills tuned to their tools and processes)
- 90-day adoption roadmap with champion recruitment and measurement
- Ongoing retainer for maintenance and scaling

**Proof points:** NYT Product (pilot metrics), NYT Marketing (Campaign Spine architecture), product-context-system as delivery vehicle.

---

## What To Do With the Existing Content

The 37 markdown files and 2,500+ lines of playbook content are not wasted. They become:

1. **Course material inside the skills** — The 4Cs framework, 8 agentic patterns, and PM workflow content become reference docs that the interactive course loads contextually. Not a static page — material that appears when the learner needs it.
2. **Workshop prep reading** — Attendees get the strategic content as pre-work before the live sessions. Higher perceived value than a blog post.
3. **Consulting deliverables** — The leadership model, change management, and measuring progress content becomes part of the high-ticket engagement output.
4. **LinkedIn content** — The best sections (bolt-on trap, 4Cs model, anti-patterns) become a 10-15 post series that drives workshop signups.

---

## What NOT To Build

- ~~Nextra static site with 34 gated markdown pages~~
- ~~Email capture gating system~~
- ~~Notion hub~~
- ~~PDF playbook~~
- ~~Substack newsletter (not yet — no distribution to monetize)~~

---

## Extraction Plan: product-context-system → Open-Source Plugin

### What's NYT-specific (to remove/genericize)

| Component | Current state | Generic version |
|---|---|---|
| `missions/cooking/` (5 files) | NYT Cooking context | Ship empty `missions/_template/` with instructions |
| `missions/games/`, `news/`, `growth/` | NYT stubs | Remove; users populate their own |
| Glean MCP in `.mcp.json` | NYT bearer token | Remove token; document as optional integration |
| Glean queries in intake flow | Hardcoded to NYT search | "If search MCP available, query here" pattern |
| Slide-builder NYT styling | NYT brand colors | Clean defaults, theme-configurable |
| PM standards references to NYT org | Scattered references | Replace with generic examples |

### What's already universal (ship as-is)

- 6-domain interview framework
- `assembly/intake.yaml` interview flow
- All 8 skills (feature-brief, update-context, discovery-synthesis, exec-preflight, log-decision, check-decisions, test-cases, slide-builder)
- Output kit structure (project.md, decisions.md, constraints.md, glossary.md, todo.md, CLAUDE.md)
- PM standards and artifact specs
- Document-first input mode detection
- Agent-driven architecture (no Python CLI)

### Steps

1. Fork or branch product-context-system
2. Strip NYT-specific content (list above)
3. Add `missions/_template/` with setup instructions
4. Make search integration pluggable
5. Write open-source README positioning it as the PM Kit Builder
6. Add LICENSE (MIT or Apache 2.0)
7. Publish to GitHub under Jon's account
8. Submit to Claude Skills directory / Anthropic's skills repo

---

## Validation Test (1 week)

Before investing in workshop packaging:

1. Publish the open-source plugin on GitHub
2. Write a 2-part LinkedIn post series for product leaders ("Why your AI tools produce garbage — and what to do about it" → "I open-sourced the PM Kit Builder we use with enterprise clients")
3. Offer 5 free 45-minute "Claude Code audit" calls to target ICP
4. **If 2+ of those 5 ask "can you do this for our team"** — the high-ticket lane is real and the workshop is worth building
5. If not — the issue is distribution, not format, and the next move is building audience before building product

---

## Revenue Model

| Layer | Price | Volume target | Annual potential |
|---|---|---|---|
| Open-source plugin | Free | 500+ installs Year 1 | $0 (lead gen) |
| Workshop cohort | $1,500–$3,000/seat | 4 cohorts/year, 10-15 seats | $60K–$180K |
| Productized consulting | $15K–$50K/engagement | 4-8 engagements/year | $60K–$400K |
| **Total** | | | **$120K–$580K** |

This excludes the existing NYT engagements ($60K marketing + extension pipeline on product side).

---

## Success Criteria

**30 days:**
- [ ] Open-source plugin published on GitHub
- [ ] LinkedIn post series live (2-3 posts)
- [ ] 5 audit calls completed
- [ ] Decision on workshop timing based on audit call signal

**90 days:**
- [ ] 100+ GitHub stars or installs
- [ ] First workshop cohort sold (or clear signal it's not ready)
- [ ] 1 new consulting lead from plugin/content pipeline

**6 months:**
- [ ] Workshop format validated with 2+ cohorts
- [ ] Consulting pipeline self-sustaining (not dependent on existing relationships)
- [ ] Product-context-system used by 3+ non-NYT teams
