# Content Audit & Source Mapping

Maps every page in `github-directory-structure-v2.md` to what content exists, where it lives, and what needs to be created.

**Status legend:**
- ✅ **Ready** — strong draft or source material, minimal work to produce the page
- 🟡 **Partial** — relevant content exists but needs synthesis, adaptation, or expansion
- 🔴 **Create** — no direct source; needs Jon to write from experience

---

## 0-intro/

### `the-bolt-on-trap.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `ia/drafts/4cs-framework-draft-v1.md` | Strong opening section: "Most product teams treat AI adoption as a tool problem… The gap isn't the tools. It's the operating model." — nearly publishable as-is |
| `docs-and-research/AI First Product Design.md` (Exec Summary) | "Teams that succeed with AI don't simply add new tools to old processes — they rethink the operating model from the ground up." Good supporting framing |

**Action:** Extract opening 3-4 paragraphs of `4cs-framework-draft-v1.md`, lightly edit for the playbook voice.

---

### `the-4cs-operating-model.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `ia/drafts/4cs-framework-draft-v1.md` | 12-15 min piece written for CPOs/VPs. Covers all four domains with depth, maturity model (L1–L5), case evidence from Linear/Vercel/Stripe. Strong draft. |
| `archive/working-docs/PHASE1_CONTENT_INVENTORY.md` | Validated at enterprise scale (700-person org). Notes interdependence model, diagnostic use |
| `docs-and-research/AI First Product Design.md` | "The AI-First Operating System" section reinforces the model |
| `nyt-product/archive/proposal/engagement proposal v4.md` | Original enterprise application of 4 C's |

**Action:** `4cs-framework-draft-v1.md` is the primary draft. Needs Jon's edit pass and the interdependence diagram described but not yet made visual.

---

### `how-to-use-this-playbook.md`
**Status: 🔴 Create**

| Source | What's There |
|---|---|
| `ia/github-directory-structure-v2.md` | Entry points by role defined (practitioner / PM / designer / leader) |

**Action:** Short page (~300 words). Jon writes. Use the role-based entry points from the IA as the scaffold.

---

## 1-context-as-infrastructure/

### `overview.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `docs-and-research/AI First Product Design.md` | "The AI-First Operating System" — context, memory, tools as the infrastructure layer. Substantive section. |
| `Evissa/content/drafts/.../linkedin-3-ai-problems-overview-jan-12.md` | "We all have the same AI. The difference is organizational architecture." Strong hook + Problem 4 (hidden context problem) |
| `Evissa/content/ideas/backlog/four-ai-problems-2026-idea.md` | "Context (Hidden)" — why shared organizational memory is the unsolved problem |

**Action:** Synthesize the three sources. Overview is the "why it matters" page — lead with the insight, not the framework.

---

### `the-context-stack.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `docs-and-research/AI First Product Design.md` | Full "Context + Memory + Tools" section — memory (persistent vs. session), retrieval, tools. One of the strongest sections in the doc. |
| `Evissa/context/core/brand-voice.md` | CMT Framework referenced throughout (Context + Memory + Tools) |
| `nyt-product/ENGAGEMENT_OVERVIEW.md` | Tool adoption assessment (Figma Make, Copilot, Claude, NotebookLM, Glean, Gemini) — real stack evidence |

**Action:** `AI First Product Design.md` is the primary source. Lift and adapt with concrete examples from NYT engagement doc.

---

### `context-engineering-as-a-skill.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `Evissa/content/drafts/.../linkedin-3-enablement-patterns-jan-14.md` | Pattern 1 (System Instructions) + Pattern 2 (Skills as middleware) — 950 words, near-publishable |
| `Evissa/claude-skills-repo-outline.md` | "Skills as Governance" concept — institutional knowledge as executable middleware |
| `docs-and-research/AI First Product Design.md` | Design systems as AI infrastructure angle |

**Gap:** Writing for models vs. writing for humans, context hygiene specifics — not explicitly covered in any source.

**Action:** Evissa enablement patterns draft is the backbone. Jon needs to add the "writing for models" distinction and hygiene principles.

---

