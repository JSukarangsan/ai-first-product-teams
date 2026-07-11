# Evissa Content Inventory for AI-First Product Teams Playbook

**Document Purpose:** Catalog all content assets from the Evissa project that are relevant to building an AI-First Product Teams Playbook.

**Scan Date:** January 12, 2026
**Thoroughness Level:** Very Thorough (616 files scanned)
**Status:** Complete Inventory

---

## EXECUTIVE SUMMARY

The Evissa project is a **personal operating system for content creation and AI consulting** containing extensive IP on AI-first team transformation, product team acceleration, and organizational change frameworks. 

### High-Value Assets Identified:
- **12 Claude Skills** (knowledge capture, thinking partner, interface enforcement patterns)
- **3 Expert Agent Roles** (PM, Design, Engineering) with agentic pattern frameworks
- **4 Core Strategic Content Frameworks** (Brand Voice, Content Engine, Operating Models, 4 AI Problems)
- **50+ Production-Ready Content Drafts** (frameworks, case studies, patterns)
- **7 Core Operating Agents** (content creation, planning, synthesis workflows)
- **Multiple Lead Magnets Ready** (golden datasets, skills library, context architecture guides)

---

## PART 1: AGENTS & AUTOMATION SYSTEMS

### 1.1 Claude Skills Repository (Planned)

**File:** `/Users/jonsukarangsan/Documents/apps/Evissa/claude-skills-repo-outline.md`
**Type:** Framework Blueprint
**Quality:** Ready-to-use (extensive outline, execution plan)
**Target Playbook Sections:** Technical Artifacts, Context Engineering Library

**Content Value:**
12 production-ready skills organized in 3 strategic patterns:

#### Pattern 1: Knowledge Capture & Organizational Memory (4 Skills)
1. **consultation-pattern-miner** - Extract recurring patterns from client discovery calls
2. **client-question-to-faq-builder** - Turn repeated questions into FAQ content
3. **framework-extractor-from-conversations** - Surface implicit mental models from client work
4. **dependency-mapper-for-ideas** - Map conceptual prerequisites for content/curriculum

#### Pattern 2: Strategic Thinking Partner (4 Skills)
1. **riff-on-it** - Multi-turn divergent→convergent dialogue for exploration
2. **collision-zone-thinking** - Combine unrelated domains for novel insights
3. **inversion-exercise** - Flip assumptions to expose constraints and risks
4. **meta-pattern-recognition** - Extract universal principles across contexts

#### Pattern 3: SOP & Interface Enforcement (4 Skills)
1. **acceptance-criteria-completeness-enforcer** - PM→Engineering handoff validation (5W2H)
2. **design-spec-implementation-readiness** - Design→Engineering handoff (8-state validation)
3. **brand-voice** - Content quality gate ensuring authentic voice
4. **pre-publish-compliance** - Multi-gate quality check before publishing

**Strategic Value:** 
- Addresses PM, Design, Eng role playbooks in the playbook
- Demonstrates how to enforce quality at critical handoffs
- Shows pattern for encoding institutional knowledge as executable middleware
- Ready-to-reproduce format: GitHub repo structure + template included

**Key Insight - "Skills as Governance":**
Skills aren't tools. They're institutional knowledge encoded as repeatable routines that non-experts can invoke. Example: Designer invokes `/review-design` and gets institutional knowledge of senior designer applied automatically.

**Status:** Blueprint complete, example execution needed

---

### 1.2 Content Creation Agents (Production)

**Location:** `/Users/jonsukarangsan/Documents/apps/Evissa/.claude/agents/`

#### Agent: content-writer
**File:** `content-writer.md`
**Type:** Agent Instruction Set
**Quality:** Production-ready (11.6KB, comprehensive)
**Target Playbook Sections:** Role Playbooks (Prompt Engineer), Technical Artifacts

**Key Capabilities:**
- Transforms structured ideas into social media content
- Maintains Jon's authentic voice (authoritative yet conversational)
- Platform-aware: LinkedIn vs Twitter vs Newsletter
- Signature structure: Hook → Context → Framework → Impact → Close
- Enforces anti-AI detection patterns

**Strategic Value:**
- Detailed voice guidelines applicable to any personal brand/executive
- Shows how to create consistent voice across 50+ posts without sounding robotic
- Includes LinkedIn-native formatting rules (no Markdown, emoji strategy, variable sentence length)
- Newsletter style (Benedict Evans analytical approach) differs from LinkedIn (punchy)
- Complete checklist for "does this sound like the real person?"

**Hero Content:**
Section on "Build in Public = Build Credibility":
- Show actual work, not just advice
- Document failures, not just wins
- Reference specific prompts, tools, outcomes
- Frame product mentions naturally (demonstrate → reference → invite)

---

#### Agent: weekly-reviewer
**File:** `weekly-reviewer.md`
**Type:** Strategic Planning Agent
**Quality:** Production-ready (16.2KB, comprehensive)
**Target Playbook Sections:** Operating Model (Content Architecture), Role Playbooks (Product Ops)

**Key Capabilities:**
- Automated Sunday digest + strategic planning
- Interactive planning process (asks questions first, then generates plan)
- Content pipeline management (backlog → ready → draft → published)
- Q4 strategy alignment and gap analysis
- Weekly content pillar identification

