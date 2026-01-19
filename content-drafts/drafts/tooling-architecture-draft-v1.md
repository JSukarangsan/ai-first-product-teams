# Enterprise AI Architecture: The 3-Tier Model

*Strategic framework for organizing AI capabilities from Personal → Team → Enterprise*

---

## Framework Overview

### What This Is

The **3-Tier AI Architecture** defines how elite product organizations structure AI capabilities across personal workspaces, team platforms, and enterprise infrastructure. This isn't a technology stack—it's an organizational design framework that determines what's possible at each level and how knowledge flows between them.

**Core insight**: Teams that treat AI as individual productivity hacks (everyone using ChatGPT differently) miss 80% of the value. Elite teams architect AI capabilities in three interconnected tiers, each with distinct purposes, governance models, and sharing patterns.

### Why It Matters for Product Teams

Most organizations approach AI with one of two anti-patterns:

**Anti-pattern 1: Personal Silos** - Everyone uses ChatGPT/Claude differently, no shared capabilities, knowledge trapped in individuals
- Result: Personal productivity gains (20-30%), but no team/org leverage, new hires start from zero

**Anti-pattern 2: Over-Centralization** - "We'll build one AI system for everyone"
- Result: Doesn't fit anyone's workflow, too slow to adapt, kills experimentation, poor adoption

**The 3-tier model solves both**:
- **Personal tier**: Individuals experiment and discover new capabilities (fast iteration)
- **Team tier**: Best practices codified and shared (standardization without rigidity)
- **Enterprise tier**: Compliance, governance, institutional memory (risk mitigation at scale)
- **Information flows bidirectionally**: Personal discoveries → Team standards → Enterprise knowledge (and vice versa)