### `context-as-team-infrastructure.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `Evissa/content/ideas/backlog/four-ai-problems-2026-idea.md` | "Problem 4: Context" — shared org memory, context bridges, the multiplication effect |
| `Evissa/content/drafts/.../linkedin-3-enablement-patterns-jan-14.md` | CLAUDE.md as shared team context ("one source of truth") |
| `nyt-product/ENGAGEMENT_OVERVIEW.md` | Cross-functional coordination as discovery area — real org pattern |

**Gap:** "Context debt" concept and anti-patterns (context hoarding, prompt chaos, drift) — directionally present in Evissa but not fully developed.

**Action:** Synthesize the Evissa sources, add anti-patterns. Jon validates from real client experience.

---

### `artifacts-and-tools.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `Evissa/claude-skills-repo-outline.md` | Blueprint for 12 skills in 3 patterns (Knowledge Capture, Thinking Partner, Interface Enforcement) |
| `github-artifacts/` | Folder exists, content TBD |
| `nyt-product/.claude/skills/questionnaire-to-csv/` | Real working skill with SKILL.md, README, tests — production example |
| Jon's CLAUDE.md (global) | MCP best practices doc — directly usable |

**Gap:** Actual SKILL.md files don't exist yet beyond the questionnaire-to-csv one. System instruction templates need assembly.

**Action:** The questionnaire-to-csv skill is the only production-ready example. Evissa blueprint is the plan. Need to create 2-3 actual SKILL.md examples before this page can ship.

---

## 2-workflows-that-assume-ai/

### `overview.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `ia/drafts/8-agentic-patterns-draft-v1.md` | 8 universal patterns with real company examples (HubSpot, Amplitude, Stripe, Linear) |
| `Evissa/content/drafts/.../linkedin-3-ai-problems-overview-jan-12.md` | "Most AI adoption is 20% tools, 80% workflow design" — strong overview framing |
| `nyt-product/archive/proposal/engagement proposal v4.md` | Enterprise context for workflow transformation |

**Action:** Lead with the Evissa "workflow design" framing, use one complete pattern example from the 8-patterns draft as the worked example.

---

### `discovery-and-research.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `nyt-product/comms/discovery/captured notes.md` | Real discovery workflow from an active engagement |
| `nyt-product/ENGAGEMENT_OVERVIEW.md` | Stakeholder questionnaire, discovery workshop, 6-workflow-area mapping — actual process |
| `Evissa/agents/product-management-expert.md` | Competitive intelligence agent, user research synthesis agent patterns |
| `archive/working-docs/PHASE1_CONTENT_INVENTORY.md` | Competitive intelligence pipeline, research synthesis agent examples |

**Action:** NYT engagement is a real, recent example of this workflow. Use it as the case study backbone (anonymized if needed). Evissa patterns fill the technical detail.

---

### `product-development.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `nyt-product/ai-native-lifecycle.md` | Full Shape Up–adapted AI-native product lifecycle (Shaping → Prototyping → Building → Measuring) |
| `ia/drafts/8-agentic-patterns-draft-v1.md` | PRD generation, code review, documentation automation patterns |
| `ia/drafts/tooling-architecture-draft-v1.md` | Tool stack for product development workflows |
| `nyt-product/archive/engagement/scope/phase-2-design.md` | Workflow design phase detail |

**Action:** `ai-native-lifecycle.md` is underused — strong source. Combine with 8-patterns draft for the specific workflow patterns.

---

### `operations-and-quality.md`
**Status: 🔴 Create**

| Source | What's There |
|---|---|
| `Evissa/agents/` | Weekly reviewer (strategic ops), content writer (quality gate) — directional only |
| `ia/drafts/8-agentic-patterns-draft-v1.md` | Pattern 3 (Automated QA → Human Oversight) and Pattern 5 (Proactive Issue Detection) |
| `archive/working-docs/PHASE1_CONTENT_INVENTORY.md` | Evals framework (45-60 min/week quality assurance) from course |

**Gap:** No direct source on incident response agents, documentation-as-byproduct, or QA automation in a product team context.

**Action:** Jon writes from experience. 8-patterns draft provides the structural patterns; Jon populates with real examples.

---

### `content-and-communication.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `Evissa/.claude/agents/content-writer.md` | 11.6KB production agent — full content production system |
| `Evissa/.claude/agents/weekly-reviewer.md` | 16.2KB — strategic planning + content pipeline management |
| `Evissa/context/core/content-framework.md` | Full Workflow Content Engine pattern (extract → demonstrate → post → nurture) |
| `Evissa/.claude/agents/case-study-writer.md` | Stakeholder reporting / documentation pattern |

