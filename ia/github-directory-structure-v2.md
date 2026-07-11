# AI-First Product Teams Playbook — IA v2

---

## The Argument

> AI-native teams don't use AI as a tool — they build context as infrastructure, then design workflows that assume it exists.

Everything in this playbook is proof of that argument.

---

## Folder Structure

```
materials/
│
├── 0-intro/
│   ├── the-bolt-on-trap.md
│   ├── the-4cs-operating-model.md
│   └── how-to-use-this-playbook.md
│
├── 1-context-as-infrastructure/
│   ├── overview.md
│   ├── the-context-stack.md
│   ├── context-engineering-as-a-skill.md
│   ├── context-as-team-infrastructure.md
│   └── artifacts-and-tools.md
│
├── 2-workflows-that-assume-ai/
│   ├── overview.md
│   ├── discovery-and-research.md
│   ├── product-development.md
│   ├── operations-and-quality.md
│   └── content-and-communication.md
│
├── 3-ai-native-pm/
│   ├── overview.md
│   ├── the-role-in-full.md
│   └── artifacts-and-templates.md
│
├── 4-ai-native-designer/
│   ├── overview.md
│   ├── the-non-linear-design-process.md
│   ├── moment-1-create-choices.md
│   ├── moment-2-iterate.md
│   ├── moment-3-make-choices.md
│   ├── moment-4-ship.md
│   ├── context-infrastructure-for-designers.md
│   ├── anti-patterns.md
│   └── artifacts-and-templates.md
│
└── 5-leading-the-shift/
    ├── the-leadership-model.md
    ├── change-management.md
    ├── building-the-team.md
    └── measuring-progress.md
```

---

## Page-Level Detail

### 0-intro/

| File | Content | Access |
|---|---|---|
| `the-bolt-on-trap.md` | Why most AI adoption stalls; what rebuilding around AI actually means | PUBLIC |
| `the-4cs-operating-model.md` | The thesis + 4 C's overview + interdependence diagram | PUBLIC |
| `how-to-use-this-playbook.md` | Entry points by role (practitioner / PM / designer / leader) | PUBLIC |

---

### 1-context-as-infrastructure/

| File | Content | Access |
|---|---|---|
| `overview.md` | Context is not a prompt — it's a team resource; why it's the new competitive advantage | PUBLIC |
| `the-context-stack.md` | Memory (persistent vs. session), retrieval, tools, instructions as policy | GATED |
| `context-engineering-as-a-skill.md` | What it is, writing for models vs. humans, context hygiene, templates | GATED |
| `context-as-team-infrastructure.md` | Shared vs. individual context, who owns it, context debt, anti-patterns | GATED |
| `artifacts-and-tools.md` | Context brief template, system instruction library, MCP configs, Claude Skills | GATED |

---

### 2-workflows-that-assume-ai/

| File | Content | Access |
|---|---|---|
| `overview.md` | Designed for AI vs. adapted for AI; three workflow archetypes; one worked example | PUBLIC |
| `discovery-and-research.md` | Competitive intelligence pipeline, user research synthesis agent, market signal monitoring | GATED |
| `product-development.md` | PRD generation + review workflow, spec-to-ticket pipeline, code review + docs loop | GATED |
| `operations-and-quality.md` | Incident response agent, QA automation, documentation-as-byproduct | GATED |
| `content-and-communication.md` | Content production system (Evissa examples), internal comms automation, stakeholder reporting | GATED |

---

### 3-ai-native-pm/

| File | Content | Access |
|---|---|---|
| `overview.md` | What changes (and what doesn't); the context engineering responsibility; one day in the life | PUBLIC |
| `the-role-in-full.md` | Core responsibilities, what "good" looks like, required skills, team interactions, 30-day onboarding, anti-patterns | GATED |
| `artifacts-and-templates.md` | Context brief template, AI-native PRD template, workflow design canvas, skills assessment rubric | GATED |

---

### 4-ai-native-designer/

| File | Content | Access |
|---|---|---|
| `overview.md` | The role isn't disappearing — it's splitting; the prerequisite most teams miss; why static deliverables are the wrong model | PUBLIC |
| `the-non-linear-design-process.md` | Why design is no longer linear; the four moments; how context compounds across all four | PUBLIC |
| `moment-1-create-choices.md` | Brief as first prompt, talking through the problem, 3 directions simultaneously, vanilla HTML first, Claude Code vs. Cursor | GATED |
| `moment-2-iterate.md` | 8–10 variants in minutes, screenshot-as-prompt, edge cases without building each, the social cost of iteration | GATED |
| `moment-3-make-choices.md` | Demos over memos, share a working link, real-time exploration, designer as facilitator, the unsolved sharing problem | GATED |
| `moment-4-ship.md` | Prototype link IS the handoff, no translation, DS compliance check, three-layer bridge (Figma MCP + DS MCP + Code Connect) | GATED |
| `context-infrastructure-for-designers.md` | Context kit, design systems as AI infrastructure, Figma ↔ code token alignment, reusable skills, the bidirectional pipeline | GATED |
| `anti-patterns.md` | Prompt-dumping, recreating production UI, staying in Figma too long, treating prototype as deliverable, skipping DS alignment | GATED |
| `artifacts-and-templates.md` | Non-linear canvas, context kit template, starter skill library, DS alignment checklist, product review guide, handoff checklist | GATED |

---

### 5-leading-the-shift/

| File | Content | Access |
|---|---|---|
| `the-leadership-model.md` | What AI-native leadership looks like; sponsoring vs. leading transformation; building the internal case | GATED |
| `change-management.md` | Why transformation fails at the org level, adoption arc, how to sequence change, managing resistance, communication patterns | GATED |
| `building-the-team.md` | What to hire for, what to develop internally, org structure question, 90-day transformation roadmap | GATED |
| `measuring-progress.md` | What to measure, leading vs. lagging indicators, how to know it's working | GATED |

---

## Access Model

| Section | Free | Gated (email) |
|---|---|---|
| 0. Intro | Full | — |
| 1. Context as Infrastructure | `overview.md` | Everything else |
| 2. Workflows That Assume AI | `overview.md` | Full pattern library |
| 3. The AI-Native PM | `overview.md` | Full role + artifacts |
| 4. The AI-Native Designer | `overview.md` + `the-non-linear-design-process.md` | Full role + artifacts |
| 5. Leading the Shift | — | Full |

---

## Content Sources

| Section | Primary Source |
|---|---|
| 0. Intro | Original writing + `AI First Product Design.md` |
| 1. Context as Infrastructure | `AI First Product Design.md` (context/memory/tools) + Evissa Skills + MCP configs |
| 2. Workflows | Evissa production agents + patterns |
| 3. AI-Native PM | Course materials + original |
| 4. AI-Native Designer | NYT Non-Linear Design Process + `emerging-design-techniques-research.md` + Shopify/Casten transcript |
| 5. Leading the Shift | Original writing — Jon's direct voice |

---

## Open Questions

- [ ] Does the Intro need a short "about Jon" section or does that live elsewhere?
- [ ] Where does the "Work with Jon" CTA section live — footer, standalone page, end of Section 5?
- [ ] Are there more roles worth adding after launch? (Forward Deployed Engineer, Prompt Engineer)