**Interesting Patterns:**
- **Phase 1 (Validate):** Review last week's activity, ask if accurate
- **Phase 2 (Direction):** Present 3 strategic options (A/B/C), user picks
- **Phase 3 (Preferences):** Ask about demo vs. framework split, visuals, sourcing
- **Phase 4 (Housekeeping):** Identify stale ideas (>30 days), archive
- **Then Generate:** Top-down content plan (pillars → newsletter → LinkedIn 5x → Twitter)

**Output:** Structured markdown file + console summary
**Success Definition:** Jon reads it in 3 minutes and knows exactly what to do

**Strategic Value:**
- Shows how to automate strategic planning (not just task management)
- Demonstrates interactive agent pattern: ask → analyze → recommend
- Teaches content architecture (5x LinkedIn = 40% framework + 50% demo + 10% experimental)
- Lead magnet identification built in (which posts could be repo/template/framework)
- Notion + Google Sheets integration for dynamic data

---

#### Agent: case-study-writer
**File:** `case-study-writer.md`
**Type:** Documentation Agent
**Quality:** Production-ready (4.7KB)
**Target Playbook Sections:** Technical Artifacts, Content Templates

**Key Capabilities:**
- Information gathering (asks targeted questions)
- Case study structure (Challenge → Solution → Results)
- Gamma prompt generation for visual design
- Quality enforcement: 2-3 specific metrics, compelling title, concrete outcomes

**Interesting Pattern:**
All case studies follow this structure:
- **Title**: [Client/Industry]: [Specific Outcome in Numbers]
- **The Challenge**: 2-3 punchy sentences (problem + business impact)
- **The Solution**: 3-4 sentences (approach + unique angle)
- **The Results**: 3+ metrics with specifics (%, $, time saved)
- **Optional Quote**: From client

**Strategic Value:**
Shows how to capture and structure client success stories systematically
Includes Gamma prompt generation (case study → design spec)

---

### 1.3 Expert Agent Roles (Research & Analysis)

**Location:** `/Users/jonsukarangsan/Documents/apps/Evissa/agents/`

These agents define expertise frameworks for three critical roles:

#### Agent: product-management-expert
**File:** `product-management-expert.md`
**Type:** Expert Framework
**Quality:** Raw/Draft (framework outline only)
**Target Playbook Sections:** Role Playbooks (AI PM)

**Framework Components:**
- **Three-Tiered Architecture**: Individual → Team → Organization
- **Agentic Patterns**: Feedback synthesis, autonomous prioritization, health monitoring, documentation, competitive intelligence, experimentation, orchestration
- **Tools Mapping**: Strategy, analytics, feedback, documentation, engineering integration, prototyping, competitive intelligence, automation
- **Key Metrics**:
  - 72% of PM teams using ML for prioritization
  - 85% improvement in quality score with AI assistance
  - $750K salary for "AI Agent PM" at Meta
  - 80% of roadmap prioritization automated by 2026

**Companies Studied:** HubSpot, Walmart International, HeliosX Group, Amplitude, Linear, Notion, Stripe

**Status:** Framework skeleton - needs deep dives on each agentic pattern

---

#### Agent: product-design-expert
**File:** `product-design-expert.md`
**Type:** Expert Framework
**Quality:** Raw/Draft
**Target Playbook Sections:** Role Playbooks (AI Designer)

**Framework Components:**
- **Three-Tiered Architecture**: Individual → Team → Organization
- **Agentic Patterns**: Multi-agent design system maintenance, intent-based routing, sequential design-to-dev pipelines, reflection-based iteration, human-in-the-loop, retrieval-augmented design, collaborative workshops
- **Tools Mapping**: Prompt-to-design, visual generation, research agents, collaboration, automation
- **Key Metrics**:
  - 51% of Figma users building agents
  - 70% reduction in design-to-code time
  - AI capability doubling every 4 months
  - 1:15 designer-to-developer ratio by 2026

**Companies Studied:** Linear, Figma, Notion, Fujitsu, Microsoft, Meta, Google

---

#### Agent: engineering-expert
**File:** `engineering-expert.md`
**Type:** Expert Framework
**Quality:** Raw/Draft
**Target Playbook Sections:** Role Playbooks (Forward Deployed Eng)

**Framework Components:**
- **Three-Tiered Architecture**: Individual → Team → Organization
- **Agentic Patterns**: Code-to-production acceleration, intelligent code review, autonomous testing, incident detection, documentation, dependency management, impact analysis
- **Tools Mapping**: Coding assistants, review automation, testing, CI/CD, monitoring, security, documentation
- **Key Metrics**:
  - 80%+ GitHub Copilot adoption
  - 40-60% of routine tasks automated
  - 2-3x feature velocity with same headcount
  - 30-40% of PRs auto-merged
  - 70-85% test coverage from agents

**Companies Studied:** GitHub, Stripe, Vercel, Supabase, Linear, Anthropic

---

## PART 2: STRATEGIC FRAMEWORKS & OPERATING MODELS

### 2.1 Content Framework: Workflow Engine Strategy

**File:** `/Users/jonsukarangsan/Documents/apps/Evissa/context/core/content-framework.md`
**Type:** Operating Model
**Quality:** Ready-to-use (250 lines, production framework)
**Target Playbook Sections:** Operating Model (Content as Distribution), Lead Gen Strategy