Teams implementing this architecture report:
- **Knowledge leverage**: 5-10x (one person's discovery becomes team capability within days)
- **Onboarding speed**: 70% faster (new hires access institutional knowledge immediately)
- **Compliance confidence**: 100% (enterprise tier enforces standards automatically)
- **Cost transparency**: Full attribution (know exactly where AI spend goes)

### Connection to 4 C's Framework

This architecture directly implements the [4 C's operating model](#):

**Context (How Information Flows)** → All 3 tiers
- Personal: Individual context (research notes, past work, preferences)
- Team: Shared context (design system, standards, project knowledge)
- Enterprise: Institutional context (decision history, brand, compliance)

**Craft (How Work Gets Done)** → Personal + Team
- Personal: Role-specific techniques codified as agents
- Team: Team standards as Claude Skills, prompt libraries

**Coordination (How Teams Align)** → Team + Enterprise
- Team: Workflow automators connect outputs/inputs
- Enterprise: Agent router coordinates cross-team work

**Capability (How People Grow)** → All tiers enable role evolution
- Personal: Can individuals use tier-appropriate agents?
- Team: Can members configure/customize agents?
- Enterprise: Who maintains infrastructure?

---

## The Model: 3 Tiers + 3 Access Patterns

### Tier 1: Personal Workspace (Individual Contributors)

**Purpose**: Productivity amplification for individual roles

**Characteristics**:
- Each role has specialized agents/tools
- Customizable by individual (personal memory, preferences)
- Outputs must meet team standards (quality gates)
- Discoveries can be promoted to team level

**By Role**:

**Product Manager**:
- Research synthesis agent (NotebookLM for competitive analysis)
- Roadmap prioritizer (Claude for RICE scoring, trade-off analysis)
- Competitive analyst (Glean synthesizes market research)

**Designer**:
- Component generator (Figma Make for design system components)
- Design validator (checks accessibility, design system compliance)
- Prototype builder (V0 for rapid prototyping)

**Engineer**:
- Coding assistant (Copilot, Claude Code)
- Code-review agent (checks standards, suggests improvements)
- Test generator (creates unit/integration tests)

**Researcher**:
- Interview synthesizer (themes, patterns from user interviews)
- Sentiment analyzer (Gemini for qualitative data)
- Report generator (synthesizes findings into shareable reports)

**Examples in practice**:
- PM uses NotebookLM to analyze 50 competitor pricing pages → Discovers pattern (freemium → paid upgrade at 5-user threshold) → Shares insight with team → Becomes team pricing strategy
- Designer uses Figma Make to generate button component → Validates accessibility → Promotes to team design system → All designers can now use
- Engineer uses Cursor to implement payment feature → Agent retrieves past payment code, avoids Q2 timeout bug → Ships in 1 day vs 3 days

---

### Tier 2: Team/Product Level (Shared Capabilities)

**Purpose**: Standardized capabilities and institutional knowledge for teams/products

**Characteristics**:
- Shared agents with team-specific context
- Governed by team standards (prompt libraries, quality criteria)
- Outputs feed back to personal agents (e.g., design system updates)
- Can access enterprise knowledge layer

**Product/Mission Agents**:
- Figma Make + MCP servers (design-to-code with team component library)
- Feature-variant generator (A/B test variants following team standards)
- Workflow automator (team-specific workflows: PRD → tech spec → tasks)
- Team-level prompt library (Claude Projects with team knowledge, standards, patterns)

**Platform & Shared Tools**:
- Design-system enforcer (validates component usage, flags violations)
- CI/CD quality gate agent (checks code quality, test coverage, security before merge)

**Examples in practice**:
- Design team maintains component library in Claude Project → When designer creates component, agent checks library for similar existing components → Suggests reuse or validates new component follows patterns → Auto-generates code matching team standards
- Engineering team has CI/CD quality gate → Every PR checked for test coverage (>80%), security (no vulnerabilities), performance (bundle size <10% increase) → Auto-blocks merge if fails → 90% of PRs pass without human review
- PM team has workflow automator → PRD created in Notion → Agent generates Linear tasks with owners, estimates, dependencies → Eng team sees ready-to-work backlog → 67% coordination time saved

---

### Tier 3: Enterprise Infrastructure (Org-wide)

**Purpose**: Institutional memory, compliance, governance, orchestration

**Characteristics**:
- Queryable by all tiers (personal and team agents can access)
- Enforces org-wide standards (brand, regulatory, privacy)
- Routes requests to appropriate agents
- Auditable and traceable

**Knowledge & Memory**:
- Institutional search (Glean across all docs, decisions, conversations)
- Decision-history retriever ("Why did we decide X? What were the tradeoffs?")

**Compliance & Governance**:
- Brand/regulatory checker (ensures outputs meet brand guidelines, legal requirements)
- Data privacy verifier (flags PII/sensitive data in outputs before sharing)

**Orchestration & Meta**:
- Agent router (directs user request to appropriate personal/team/enterprise agent)
- Workflow orchestrator (coordinates multi-agent workflows across tiers)

**Examples in practice**:
- PM writing feature spec → References "pricing strategy Q3 2024" → Enterprise decision-history retriever surfaces: Original decision doc, tradeoffs considered, customer feedback that informed it, PM who decided → PM understands context, makes aligned decision
- Designer creates marketing page → Enterprise brand checker scans: Color usage, typography, voice/tone → Flags 2 brand violations (wrong shade of blue, casual tone in formal section) → Designer fixes before publish → 100% brand compliance
- Multi-tier workflow: Engineer implements feature → Personal coding agent generates code → Team quality gate checks standards → Enterprise privacy verifier scans for PII → Feature approved, no manual reviews → Ships same day

---

## 3 Access Patterns: How Teams Interact with AI

### Pattern 1: Embedded AI Features & Functionality

**What it is**: AI capabilities built into existing tools your team already uses

**Examples**:
- Figma AI features (generative fill, text-to-design)
- Google Workspace Gemini (email drafting, doc summarization)
- Linear AI (issue writing, triage)
- Notion AI (page generation, database queries)

**When to use**:
- Team already lives in the tool (primary workflow happens there)
- AI feature directly related to primary task (writing email in Gmail, designing in Figma)
- No workflow context-switching needed (AI embedded in flow)

**Governance considerations**:
- How do embedded features access team/enterprise context? (Can Notion AI access team templates?)
- Can outputs be reviewed before publishing? (Quality gates exist?)
- How do we track costs across embedded features? (Attribution model?)

**Example (Linear)**: Engineering team using Linear for issue tracking. Linear AI embedded:
- Engineer types "payment timeout," AI suggests: Category (Bug), Priority (P1), Owner (Sarah, owns payment service), Similar issues (3 past payment bugs)
- Team-level context: AI knows project priorities, assignment logic, historical patterns
- Result: 10 hours/week saved on issue triage, 95% classification accuracy

---

### Pattern 2: Integrated Assistants and Coding Agents

**What it is**: Standalone AI assistants accessed via plugins, extensions, or integrations

**Examples**:
- Claude / Gemini web & desktop apps with custom integrations
- AI-assisted coding tools (Figma Make, Cursor, V0)
- Research tools (NotebookLM with custom data sources)
- Custom agents via plugins / MCP servers

**When to use**:
- Need more flexibility than embedded features (cross-tool context)
- Task requires connecting multiple tools (Figma → Linear → GitHub)
- Want to standardize prompts/workflows across tools (team-level reuse)

**Governance considerations**:
- How do assistants access team-level context? (Claude Projects? MCP servers?)
- Can personal assistants connect to enterprise knowledge? (Security boundaries?)
- How do we ensure assistants follow team standards? (Quality gates?)

**Example (Webflow)**: Design-to-code workflow using Figma Make via MCP:
- Designer creates component in Figma → Figma Make (via MCP) connects to team component library (Claude Project)
- Agent checks: Does similar component exist? If yes, suggest reuse. If no, generate code following team patterns
- Design system enforcer validates: Accessibility (WCAG AA), Design tokens (brand colors), Responsive (3 breakpoints)
- Designer approves → Code generated matches team standards → Eng reviews, deploys
- Result: 40% faster design-to-code, 95% component compliance

---

### Pattern 3: Purpose-Built & Deployed Tools

**What it is**: Custom-built AI tools deployed for specific workflows

**Examples**:
- Knowledge retrieval & summarization (RAG via NotebookLM, Glean)
- Pre-built workflows (n8n, Elven for design-to-code pipelines)
- Custom agents deployed via internal tools (proprietary platforms)

**When to use**:
- Workflow doesn't fit into existing tools (too specific, too complex)
- Need strict governance/compliance (regulatory requirements, security)
- High-volume repetitive tasks (worth engineering investment to automate)

**Governance considerations**:
- Who can deploy custom tools? (Central team? Team leads? Anyone?)
- How do custom tools integrate with team/enterprise tiers? (API access? Data sharing?)
- What's the maintenance model? (Who owns, updates, retires tools?)

**Example (Notion)**: Template & content generation using custom RAG pipeline:
- Marketing team creates campaign plan in Notion → Triggers custom template agent
- Agent (Purpose-Built): Retrieves past campaign templates (team tier), checks brand guidelines (enterprise tier), generates draft campaign plan following team structure
- Enterprise brand checker scans output → Flags 1 compliance issue (missing legal disclaimer) → Agent adds disclaimer → Approved
- Result: 85% faster template creation, $26K/month designer time savings, 100% brand compliance

---

## Key Architectural Decisions

### Decision 1: Memory Persistence

**Question**: Which agents should retain conversation history vs start fresh each session?

**Considerations**:
- **Personal agents**: Long-term memory across sessions (PM's competitive analysis builds over weeks)
- **Team agents**: Shared memory accessible to all team members (design system knowledge everyone can query)
- **Enterprise agents**: Institutional memory (decision history spanning years, past projects)

**Tradeoffs**:
- **Persistent memory**: Better context, continuity, learning → Risk of stale information, outdated assumptions
- **Fresh sessions**: Always current, no baggage → Lose historical context, repeat same questions

**Design principle**: Default to persistent for team/enterprise (institutional value), configurable for personal (individual preference)

**Example (Good)**: Design team's component library agent (team tier) has persistent memory → Designer asks "What button variants exist?" → Agent knows all 12 variants created over 6 months → Designer reuses existing variant instead of creating duplicate
**Example (Bad)**: PM's competitive analysis agent (personal tier) has no memory → PM researches Competitor X pricing in Jan, then again in Feb (forgot January findings) → Wastes time re-researching

---

### Decision 2: Context Sharing

**Question**: How should agents share context within teams vs across organizational boundaries?

**Levels of sharing**:
- **Within personal tier**: PM's research → PM's roadmap prioritizer (same individual, implicit sharing)
- **Personal → Team**: Designer's validated component → Team design system (explicit promotion)
- **Team → Enterprise**: Team decisions → Enterprise decision history (institutional memory capture)
- **Cross-team**: Design team's components → Eng team's code generator (collaboration across teams)

**Governance**:
- What context requires approval before sharing? (Personal experiments stay personal until validated)
- How do we prevent sensitive context from crossing boundaries? (Privacy gates, access controls)
- When should cross-team context be mediated by enterprise tier? (Compliance checks, standards enforcement)

**Design principle**: Explicit promotion between tiers (quality gates), implicit sharing within tier (seamless flow)

**Example (Good)**: Designer creates new button component (personal tier) → Tests accessibility, gets design lead approval (quality gate) → Promoted to team design system (team tier) → All designers can now access → Eng code generator retrieves component patterns (cross-team sharing)
**Example (Bad)**: PM adds customer PII to competitive analysis (personal tier) → No privacy gate → PII flows to team knowledge base → Visible to all team members → Compliance violation

---

### Decision 3: Capability Governance

**Question**: Who can create new agents, modify existing ones, or access sensitive capabilities?

**Governance model**:
- **Personal tier**: Individuals can create/customize freely → Outputs must meet quality standards to promote
- **Team tier**: Team leads approve new agents → Team members can configure → Standards enforced
- **Enterprise tier**: Central team creates/maintains → Access controlled by role → Strict approval process

**Controls**:
- **Agent creation**: Who can spin up new agents at each tier?
- **Agent modification**: Who can change prompts, context, tools?
- **Capability access**: Which roles can access compliance checkers, decision history, sensitive data?
- **Output gates**: What requires review before sharing to next tier?

**Design principle**: Liberal at personal tier (encourage experimentation), governed at team tier (balance flexibility + standards), restricted at enterprise tier (protect org risk)

**Example (Good)**: Engineer wants to try new code-review agent (personal tier) → Spins up agent, tests on own PRs → Works well → Proposes to team lead → Team lead approves → Agent promoted to team tier → Quality gate ensures all PRs checked
**Example (Bad)**: Marketing intern creates customer segmentation agent with no governance → Agent accesses customer PII → No privacy checks → Generates segment targeting sensitive data → Compliance violation → $50K fine

---

### Decision 4: Cost Attribution

**Question**: How do we track and allocate token usage across personal, team, and enterprise agents?

**Attribution model**:
- **Personal agents**: Attributed to individual (personal budget $50/month, or pooled team budget)
- **Team agents**: Attributed to team (team budget $500/month, tracked by project/product)
- **Enterprise agents**: Attributed to org (shared infrastructure cost, allocated to all teams)

**Tracking mechanisms**:
- Tag all API calls with: Tier (personal/team/enterprise) + Team (design/eng/pm) + Individual (user ID)
- Dashboard showing cost by: Role, Team, Tier, Time period
- Alerts for unusual patterns: Individual >$100/day, Team >$5K/month, Spike >3x average
- Budgets with soft/hard limits: Soft limit = notification, Hard limit = throttle

**Design principle**: Transparent attribution (everyone sees costs), soft limits at personal/team (don't block experimentation), hard limits at enterprise (protect org budget)

**Example (Good)**: PM uses research synthesis agent heavily in Q1 (preparing strategy) → Personal usage $150 (3x normal) → Dashboard flags spike → PM explains (annual planning) → Manager approves increased budget → Work continues
**Example (Bad)**: No cost attribution → Engineer accidentally runs code generator in infinite loop → Burns $10K tokens overnight → No alerts → Discover at month-end → Budget blown, no recourse

---

### Decision 5: Quality Standards

**Question**: What constitutes "good enough" output at each tier, and how do we enforce it?

**Quality criteria by tier**:
- **Personal**: Meets individual's standards (self-review, personal judgment)
- **Team**: Meets team standards (peer review, automated checks, design system compliance)
- **Enterprise**: Meets org standards (compliance, brand, legal, security)

**Enforcement mechanisms**:
- **Personal → Team promotion**: Quality gate agent reviews before sharing (accessibility, completeness, standards)
- **Team outputs**: CI/CD quality gate (test coverage, security scan, performance check)
- **Enterprise**: Brand/regulatory checker (voice/tone, legal compliance, data privacy)

**Examples**:
- Designer's component → Design validator checks: Accessibility (WCAG AA contrast), Design tokens (uses approved colors), Responsive (defined for 3 breakpoints) → Pass? Promote to team design system
- Engineer's code → Code-review agent checks: Test coverage (>80%), Security (no vulnerabilities), Performance (bundle size increase <10%) → Pass? Merge to main
- PM's feature spec → Completeness checker ensures: Problem defined, Success metrics, User research linked, OKR alignment → Pass? Share with cross-functional team

**Design principle**: Self-governed at personal (trust individuals), automated at team (enforce standards consistently), enforced at enterprise (protect org risk)

---

## Real Applications: How Elite Teams Architect This

### Webflow: Design-to-Code Workflow

**Architecture**:
- **Personal**: Designers use Figma Make (component generator) + V0 (prototyping)
- **Team**: Figma + MCP servers connect to team component library (Claude Projects)
- **Enterprise**: Design system enforcer validates components before production

**Access pattern**: Integrated Assistants (Figma Make via MCP)

**Key decisions**:
- **Memory**: Team component library persistent (6 months history), designer sessions ephemeral (fresh each time)
- **Context sharing**: Validated components promoted from personal → team library (explicit approval), team library → all designers (implicit access)
- **Governance**: Designers can generate (personal tier), team lead approves promotion (team tier), design system enforcer blocks non-compliant (enterprise tier)
- **Cost**: Personal budget $50/month for exploration, team budget $500/month for validated components, enterprise infrastructure $1K/month org-wide
- **Quality**: Automated checks (accessibility + design system compliance) before promotion, manual design lead review for novel patterns

**Results**:
- 40% faster design-to-code (2 weeks → 1 week for component creation + coding)
- 95% component compliance (WCAG AA accessibility, design token usage)
- $15K/month designer time savings (time freed for creative work, not mechanical component creation)

---

### Linear: Issue Triage & Writing

**Architecture**:
- **Personal**: Engineers use AI-assisted issue writing (embedded Linear AI)
- **Team**: Issue triage agent categorizes, prioritizes, routes (Linear AI with project context)
- **Enterprise**: N/A (team-level only, no enterprise tier yet—startup stage)

**Access pattern**: Embedded AI features (Linear AI native)

**Key decisions**:
- **Memory**: Shared team context (project goals, priorities, assignment logic, historical patterns)
- **Context sharing**: All issues visible to team (shared workspace), categorization logic shared (triage agent learns from corrections)
- **Governance**: Anyone can write issues (low-risk activity), triage agent applies team standards (consistent categorization), team lead can override (human final word)
- **Cost**: Team-level only, attributed to Linear subscription ($200/month includes AI features), no separate tracking
- **Quality**: Triage agent ensures: Consistent categorization (Bug/Feature/Improvement), Priority scoring (P0-P3 based on team criteria), Owner assignment (based on expertise + capacity)

**Results**:
- 10 hours/week saved on issue triage (engineer time freed for building, not organizing)
- 95% classification accuracy (human corrections <5%, triage agent learns from feedback)
- Faster sprint planning (pre-triaged backlog, engineer focus on estimation not categorization)

---

### Notion: Template & Content Generation

**Architecture**:
- **Personal**: Individual template creation (Notion AI embedded)
- **Team**: Template library (Claude Projects with team patterns, shared prompts)
- **Enterprise**: Brand/regulatory checker ensures compliance (custom agent, organization-wide)

**Access pattern**: Embedded AI (Notion AI) + Integrated Assistants (Claude Projects via MCP)

**Key decisions**:
- **Memory**: Team template patterns persistent (all approved templates indexed), personal sessions fresh (start with blank slate, access team templates as needed)
- **Context sharing**: Approved templates → team library (explicit promotion after review), team library → personal generation (implicit access via Claude Project), enterprise brand guidelines → all templates (enforced automatically)
- **Governance**: Anyone can create (personal tier, low barrier to experimentation), team lead approves for library (quality + relevance check), enterprise checks brand compliance (automated, blocks publication if fails)
- **Cost**: Individual Notion AI usage ($10/user/month, 200 users = $2K/month) + team Claude Projects subscription ($500/month, 5 team projects) + enterprise brand checker ($300/month custom agent)
- **Quality**: Brand checker (enterprise) validates: Voice/tone (formal/casual matches brand guidelines), Visual design (approved colors/fonts), Legal (disclaimers, terms), Privacy (no PII in examples) → Peer review (team) checks: Usefulness, Completeness, Relevance to team needs

**Results**:
- 85% faster template creation (4 hours → 35 minutes for complex template, agent generates structure + content)
- $26K/month designer time savings (time freed for strategic work, not template creation)
- 100% brand compliance (enterprise checker catches violations before publication, zero brand issues shipped)

---

## Implementation Roadmap: 16-Week Plan

### Phase 1: Audit Current State (Weeks 1-2)

**Objective**: Understand existing AI usage, identify gaps, map to 3-tier model

**Activities**:
1. **Survey individuals** (anonymous): Which AI tools are you using? (ChatGPT, Claude, Copilot, etc.) For what tasks? How often? What works? What doesn't?
2. **Map workflows**: Which workflows already have AI embedded? (Figma AI, Notion AI, Linear AI) Which workflows need AI but don't have it?
3. **Identify team-level capabilities**: What shared capabilities exist? (Shared Claude Projects, prompt libraries, team workflows) What's siloed in individuals?
4. **Assess enterprise needs**: What org-wide requirements are unmet? (Compliance checks, cost tracking, brand enforcement, decision history)

**Questions to answer**:
- Where are the silos? (Personal knowledge not flowing to team, e.g., PM has competitive insights in personal ChatGPT, not shared)
- Where are the gaps? (No team-level standardization, e.g., every designer using different Figma AI prompts, no consistency)
- Where are the risks? (Ungoverned personal usage, e.g., engineer sharing customer data with ChatGPT, compliance violation)

**Deliverable**: Current state map showing:
- AI tools by tier (personal: ChatGPT, Claude, Copilot; team: Notion AI, Linear AI; enterprise: none)
- Usage patterns by role (PM uses AI 10 hours/week for research, Designer 5 hours/week for prototyping, Engineer 15 hours/week for coding)
- Gaps and risks (no team-level design system agent, no cost tracking, no compliance checks)

---

### Phase 2: Design Tier Structure (Weeks 3-4)

**Objective**: Define personal, team, and enterprise capabilities for each role

**Activities**:
1. **For each role, define**:
   - **Personal agents needed**: PM (research synthesizer, roadmap prioritizer), Designer (component generator, design validator), Engineer (coding assistant, code reviewer), Researcher (interview synthesizer, report generator)
   - **Team agents needed**: Workflow automators (PRD → tasks), Design system enforcer, CI/CD quality gate
   - **Enterprise agents needed**: Knowledge retrieval (decision history), Compliance (brand checker, privacy verifier), Orchestration (agent router)

2. **Define boundaries**:
   - **Context flow**: What stays personal? (Rough drafts, experiments) What gets promoted to team? (Validated components, proven workflows) What flows to enterprise? (Team decisions, compliance rules)
   - **Capability governance**: Who can create/modify agents at each tier? (Personal: anyone, Team: team lead approval, Enterprise: central team only)
   - **Quality gates**: How do outputs get reviewed before promotion? (Automated checks + human review for critical paths)

3. **Choose access patterns**:
   - **Embedded AI**: Use for workflows in existing tools (Linear issue writing, Notion template generation, Figma component creation)
   - **Integrated Assistants**: Use for cross-tool workflows (Figma → Linear → GitHub, research synthesis across multiple sources)
   - **Purpose-Built Tools**: Use for high-value repetitive tasks (design-to-code pipeline, compliance checking)

**Deliverable**: 3-tier architecture design document showing:
- Personal agents by role (table: Role | Personal Agents | Tools | Access Pattern)
- Team agents by capability (Workflow Automation, Quality Gates, Knowledge Sharing)
- Enterprise agents (Compliance, Knowledge, Orchestration)
- Context flow diagram (how knowledge moves between tiers)
- Governance model (who can create/modify/access at each tier)

---

### Phase 3: Implement Personal Tier (Weeks 5-8)

**Objective**: Deploy high-value personal agents for each role, establish quality gates

**Activities**:
1. **Deploy personal agents** (start with 2-3 high-value workflows per role):
   - **PM**: Research synthesis (NotebookLM for competitive analysis, 2 hour setup per PM), Roadmap prioritizer (Claude Project with RICE scoring framework, 1 hour setup)
   - **Designer**: Component generator (Figma Make for design system components, 3 hour setup including component library integration), Design validator (accessibility + design token checker, 2 hour setup)
   - **Engineer**: Coding assistant (Claude Code or Cursor for code generation, 1 hour onboarding per engineer), Code review agent (checks standards, suggests improvements, 2 hour setup for team standards)
   - **Researcher**: Interview synthesizer (Claude for themes/patterns from transcripts, 1 hour setup), Report generator (synthesizes findings into shareable format, 2 hour setup for team template)

2. **Build quality gates** (automated checks before personal → team promotion):
   - Design: Accessibility (WCAG AA contrast, ARIA labels, keyboard nav), Design tokens (uses approved colors/fonts), Responsive (defined for 3 breakpoints)
   - Engineering: Test coverage (>80%), Security (no vulnerabilities via automated scan), Performance (bundle size increase <10%)
   - PM: Completeness (problem defined, success metrics, user research linked, OKR alignment)

3. **Train individuals**:
   - 2-hour workshop per role (how to use personal agents, quality standards, promotion process)
   - Office hours (1 hour/week for first month, answer questions, troubleshoot)
   - Documentation (setup guides, example prompts, troubleshooting)

**Deliverable**: Personal agents deployed and working:
- 80%+ adoption (individuals using personal agents daily)
- Quality gates in place (automated checks before promotion)
- 2x personal productivity (measured via survey: "I save 5 hours/week")

---

### Phase 4: Implement Team Tier (Weeks 9-12)

**Objective**: Deploy shared team capabilities, establish team governance

**Activities**:
1. **Deploy team-level agents** (shared capabilities across team):
   - **Prompt libraries**: Claude Projects with team knowledge (design system guidelines, coding standards, PRD templates, research frameworks), 10-20 hours to curate team knowledge
   - **Workflow automators**: PRD → Linear tasks (agent generates tasks with owners, estimates, dependencies, 5 hours to build n8n workflow), Design → Code (Figma Make + MCP servers connect to team component library, 8 hours to integrate)
   - **Platform tools**: Design system enforcer (validates component usage in Figma, flags violations, 6 hours to build), CI/CD quality gate (checks code quality, test coverage, security before merge, 8 hours to integrate with GitHub Actions)

2. **Set up governance**:
   - **Team leads approve new agents**: Process for proposing, reviewing, approving team agents (1-week proposal → review → decision cycle)
   - **Cost attribution by team**: Tag all team-level API calls with team ID, dashboard showing cost by team + project + time period
   - **Quality standards enforced**: Automated checks on all team outputs (accessibility, test coverage, completeness), manual review for novel patterns

3. **Establish promotion process** (personal → team):
   - Submit for promotion: Individual creates Pull Request to team library (component, prompt, workflow)
   - Automated checks: Quality gate runs (accessibility, standards, completeness)
   - Peer review: Team members review (usefulness, quality, fit)
   - Team lead approval: Final decision (approve, reject, request changes)
   - Promotion: Merged to team library, accessible to all team members

**Deliverable**: Team tier operational:
- 3-5 team agents deployed and used daily (prompt libraries, workflow automators, platform tools)
- Team governance in place (approval process, cost attribution, quality standards)
- 3x team velocity (measured via cycle time: concept → production)

---

### Phase 5: Implement Enterprise Tier (Weeks 13-16)

**Objective**: Deploy org-wide infrastructure for compliance, knowledge, orchestration

**Activities**:
1. **Deploy enterprise agents** (org-wide capabilities):
   - **Knowledge & memory**: Institutional search (Glean indexes all docs, decisions, conversations, $2K/month for 200 users), Decision history retriever (custom agent surfaces "Why did we decide X?" with context, 15 hours to build)
   - **Compliance & governance**: Brand checker (ensures outputs meet brand guidelines: voice/tone, visual design, legal disclaimers, 12 hours to build + test), Privacy verifier (flags PII/sensitive data in outputs before sharing, 10 hours to build + integrate)
   - **Orchestration**: Agent router (directs user request to appropriate personal/team/enterprise agent based on intent, 20 hours to build logic + test), Workflow orchestrator (coordinates multi-agent workflows across tiers, 25 hours to build + integrate)

2. **Set up monitoring** (visibility across all tiers):
   - **Cost tracking**: Dashboard showing cost by tier (personal/team/enterprise) + team + individual + time period, alerts for spikes >3x average
   - **Quality metrics**: Compliance rate (% outputs passing brand/privacy checks), Error rate (% agent failures), Usage patterns (who's using what, for what tasks)
   - **Audit trail**: Log all agent usage (timestamp, user, agent, input, output, cost), queryable for compliance audits

3. **Integrate tiers** (bidirectional information flow):
   - **Personal → Team → Enterprise**: Promotion process (quality gates, approvals), knowledge flows up (validated components, proven workflows, team decisions)
   - **Enterprise → Team → Personal**: Standards enforcement (brand guidelines, compliance rules flow down), institutional knowledge accessible (decision history, past projects)

**Deliverable**: Enterprise tier operational:
- Enterprise agents deployed (knowledge, compliance, orchestration)
- Monitoring in place (cost, quality, usage tracking)
- Full 3-tier integration (information flows bidirectionally, quality gates enforced)
- Org-wide impact measurable (5-10x velocity on strategic workflows, 100% compliance, full cost transparency)

---

## Common Pitfalls & How to Avoid Them

### Pitfall 1: Personal Silos (No Team Tier)

**What it looks like**: Everyone uses ChatGPT/Claude differently, no shared capabilities, knowledge trapped in individuals

**Why it fails**:
- Personal knowledge doesn't scale (one person discovers great prompt, others don't know)
- New team members start from zero (no institutional knowledge to access)
- Quality varies wildly (no standards, inconsistent outputs)

**Fix**: Build team tier with:
- Shared prompt libraries (Claude Projects with team knowledge, accessible to all)
- Validated workflows (proven personal discoveries promoted to team level)
- Quality standards (automated checks ensure consistency)

**Example (Before)**: 5 designers each using Figma AI with different prompts → 5 different button component styles → Inconsistent UI → Designer hours wasted reconciling
**Example (After)**: Team design system enforcer in Claude Project → All designers access same component library → Consistent components → 40% time savings

---

### Pitfall 2: Over-Centralization (Enterprise-Only)

**What it looks like**: "We'll build one AI system for everyone" → Central team builds generic tool, mandates usage

**Why it fails**:
- Doesn't fit anyone's workflow (PM needs research synthesis, Designer needs component generation—one tool can't do both well)
- Too slow to adapt (central team becomes bottleneck, feature requests take months)
- Kills experimentation (individuals can't try new tools, discover new capabilities)

**Fix**: 3-tier model with:
- Personal tier for exploration (individuals try new tools, discover what works)
- Team tier for standardization (best practices codified, shared across team)
- Enterprise for governance (compliance, risk mitigation, cost control)

**Example (Before)**: Central team builds "AI Platform" → Generic chatbot for all roles → Poor adoption (doesn't fit workflows) → $200K investment wasted
**Example (After)**: Personal tier (individuals try Cursor, Figma Make, NotebookLM) → Best tools promoted to team tier → Enterprise tier adds compliance layer → High adoption, real value

---

### Pitfall 3: No Governance (Free-For-All)

**What it looks like**: Everyone can create agents, no cost tracking, no quality standards, no compliance checks

**Why it fails**:
- Cost overruns (engineer accidentally runs infinite loop, burns $10K tokens overnight)
- Compliance risks (PM shares customer PII with ChatGPT, regulatory violation)
- Quality degradation (no standards, outputs inconsistent)

**Fix**: Governance model with clear controls:
- **Personal tier**: Liberal creation (encourage experimentation), outputs must meet quality standards to promote
- **Team tier**: Team lead approves new agents, standards enforced automatically
- **Enterprise tier**: Central team creates/maintains, strict access control

**Example (Before)**: No governance → Engineer uses personal ChatGPT account for code review (company code exposed) → Security violation → $50K incident response
**Example (After)**: Enterprise tier provides compliant code-review agent → Engineer uses approved tool → Code stays internal → Zero violations

---

### Pitfall 4: Wrong Access Pattern

**What it looks like**: Building custom tool when embedded feature exists (or vice versa)

**Why it fails**:
- Wasted engineering effort (spend 40 hours building custom tool when Figma AI could do it)
- Poor adoption (custom tool doesn't fit workflow, people route around it)

**Fix**: Map workflow to access pattern (in order):
1. **Embedded AI first**: Does existing tool (Figma, Linear, Notion) have AI feature? Use it.
2. **Integrated Assistants second**: Need cross-tool context? Use Claude Projects, MCP servers, etc.
3. **Purpose-Built last**: Only if workflow doesn't fit above AND has high volume/value

**Example (Before)**: Team builds custom template generator (40 hours engineering) → Notion AI could do it (already embedded in workflow) → Wasted effort
**Example (After)**: Team uses Notion AI for templates (embedded) → Adds Claude Project for team patterns (integrated assistant) → Zero custom engineering

---

### Pitfall 5: No Information Flow Between Tiers

**What it looks like**: Personal agents don't feed team knowledge, team agents don't access enterprise context

**Why it fails**:
- Silos persist (personal discoveries die with individuals, team doesn't benefit)
- Institutional learning doesn't happen (same mistakes repeated, no decision history)

**Fix**: Design explicit promotion paths with quality gates:
- **Personal → Team**: Validated discoveries promoted (component passes accessibility check → added to team design system)
- **Team → Enterprise**: Team decisions captured (why we chose X → enterprise decision history)
- **Enterprise → Team/Personal**: Standards flow down (brand guidelines → team prompts → personal agents)

**Example (Before)**: Designer discovers new component pattern (personal tier) → Never shares with team → Other designers recreate same pattern → 10 hours wasted
**Example (After)**: Designer submits component for promotion → Automated quality check → Team lead approves → Component in team library → All designers benefit → 10 hours saved

---

## Connections to Other Frameworks

**Foundational concepts**:
- **[4 C's Framework](#)** - How architecture maps to Context, Craft, Coordination, Capability domains
- **[8 Universal Agentic Patterns](#)** - How patterns get implemented at each tier (Pattern 1 at personal, Pattern 6 at team, Pattern 4 at enterprise)
- **[AI Product Manager Playbook](#)** - What personal agents PMs need in Tier 1
- **[AI Designer Playbook](#)** - What personal agents Designers need in Tier 1

**Implementation details**:
- **[Context Engineering Library](#)** - Team-level Claude Skills, MCP servers, prompt libraries
- **[Workflow Templates](#)** - Agentic design patterns for team/enterprise orchestration (Pattern 6)
- **[90-Day Transformation Roadmap](#)** - How to implement 3-tier architecture step-by-step

---

## Bottom Line

**The 3-tier architecture solves the core AI organizational challenge**: How do we balance individual productivity (personal tier) with team leverage (shared capabilities) and organizational risk (enterprise governance)?

**Three tiers**:
1. **Personal Workspace**: Role-specific agents for productivity amplification
2. **Team/Product Level**: Standardized capabilities, institutional knowledge, workflow automation
3. **Enterprise Infrastructure**: Compliance, governance, knowledge, orchestration

**Three access patterns**:
1. **Embedded AI**: Features in existing tools (Figma AI, Linear AI, Notion AI) — use first
2. **Integrated Assistants**: Standalone AI with plugins/MCP (Claude Projects, Cursor, NotebookLM) — use second
3. **Purpose-Built Tools**: Custom workflows for specific needs (n8n, custom agents) — use last

**Five key decisions**:
1. **Memory persistence**: What retains history across sessions? (Default: persistent for team/enterprise, configurable for personal)
2. **Context sharing**: How does knowledge flow between tiers? (Explicit promotion with quality gates, implicit sharing within tier)
3. **Capability governance**: Who can create/modify agents? (Liberal at personal, governed at team, restricted at enterprise)
4. **Cost attribution**: How do we track usage by tier/team/individual? (Tag all API calls, dashboard by tier + team + individual, alerts for spikes)
5. **Quality standards**: What's "good enough" at each tier? (Self-governed at personal, automated at team, enforced at enterprise)

**Critical insight**: Information must flow bidirectionally (personal discoveries → team standards → enterprise knowledge, and vice versa). Without flow, you get silos.

**Success looks like**:
- Week 4: Personal tier operational (80%+ adoption, 2x productivity)
- Week 12: Team tier operational (3-5 shared agents, 3x velocity)
- Week 16: Enterprise tier operational (compliance + knowledge + orchestration, 5-10x velocity on strategic workflows)
- 6 months: Full leverage (5-10x knowledge leverage, 70% faster onboarding, 100% compliance, full cost transparency)

**Your next step**:
1. Audit current state (Weeks 1-2): Map existing AI usage, identify gaps, assess risks
2. Design tier structure (Weeks 3-4): Define personal/team/enterprise agents, boundaries, governance
3. Start with personal tier (Weeks 5-8): Deploy high-value personal agents, establish quality gates
4. Expand to team tier (Weeks 9-12): Shared capabilities, workflow automation, team governance
5. Complete with enterprise tier (Weeks 13-16): Compliance, knowledge, orchestration, full integration

The architectural decision you make today determines what's possible 12 months from now. Choose wisely.

---

*For implementation details, see [90-Day Transformation Roadmap](#). For role-specific guidance, see [AI Product Manager Playbook](#) and [AI Designer Playbook](#). For technical patterns, see [8 Universal Agentic Patterns](#).*