**Action:** This is the most fully documented workflow in the entire repo. Evissa content engine is the worked example — needs light adaptation from "content agency" framing to "product team" framing.

---

## 3-ai-native-pm/

**Section rebuilt 2026-03-22.** 3 stub files replaced with 8 full files. Sources: `ia/outlines/ai-pm-playbook-outline.md`, `ia/drafts/ai-pm-playbook-draft-v1.md`, `docs-and-research/AI First Product Design.md`, `materials/ai-product-manager-playbook.md`.

### `overview.md`
**Status: ✅ Ready**

Full 70/30 thesis, what gets automated, what remains, day-in-the-life vignette, section nav. Synthesized from all PM source material. No gaps.

---

### `the-new-operating-model.md`
**Status: ✅ Ready**

Before/after time allocation table, what changes/what doesn't, all 4 career paths with detail (compensation, companies, skills, transition path), what "good" looks like vs. lagging PM. No gaps.

---

### `workflow-discovery-and-synthesis.md`
**Status: 🟡 Partial**

Full workflow documented: old vs. new, 5-step process, parallel agents pattern, what AI can't do, tooling section. Flagged for Jon input on specific client tooling examples and synthesis prompts from direct experience.

**Needs Jon:** Specific tool stack from client engagements. Synthesis prompts that have worked in practice.

---

### `workflow-planning-and-specs.md`
**Status: 🟡 Partial**

Shape → prompt → first draft → judgment pass workflow. PRD as executable context. Multi-perspective reviewer agents pattern (ccforpms). Ticket generation workflow. Competitive strategy workflow. What AI misses every time. Flagged for Jon input on competitive intel tooling.

**Needs Jon:** Specific competitive intelligence setup from client work. Prompt patterns that worked.

---

### `workflow-stakeholder-comms.md`
**Status: 🟡 Partial**

Prototype over deck (with AI enablement via Claude Code/Cursor/V0). AI-generated briefings (what to trust, what to rewrite). Roadmap reviews using live data. Decisions log as async infrastructure. Vibe coding for demos. Flagged for Jon's direct examples.

**Needs Jon:** Specific examples where prototype-not-deck changed a stakeholder conversation. Direct client experience to make demo section credible.

---

### `context-infrastructure-for-pms.md`
**Status: 🟡 Partial**

PM as context engineer framing. Brief as live infrastructure (not document). CLAUDE.md ownership. Decisions log (format, maintenance, why it works). Context debt symptoms and diagnosis. 5-question quick audit. Flagged for Jon input on client case.

**Needs Jon:** Specific client example of context debt causing visible problems and the impact when addressed.

---

### `anti-patterns.md`
**Status: 🟡 Partial**

5 anti-patterns written: individual productivity vs. team leverage, skipping context investment, abdicating judgment, prompt chaos, over-automating under-deciding. Flagged for Jon's additions and validation — this section is the highest credibility-building opportunity.

**Needs Jon:** 2-3 additional anti-patterns from direct experience. Validation that the 5 existing ones are accurate from real PM observation. A client example for the context debt anti-pattern.

---

### `artifacts-and-templates.md`
**Status: ✅ Ready**

All 4 artifacts created with full usable templates:
1. Context Brief Template (structured for AI retrieval + human reading)
2. AI-Native PRD Template (structured for ticket generation + includes generation prompt)
3. Workflow Design Canvas (current state → AI opportunity assessment → redesigned workflow)
4. Skills Assessment Rubric (new / evolved / unchanged skills, 1-5 scoring, evidence fields)

Jon validation pass recommended on skills rubric specifically.

---

## 4-ai-native-designer/

### `overview.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `ia/drafts/ai-native-designer-research.md` | Full overview section written — "role isn't disappearing, it's splitting", the prerequisite most teams miss, static deliverables framing |
| `docs-and-research/AI First Product Design.md` | "Designing With Intent" and "New Ways of Working" sections |
| `docs-and-research/emerging-design-techniques-research.md` | Supporting research |

**Action:** `ai-native-designer-research.md` is the primary source — the overview section is already written. Light edit pass.

---

### `the-non-linear-design-process.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `ia/drafts/ai-native-designer-research.md` | Full section on the non-linear process — four moments defined, context compounding explained, Josh Armantrout / DOSS example included |