**Core Concept:** "Workflow Content Engine Pattern"
Extract one internal workflow weekly → Transform into:
1. Demonstration (3-5 min video)
2. Framework (template, prompt library, repo)
3. LinkedIn Post (hook + preview + offer)
4. Lead Magnet (repo/template/framework/tool config)
5. Email Sequence (nurture toward course/consulting)

**Weekly Cadence:**
- **Monday (ID)**: What internal workflow can be extracted?
- **Tue-Wed (DOC)**: Record 3-5 min screen video with narration
- **Wed-Thu (MAGNET)**: Create lead magnet (code repo, template, framework)
- **Thu-Fri (CONTENT)**: LinkedIn post + email sequence

**LinkedIn Post Template:**
```
[HOOK - Problem statement with time saved]
[FRAMEWORK - 3-5 bullets with specifics]
⚡ Step 1: [What it does]
⚡ Step 2: [What it does]
[RESULT/IMPACT]
Saves ~[X] hours/week. Improves [metric]. Cost: [tool costs].
[CTA]
Drop a comment if you want the full [workflow/template/prompt library].
[CONTEXT - Optional]
Building these workflows for product teams. Weekly new ones. Ideas?
```

**Content Mix Guidelines:**
- LinkedIn 5x/week: 50% demo/build, 50% thought leadership
- What NOT to do: Generic tips, tool tutorials, agency focus (unless secondary), overpromising
- What TO do: Show actual work, include specific numbers, frame as "here's what I built", give value first, invite conversation

**Attio Integration:**
Nurture sequences triggered by lead magnet capture:
- Day 0: Deliver asset
- Day 2-3: "How's it working? Questions?"
- Day 5-10: Related framework/tip
- Day 15: Course early access offer
- Personalized sequences for different ICPs (agency vs. high-intent vs. builders)

**Strategic Value:**
This pattern is **repeatable, measurable, and defensible**. It's not "create viral content"—it's "extract real work → demonstrate competence → generate leads → nurture to products/services."

**Workflows Already Extracted (Planning):**
- Case Study Generation (completed, 2K views)
- Lead Scoring Automation (Airtable + Claude + Lindy)
- Competitive Intelligence System (Apify + Claude + Airtable)
- Research Synthesis (multi-source analysis)
- Planned for Q1: Design review automation, content repurposing, design system audit, onboarding generator

---

### 2.2 Brand Voice Guide

**File:** `/Users/jonsukarangsan/Documents/apps/Evissa/context/core/brand-voice.md`
**Type:** Operating Model / Style Guide
**Quality:** Ready-to-use (861 lines, extremely detailed)
**Target Playbook Sections:** Operating Model (Voice & Positioning), Role Playbooks (Prompt Eng)

**Core Positioning:**
- **Translator** (Fortune 500 expertise → accessible frameworks)
- **Builder** (shipping real work, not just talking)
- **Pattern Spotter** (seeing trends across product teams)

**Voice Characteristics:**
- **Authoritative yet conversational**: Expert insights without condescension
- **Forward-looking**: Focus on transformation and real change
- **Actionable**: Practical frameworks over abstract theory
- **Personal**: Use "I" and "you" to create connection

**Signature Structure (ROTATE):**
```
[HOOK - Personal story or bold statement]

[CONTEXT - Set up the insight with specifics]

Key points:
• Point 1 with specific outcome
• Point 2 with measurable result
• Point 3 with practical application

[IMPACT - Show real results and transformation]

[CLOSE - Actionable takeaway or invitation to dialogue]
```

**Critical Rules:**

**LinkedIn Formatting (NOT Markdown):**
- Headers: emoji + text ("🎯 The Framework") NOT ## 
- Emphasis: CAPS or repetition, NOT **bold**
- Lists: Rotate between • bullets, 👉 emoji, or no bullets
- NO em-dashes (—), use periods or parentheticals
- Line breaks for rhythm

**Variable Emoji Strategy:**
- Framework posts: 3-5 emojis
- Story posts: 1-2 emojis
- Quick hits: 0-2 emojis  
- Text-only posts: 20-30% of time
- CRITICAL: Never same emoji pattern twice in a row
- Safe emojis: 👉 ✓ → • ✗ 🎯 💡 🔧 📊 🧠 ⚙️ 🚨 👇

**CTA Variety (Rotate):**
- 20% no CTA (clean finish)
- 30% question ("You seeing this too?")
- 20% soft invite ("Drop a comment")
- 15% direct link ("Wrote about this")
- 15% continuation ("Part 2 coming")

**Content Philosophy: Every.to Approach**
"DO → Document → Share → Build Credibility"

Real examples beat advice:
- "Built X for client, here's what happened"
- "Tested Y, failed 3 times, here's what worked"
- "Recording course content this week, here's the actual workflow"
- "Tried with 3 agencies, 2 worked, 1 didn't, here's why"

**Hero Content Section: "Anti-AI Detection Checklist"**

Post-level variation:
- [ ] Different structure than last 2 posts?
- [ ] Emoji count varies from last post?
- [ ] Sentence lengths mixed?
- [ ] Different hook style?
- [ ] CTA different from last 2?
- [ ] No Markdown formatting?
- [ ] No em-dashes?