**Action:** Lift directly. This is one of the strongest pieces of writing in the project.

---

### `moment-1-create-choices.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `ia/drafts/ai-native-designer-research.md` | Detailed coverage — brief as first prompt, talking through problems, vanilla HTML first, 3 directions simultaneously, Claude Code vs Cursor rationale |

**Action:** Extract and format as standalone page.

---

### `moment-2-iterate.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `ia/drafts/ai-native-designer-research.md` | 8-10 variants in minutes, screenshot-as-prompt, edge cases, social cost of iteration |

**Action:** Extract and format as standalone page.

---

### `moment-3-make-choices.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `ia/drafts/ai-native-designer-research.md` | Demos over memos, working link not a deck, designer as facilitator, the unsolved sharing problem (localhost → stakeholders) |

**Action:** Extract and format as standalone page.

---

### `moment-4-ship.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `ia/drafts/ai-native-designer-research.md` | Prototype link as handoff, no translation, DS compliance check, three-layer bridge (Figma MCP + DS MCP + Code Connect) |
| `nyt-product/comms/discovery/figma-enterprise-pilot-transcript.md` | Real Figma enterprise pilot context |
| `docs-and-research/AI First Product Design.md` | Design-to-code section |

**Gap:** The three-layer bridge (Figma MCP + Design System MCP + Code Connect) is described conceptually but no worked example exists.

**Action:** Research note exists. Jon validates/expands the handoff pipeline with a concrete example.

---

### `context-infrastructure-for-designers.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `docs-and-research/AI First Product Design.md` | "AI-Ready Design Systems" — design systems that encode intent, not just visual appearance |
| `Evissa/agents/product-design-expert.md` | Design system maintenance, intent-based routing, bidirectional pipeline |
| `nyt-product/ENGAGEMENT_OVERVIEW.md` | Design system management as a discovery area — real org context |
| `docs-and-research/emerging-design-techniques-research.md` | Supporting research on design infrastructure |

**Gap:** Figma variables ↔ code token alignment specifics — referenced in IA but not documented in sources.

**Action:** `AI First Product Design.md` is the strongest source. Jon fills the Figma/token alignment detail from direct experience.

---

### `anti-patterns.md`
**Status: ✅ Ready**

| Source | What's There |
|---|---|
| `ia/drafts/ai-native-designer-research.md` | Anti-patterns section exists — prompt-dumping, recreating production UI, staying in Figma too long, prototype as deliverable, skipping DS alignment |

**Action:** Lift and format. May want Jon to add 1-2 from real experience.

---

### `artifacts-and-templates.md`
**Status: 🔴 Create**

| Source | What's There |
|---|---|
| `Evissa/agents/product-design-expert.md` | Framework outline for design artifacts |
| `nyt-product/comms/discovery/` | Discovery process artifacts |

**Gap:** Non-linear process canvas, context kit template, starter skill library for designers, DS alignment checklist — none exist as actual files.

**Action:** These need to be built. Highest-value artifacts for this section. Jon defines the format; Claude drafts.

---

## 5-leading-the-shift/

### `the-leadership-model.md`
**Status: 🔴 Create**

| Source | What's There |
|---|---|
| `Evissa/context/strategy/q1-2026-stealth-job-search.md` | Three-narrative approach, leadership positioning, what it means to lead vs. sponsor AI transformation |
| `docs-and-research/AI First Product Design.md` | Exec summary framing on what leaders do differently |

**Gap:** No direct source on what AI-native leadership looks like day-to-day. This is Jon's POV.

**Action:** Jon writes. The job search strategy doc has the positioning instincts — use as raw material for the leadership POV.

---

### `change-management.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `nyt-product/ENGAGEMENT_OVERVIEW.md` | Governance, compliance mapping, stakeholder alignment — real engagement context |
| `nyt-product/archive/engagement/scope/phase-1-discovery.md` | Current state assessment, baseline metrics, resistance mapping |
| `archive/working-docs/PHASE1_CONTENT_INVENTORY.md` | Notes course change management module and "Three Layers of Trust" |

**Gap:** Adoption arc, sequencing the change, resistance pattern specifics — referenced in course but files not confirmed present.

**Action:** NYT engagement is a live case study for this. Jon writes the framework; real NYT discovery patterns provide the evidence.

---

### `building-the-team.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `docs-and-research/AI First Product Design.md` | "Redefining Teams and Roles" section — new roles (AI Ops, Design Engineering), org structure evolution |
| `Evissa/content/ideas/backlog/` | "New Team Pyramid" idea — AI-native org structure concept |
| `Evissa/agents/` (all three expert agents) | Role definitions for PM, Designer, Engineer in AI-native context |

**Gap:** The 90-day transformation roadmap is referenced across multiple sources but no canonical document exists.

**Action:** Synthesize the three expert agent frameworks + `AI First Product Design.md` roles section. Jon writes the 90-day roadmap from scratch.

---

### `measuring-progress.md`
**Status: 🟡 Partial**

| Source | What's There |
|---|---|
| `archive/working-docs/PHASE1_CONTENT_INVENTORY.md` | Case study metrics: 27% revenue growth, 4,242% ROI, 2x product cycle speed (Procurement SaaS) |
| `nyt-product/archive/proposal/engagement proposal v4.md` | ROI projections: 20% velocity increase, 50% time reduction, 30% fewer revisions |
| Course materials (referenced) | Evals rubric (45-60 min/week), KPI framework |

**Gap:** Leading vs. lagging indicators framework is not written anywhere. "How to know it's working" requires Jon's judgment.

**Action:** Real metrics exist from multiple sources. Jon writes the framework for *how* to measure; Claude assembles the evidence.

---

## Summary

| Section | Ready | Partial | Create |
|---|---|---|---|
| 0-intro/ | 2 | 0 | 1 |
| 1-context-as-infrastructure/ | 2 | 3 | 0 |
| 2-workflows-that-assume-ai/ | 2 | 2 | 1 |
| 3-ai-native-pm/ | 3 | 5 | 0 |
| 4-ai-native-designer/ | 5 | 3 | 1 |
| 5-leading-the-shift/ | 0 | 2 | 2 |
| **Total** | **14** | **15** | **5** |

**Section 3 (AI-Native PM) rebuilt 2026-03-22:** Expanded from 3 stub files to 8 full files. 3 files Ready, 5 Partial pending Jon's validation and direct experience additions (especially anti-patterns, client examples, and tooling specifics).

**Strongest sections to write first** (most source material): Section 4 (AI-Native Designer), then Section 0 (Intro / 4 C's), then Section 1 (Context).

**Sections requiring most Jon input**: Section 5 (Leading the Shift), `how-to-use-this-playbook.md`, anti-pattern gaps across Section 3.

**Artifacts that need to be built before pages can ship**: SKILL.md examples (2-3), AI-native PRD template, designer context kit template.

---

## Key Source Files (Quick Reference)

| File | Covers |
|---|---|
| `docs-and-research/AI First Product Design.md` | 4 C's overview, context stack, design with intent, redefining roles, ROI |
| `ia/drafts/4cs-framework-draft-v1.md` | 4 C's full framework draft — bolt-on trap, maturity model, enterprise evidence |
| `ia/drafts/ai-native-designer-research.md` | All four designer moments, non-linear process, anti-patterns |
| `ia/drafts/ai-pm-playbook-draft-v1.md` | AI PM role draft — needs review |
| `ia/drafts/8-agentic-patterns-draft-v1.md` | 8 agentic patterns with real company examples |
| `nyt-product/ai-native-lifecycle.md` | AI-native product lifecycle (Shape Up adapted) |
| `nyt-product/ENGAGEMENT_OVERVIEW.md` | Real engagement: discovery, phases, ROI framework |
| `nyt-product/archive/proposal/engagement proposal v4.md` | Original 4 C's application, Navigator framework, ROI projections |
| `Evissa/content/drafts/.../linkedin-3-enablement-patterns-jan-14.md` | System instructions, skills as middleware, golden datasets |
| `Evissa/content/ideas/backlog/four-ai-problems-2026-idea.md` | 4 AI problems — context bridges, enablement, building, memory |
| `Evissa/context/core/content-framework.md` | Workflow content engine (Section 2 worked example) |
| `docs-and-research/emerging-design-techniques-research.md` | Design technique research (Section 4 support) |
| `docs-and-research/Cursor-for-PMs-transcript.md` | PM tooling context (Section 3 support) |