Human authenticity signals:
- Casual elements: "Real talk", "tbh", "honestly", contractions everywhere
- Natural flow: Parenthetical asides, regular dashes, sentence fragments
- Imperfection: Repetition for emphasis, natural transitions, trailing thoughts
- Dramatic sentence length variation

**AI-Flagged Phrases to NEVER Use:**
- "Let's dive in" / "Let's dive deep"
- "Here's the thing" / "Let me break it down"
- "At the end of the day" / "The bottom line is"
- "Let's unpack this" / "Game-changer"
- "Transform your [X]" / "Take your [X] to next level"

**Newsletter Style (Benedict Evans Approach)**
Different from LinkedIn:
- Long-form (1,500-2,500 words)
- Analytical, reflective tone
- 4-6 sentence paragraphs
- Markdown formatting (##, **bold**, *italics*)
- Conversational: "What's interesting is...", "The pattern emerges..."
- Third-person observation over first-person declaration
- "What does this mean?" not "Here's what you should do"

**Key Frameworks Referenced:**
- **CMT**: Context + Memory + Tools
- **CRAFT**: AI transformation management
- **5 AI-First Design Principles**: Core methodology
- **Before/After Pattern**: Client transformation stories

**Strategic Value:**
This is the **definitive guide to avoiding AI-generated content detection**. It covers voice, structure, formatting, emoji strategy, anti-patterns, and human signals. Could be adapted for any executive/brand building authentic voice.

---

### 2.3 "4 AI Problems" Framework (Development)

**File:** `/Users/jonsukarangsan/Documents/apps/Evissa/content/ideas/backlog/four-ai-problems-2026-idea.md`
**Type:** Emerging Framework
**Quality:** High-quality idea stage (ready to develop into full content)
**Target Playbook Sections:** Operating Model (4 C's variant), Strategic Patterns

**Core Concept:**
Product teams winning with AI aren't the ones with best models/budgets. They're solving 4 implementation problems everyone else is still debating:

#### Problem 1: Integration 🔗
**The Issue:** Context lives in Slack, Linear, Figma. AI lives in Cursor. Engineers manually re-explain everything every time.

**The Solution:** Context Bridges - GitHub Action creates AI-readable JSON when tickets move to "Ready for Dev". AI reads decisions automatically. AI-to-AI communication, not human-to-AI every time.

#### Problem 2: Enablement 🎯
**The Issue:** Giving people ChatGPT Plus isn't enablement. Non-technical users can't work with AI as effectively as engineers.

**The Solution:** Three patterns that work:
- **System Instructions**: CLAUDE.md files (update once, everyone gets it)
- **Repeatable Routines**: `/review-design` = complete review in 30 seconds
- **Golden Datasets**: Test with 200-character names, international addresses, edge cases

**Result:** Designers who couldn't code now generate components and test edge cases.

#### Problem 3: Building 🏗️
**The Issue:** AI doesn't make designers faster. It makes them builders. But teams need safe infrastructure.

**The Solution:** Give designers deployment rights for CSS-only changes. Before: 1-2 weeks. After: 4 hours. Safe infrastructure: visual regression, technical guardrails, peer review.

#### Problem 4: Context (Hidden)
**The Issue:** Everyone asking AI the same generic questions. No organizational memory.

**The Solution:** Build shared organizational memory systems. Centralized context that compound team knowledge.

#### The Multiplication Effect:
Integration × Enablement × Building × Context = Exponential improvement
- Zero in one dimension? System fails.
- Strong in all four? Compound effects.

**Real Example:** Fintech team integrated all four:
- Context bridges
- System Instructions + Skills + Datasets
- Designers deploy, PMs prototype
- Result: 3 days for features that took 3 weeks

**Strategic Value:**
This framework is **diagnostic tool, conversation starter, and PE partner engagement vehicle all in one**. Could be developed into:
- LinkedIn post series (one problem per post)
- Newsletter deep dive (full analysis, Benedict Evans style)
- Twitter thread (8-tweet breakdown)
- Interactive assessment/scorecard (lead magnet)
- Workshop outline
- Consulting framework

**Target Audiences:**
- PE Operating Partners (portfolio company assessments)
- Transformation Leaders (implementation roadmap)
- Product Builders (competitive moat)
- VPs/CTOs (diagnostic framework)

---

### 2.4 "3 AI Enablement Patterns" Framework (Draft)

**File:** `/Users/jonsukarangsan/Documents/apps/Evissa/content/drafts/Week\ of\ 01.12.26/linkedin-3-enablement-patterns-jan-14.md`
**Type:** Pattern Recognition Content
**Quality:** Draft (950 words, ready for publication with minor edits)
**Target Playbook Sections:** Operating Model (Enablement), Role Playbooks (All)

**Three Patterns (Real Examples):**

#### Pattern 1: System Instructions (What to Remember)
**Problem:** Designer asks Claude for button component. Claude generates something generic. Doesn't know about Tailwind, design system, spacing tokens. Designer has to re-explain standards every time.

**Solution:** Version-controlled `CLAUDE.md` file in repo root. Claude Code reads automatically. Everyone gets same context. Update once, everyone pulls change. One source of truth.

**Variations:**
- Claude teams: `CLAUDE.md` in repo
- Cursor teams: `.cursorrules`
- OpenAI teams: Custom GPTs with docs uploaded

**Real Example:** One team maintains shared context repo for 20+ projects. Each project's CLAUDE.md references shared standards. Core guidelines consistent, project specifics vary.

#### Pattern 2: Skills (How to Do It)
**Problem:** Team has specific process for design reviews (check component library, validate brand, flag deprecated patterns, generate specs in team format). A PM can't remember all steps or execute consistently.

**Solution:** Encode process as executable middleware: `/review-design [figma-url]`

Behind scenes, skill (MCP server):
1. Reads Figma file via API
2. Checks against component library
3. Validates brand guidelines
4. Flags deprecated patterns
5. Generates engineering spec in team's format
6. Returns structured report

**Designer gets complete review in 30 seconds. Didn't need to know steps. Skill encoded institutional knowledge.**

#### Pattern 3: Golden Datasets (Safe Practice Environment)
**Problem:** Designer wants to test AI-generated checkout flow. Needs realistic data, but can't use production (privacy). Sanitized data won't reveal real problems.

**Solution:** Curated datasets with realistic edge cases:
- Products with edge cases: 200-char names, special characters, emoji, out-of-stock, 47 variants, $0.01 to $10K items
- User profiles that break: 15 saved payments, 10-year history, unicode characters, edge cases
- Cart states: Expired codes, $0.37 gift cards remaining, out-of-stock while in cart, mixed shipping
- Error scenarios: Declined payment (5 reasons), address validation failures, API timeouts

**Result:** Designers test with golden dataset, find bugs before customers do. One PM discovered AI error messages unhelpful for fraud declines using golden dataset.

#### The Three Together:
- System Instructions tell AI: "Use our design system"
- Skills let non-coder run `/review-design` and get instant feedback
- Golden Dataset gives realistic data for testing

**Designer who couldn't code 6 months ago can now generate components, review own work, test edge cases. That's enablement.**

**Status:** Ready for light editing and publication

---

## PART 3: PRODUCTION CONTENT (DRAFT STAGE)

### 3.1 "3 Problems Every Product Team Faces in 2026" - LinkedIn Post

**File:** `/Users/jonsukarangsan/Documents/apps/Evissa/content/drafts/Week\ of\ 01.12.26/linkedin-3-ai-problems-overview-jan-12.md`
**Type:** LinkedIn Post (Draft)
**Quality:** Draft (770 words, publishable with minimal edits)
**Target Playbook Sections:** Thought Leadership, Operating Model Demonstration

**Hook:** "We all have the same AI. The difference is organizational architecture."

**Three Problems + Solutions:**
1. Integration: Context bridges
2. Enablement: System instructions, routines, datasets
3. Building: Designers deploy, PMs prototype

**Takeaway:** "Most AI adoption is 20% tools, 80% workflow design. Teams architecting these dimensions will pull ahead."

**Status:** Ready to publish

---

### 3.2 Content Drafts Archive (Sample)

**Location:** `/Users/jonsukarangsan/Documents/apps/Evissa/content/drafts/`
**Total Count:** 100+ draft files spanning Oct 2024 - Jan 2026

**Quality Breakdown:**
- **Blog posts** (5-7): "Death of Happy Path", "90-Day Transformation", "AI Exposes Value"
- **LinkedIn posts** (50+): Frameworks, pattern recognition, build-in-public, case studies
- **Twitter threads** (20+): Enablement patterns, AI problems, designer deployment
- **Newsletter drafts** (10+): Deep dives on frameworks, pattern analysis
- **Email sequences** (15+): Course pre-reg, post-purchase, engagement

**Hero Content Examples:**
- "6 Patterns that Separate Winners from Losers" (Jan 12)
- "Context Bridges" technical deep dive (Jan 21)
- "Designer Deployment Reality Check" (Jan 20)
- "Multi-Agent Orchestration" (Jan 19)
- "Why I Turn Down 70% of Projects" (Jan focus)

**Status:** Most ready for publication with minor edits; some in ideation stage

---

## PART 4: COURSES & PRODUCTS

### 4.1 "AI for Design & Dev Teams" Course (In Production)

**File:** `/Users/jonsukarangsan/Documents/apps/Evissa/context/projects/ai-for-design-dev-teams.md`
**Type:** Product/Course Outline
**Quality:** Production (7 modules, 3.5+ hours content)
**Target Playbook Sections:** Complete playbook foundation
**Launch:** January 2026
**Instructor:** Jon + Alec Harrison (Visual Boston, co-founder)
**Target ICP:** Product team practitioners (design leads, senior designers, design engineers)

**Positioning:** "Stop prototyping. Start shipping. Learn the workflows agencies use to deliver real client projects with AI—from brief to deployment."

**Module Breakdown:**
1. **AI Setup for Production Work** (25 min) - System prompts, project setup, quality checklists
2. **Feature Redesign Workflow** (30 min) - Real project: checkout flow redesign with constraints
3. **Rapid Prototyping** (30 min) - 3-day investor demo prototype with Lovable
4. **Design to Production Code** (45 min) - React component library from Figma
5. **Research Synthesis** (25 min) - 12 interviews → insights in 2 days with validation
6. **Production Image Assets** (15 min) - Brand-consistent hero images via Midjourney
7. **Team Workflows & Automation** (30 min) - Automated design review saving 10 hours/week

**Lead Magnets (Ready to Extract):**
- "Essential AI Prompt Library for Design Teams" (from Module 1)
- "Figma-to-Code Workflow Guide" (from Module 4)
- "Lovable/Bolt Starter Prompts" (from Module 3)
- "Multi-Source Research System" (from Module 5)
- "Production Quality Checklist" (cross-module)

**Marketing Strategy:**
- Build-in-public content (Jon + Alec post 2-3x/week)
- Tool partnerships (Lovable, Figma AI, Cursor, Make/n8n)
- Interview series (8+ interviews with product builders)
- Lead magnet capture via Tally → Attio nurture sequences

**Expected Outcomes:**
- By Dec: 30-50 early bird sales ($6-10K), 500+ email subscribers
- By Jan: 100-150 total sales ($25-40K), 10+ consultation calls, $50-150K consulting pipeline

**Status:** Active production, recording phase, launch ready

---

## PART 5: OPERATING MODELS & STRATEGIC DOCUMENTS

### 5.1 Q1 2026 Stealth Job Search Strategy

**File:** `/Users/jonsukarangsan/Documents/apps/Evissa/context/strategy/q1-2026-stealth-job-search.md`
**Type:** Strategic Operations Plan
**Quality:** Ready-to-use (370 lines, detailed execution plan)
**Target Playbook Sections:** Operating Model (Strategic Positioning), Executive Mindset

**Core Strategy:** 3 Parallel Narratives

#### Narrative 1: Public Face (LinkedIn/Content)
"Builder-Operator Sharing Real Work"
- Building AI systems in public
- Sharing patterns from transformations
- Honest implementation stories
- Launching course to "document methodology"
- Creating tools solving real problems

#### Narrative 2: Semi-Public
"Exploring Deeper Impact Models"
- "Deep transformation requires embedded leadership"
- "Considering equity-aligned engagements"
- "Testing fractional executive models"
- Evolution from consulting to operating

#### Narrative 3: Private
"Selectively Exploring Executive Roles"
- Confidential PE partner conversations
- Warm introductions to portfolio companies
- Direct outreach to growth-stage CEOs
- Clear about seeking operational roles

**Target Role Profiles:**
- **Tier 1 (Highest Probability):** Fractional VP Transformation ($150-200K, 2-3 days/week)
- **Tier 2:** Full-time VP Operations ($250-350K + equity)
- **Tier 3 (Highest Leverage):** PE Operating Partner ($300-500K with carry)

**Content Pillars (Dual Purpose):**
1. **Builder's Advantage:** Building systems publicly, demos, weekend projects
2. **Pattern Recognition:** Frameworks from transformations, Navigator framework, 6 patterns
3. **AI Reality Check:** Hype vs. reality, where AI creates value, cost/benefit analysis
4. **Implementation Truths:** Real client stories, failures and why, lessons learned

**January Weekly Execution:**
- **Week 1:** "6 Patterns That Separate Winners", "Why I Turn Down 70% of Projects", builder signal
- **Week 2:** "Fractional Revolution", "3 PE Partners Asked...", strategic intrigue
- **Week 3:** Portfolio growth story, "Operators Who Build Win", success stories
- **Week 4:** Course announcement, "AI Transformation Playbook", momentum signal

**Success Definition:**
Land executive role by end of Q1 ($250K+ base or fractional equivalent) while maintaining $100K+ consulting pipeline.

**Key Messages:**
- NOT job seeking, but "exploring strategic partnerships"
- NOT unemployed, but "running active consultancy with selective engagement"
- NOT desperate, but "need the right opportunity for impact"

**Status:** Active execution document (updated Dec 28, 2025)

---

## PART 6: SKILL & PROMPT LIBRARIES

### 6.1 System Instructions (CLAUDE.md Pattern)

**Concept:** Version-controlled files encoding organizational knowledge
**Quality:** Framework established, examples in production
**Target Playbook Sections:** Technical Artifacts, Context Engineering

**Current Implementation Examples:**
- Individual agents have CLAUDE.md instructions
- Weekly reviewer has context architecture guidelines
- Content writer has brand voice reference patterns

**Ready for Extraction:**
- Team-level CLAUDE.md templates
- Project-specific context examples
- Cross-team shared contexts
- MCP server configurations

---

## PART 7: FRAMEWORKS & METHODOLOGIES

### 7.1 Navigator Workshop Framework

**Mentioned in:** Services document, course, job search strategy
**Type:** Productized Workshop / Consulting Framework
**Quality:** Productized (ready to sell, $3,000 introduction pricing)
**Target Playbook Sections:** Operating Model, Consulting Approach

**What It Does:**
2-hour live strategy session identifying high-impact AI opportunities

**Deliverables:**
- Pre-workshop research on industry/use cases
- Mapped workflows with AI opportunity areas
- Prioritized list of high-ROI use cases
- Internal brief for executive alignment
- Concrete next steps for implementation

**Status:** In market, actively used for lead generation

---

### 7.2 CMT Framework (Context, Memory, Tools)

**Mentioned in:** Multiple documents
**Type:** Core Strategic Framework
**Quality:** Referenced but not fully documented yet
**Target Playbook Sections:** Core Framework (could be 4 C's variant)

**Core Concepts:**
- **Context**: What AI needs to know about your organization
- **Memory**: How teams capture and build organizational knowledge
- **Tools**: How to orchestrate tools rather than collect them

**Application Areas:**
- Design systems × AI
- Product team workflows
- Implementation architecture

**Status:** Framework exists, full documentation would strengthen playbook

---

## PART 8: CONTENT IDEAS & BACKLOG

### 8.1 High-Priority Backlog Ideas

**Location:** `/Users/jonsukarangsan/Documents/apps/Evissa/content/ideas/backlog/`
**Total Count:** 24+ idea files

**High-Value Ideas Ready for Development:**
1. **Golden Datasets Lead Magnet** - Curated edge case datasets for testing
2. **Skills & MCP Servers Lead Magnet** - How to encode institutional knowledge
3. **System Instructions Lead Magnet** - CLAUDE.md template library
4. **PRD Obsolescence in AI Era** - Framework for post-PRD product development
5. **Dual Horizon Problem** - Balancing innovation while maintaining production
6. **750 Hours Saved Case Study** - Specific transformation metrics
7. **Promotion Metrics Don't Matter** - Performance framework rethinking
8. **New Team Pyramid** - AI-native org structure
9. **Managing AI Workers** - Team analogy for working with AI systems

**Strategic Insight:**
Many backlog ideas are **lead magnet-ready**. Each could become:
- 500-word LinkedIn post
- 2,000-word newsletter
- Twitter thread (8-10 tweets)
- Tool/template for giveaway
- 30-min video lesson

---

## PART 9: DOCUMENT & SUPPORT SYSTEMS

### 9.1 Personal OS Infrastructure

**Files:**
- `.claude/CLAUDE.md` - Agent instructions & context structure
- `.mcp.json` - MCP server configuration
- `context/.sync-log` - Notion sync status
- Multiple weekly plans and digests

**System Components:**
- Notion integration (reading list, saved ideas)
- Google Sheets integration (AI use cases database)
- Attio CRM (lead nurture sequences)
- Kit email platform (newsletter publishing)
- Tally forms (lead capture)

**Status:** Fully operational, mature system

---

## PART 10: MAPPING TO PLAYBOOK SECTIONS

### Content Allocation by Playbook Section

**1. Operating Model (4 C's Framework Variant)**
- Content Framework: Workflow Engine Strategy ✓
- Brand Voice Guide ✓
- Content Architecture (top-down planning) ✓
- Strategic Positioning ✓
- Weekly Planning Process ✓
- **Gap:** Explicit "4 C's" or operating model framework needs articulation

**2. Role Playbooks**
- AI PM: Product Management Expert agent (framework outline) ✓
- AI Designer: Product Design Expert agent + design-to-code workflows ✓
- AI Ops: Weekly Reviewer + system administration patterns ✓
- Forward Deployed Eng: Engineering Expert agent + deployment patterns ✓
- Prompt Engineer: Content Writer + Brand Voice guide ✓
- **Gap:** Detailed role responsibilities and skill matrices

**3. Technical Artifacts**
- 12 Claude Skills (ready to build) ✓
- System Instructions pattern (CLAUDE.md) ✓
- MCP Server patterns ✓
- Golden Datasets pattern ✓
- **Gap:** Executable code/templates (frameworks documented, implementation needed)

**4. Context Engineering Library**
- Brand voice templates ✓
- Content prompts across 100+ drafts ✓
- System instruction patterns ✓
- Quality gates and checklists ✓
- **Gap:** Organized library with search/index

**5. Case Studies & Examples**
- 50+ draft posts with real examples ✓
- Case study writer agent ✓
- Real client transformations (anonymized) ✓
- Pattern examples (Linear, Figma, Stripe mentions) ✓
- **Gap:** Structured case study collection

---

## QUALITY ASSESSMENT

### Content Readiness Matrix

**Ready-to-Use (No edits needed):**
- Brand Voice Guide (861 lines, comprehensive, production)
- Content Framework: Workflow Engine (250 lines, operationalized)
- Claude Skills Repository Outline (432 lines, blueprint complete)
- Weekly Reviewer Agent (16.2KB, production system)
- Content Writer Agent (11.6KB, production system)
- Case Study Writer Agent (4.7KB, production system)
- Q1 Job Search Strategy (detailed execution plan)
- Services & Offerings (current pricing, structure)

**Needs-Light-Edits (80% ready):**
- 3 AI Enablement Patterns (950 words)
- 3 AI Problems Overview (770 words)
- 50+ LinkedIn drafts (platform-ready, just need publication)
- 4 AI Problems Idea File (comprehensive outline, ready to develop)

**Raw/Development (Framework exists, needs expansion):**
- Product Management Expert agent (outline → needs deep dives)
- Product Design Expert agent (outline → needs deep dives)
- Engineering Expert agent (outline → needs deep dives)
- CMT Framework (referenced → needs full documentation)
- Individual role playbook details (mentioned → needs elaboration)

**Concept/Early Stage:**
- Context Engineering Library (scattered → needs organization)
- Golden Datasets Lead Magnet (mentioned → needs examples)
- Skills Library Open Source (planned → blueprint exists)

---

## STANDOUT INSIGHTS & POV

### 1. "Enablement is Architecture, Not Training"
Instead of "giving people ChatGPT Plus", real enablement means building institutional knowledge as executable middleware. System Instructions + Skills + Golden Datasets = non-technical users work with AI as effectively as engineers.

### 2. "Everything is a Lead Magnet"
Every workflow extraction → leads to repo/template/framework → drives email capture → nurtures to course/consulting. Weekly content engine cycles through this.

### 3. "Authenticity as Competitive Moat"
Detailed anti-AI detection guide showing how to build consistently authentic voice across 50+ posts. "Does this sound like Jon?" is the test.

### 4. "Framework Extraction from Conversations"
The hidden value in client work isn't just money—it's patterns. Implicit mental models, decision trees, heuristics that can be systematized as frameworks, courses, or offerings.

### 5. "Narrative Stacking"
Three simultaneous narratives (public success, semi-public exploration, private pursuit) allow positioning as selective expert while actually job searching. Each supports the others.

### 6. "Build in Public = Credibility"
More valuable than "5 ways to do X" is "I tried X, failed twice, here's what worked" with specific prompts, tools, and outcomes.

### 7. "Operating Architecture > Tool Selection"
Teams don't win with AI because they have better models. They win because they architected: Integration (context bridges), Enablement (system instructions), Building (safe deployment), Memory (shared context). Most companies solve 1-2; winners solve all 4.

---

## RECOMMENDATIONS FOR PLAYBOOK DEVELOPMENT

### Immediate Assets to Integrate
1. Brand Voice Guide - Use as template for authentic voice section
2. Content Framework - Use as Operating Model example
3. 12 Claude Skills - Use as Technical Artifacts foundation
4. Weekly Reviewer - Use as Operating Model (process architecture)
5. 3 Enablement Patterns - Use as concrete implementation example

### Frameworks to Develop Further
1. Explicit "4 C's" or Operating Model framework
2. Complete role playbooks with skill matrices
3. Organized context engineering library with examples
4. Case study collection (organize 50+ examples)
5. Interactive assessment tools (diagnostic frameworks)

### Hero Content Angles
1. "Enablement is Architecture" deep dive
2. "Why Framework Extraction is Your Competitive Moat"
3. "How to Build 50+ Posts Without Sounding Like AI"
4. "From Conversation to Framework to Course" case study
5. "The 4 Dimensions Every AI Implementation Needs" (from job search strategy)

### Content Missing (Gaps to Fill)
1. Detailed skill templates (SKILL.md examples)
2. Real golden datasets examples
3. MCP server implementation guides
4. Concrete role responsibility matrices
5. Team structure diagrams for different company sizes

---

## FILES INVENTORY (COMPLETE LIST)

### Strategic Documents
- `/context/core/brand-voice.md` - 861 lines, production
- `/context/core/content-framework.md` - 250 lines, production
- `/context/core/services.md` - Full service menu
- `/context/core/positioning.md` - (to review)
- `/context/strategy/q1-2026-stealth-job-search.md` - 370 lines, execution plan
- `/context/projects/ai-for-design-dev-teams.md` - Course outline
- `/claude-skills-repo-outline.md` - 432 lines, blueprint

### Agent Systems
- `/.claude/agents/content-writer.md` - 11.6KB, production
- `/.claude/agents/weekly-reviewer.md` - 16.2KB, production
- `/.claude/agents/case-study-writer.md` - 4.7KB, production
- `/.claude/agents/idea-collector.md` - Production system
- `/agents/product-management-expert.md` - Framework outline
- `/agents/product-design-expert.md` - Framework outline
- `/agents/engineering-expert.md` - Framework outline

### Content (Sample)
- `/content/drafts/Week of 01.12.26/linkedin-3-enablement-patterns-jan-14.md` - 950 words
- `/content/drafts/Week of 01.12.26/linkedin-3-ai-problems-overview-jan-12.md` - 770 words
- `100+ additional drafts spanning Oct 2024 - Jan 2026`
- `/content/ideas/backlog/four-ai-problems-2026-idea.md` - Comprehensive outline
- `24+ idea files in backlog folder`

### Infrastructure
- `/.claude/CLAUDE.md` - Agent context & system instructions
- `/.mcp.json` - MCP configuration
- `/content-notion-setup/ai-methods-playbook-setup.md` - Integration guides
- `/commands/*.md` - 9 commands for content workflows

---

## CONCLUSION

Evissa contains **mature, production-ready intellectual property** for building an AI-First Product Teams Playbook. The content spans:

- Authentic brand voice guidance (anti-AI detection playbook)
- Repeatable frameworks (content engine, enablement patterns, 4 problems)
- Executable agent systems (content creation, planning, synthesis)
- Real draft content (50+ LinkedIn posts, frameworks ready to publish)
- Course with partner (AI for Design & Dev Teams, Jan 2026)
- Strategic positioning (job search strategy with 3-narrative approach)

**The Most Transferable Assets:**
1. Brand Voice Guide - How to maintain authenticity at scale
2. Content Framework - Weekly pattern for extracting and sharing workflows
3. 12 Claude Skills - Replicable patterns for encoding institutional knowledge
4. Weekly Reviewer - Strategic planning agent that asks questions first
5. 4 AI Problems Framework - Diagnostic tool for transformation assessment

**Key Insight:** This system is designed to turn **internal knowledge into external content into products/services**. It's not just about documenting—it's about **systematizing the extraction, packaging, and distribution of expertise**.

