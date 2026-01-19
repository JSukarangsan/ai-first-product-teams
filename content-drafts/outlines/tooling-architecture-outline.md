# Enterprise AI Architecture - Organizational Design Outline

**Purpose**: Framework for organizing AI capabilities across Personal → Team → Enterprise levels

**Connection to 4 C's**: Primarily **Coordination** (how teams align) + **Context** (how information flows between levels)

**Target Audience**: VP Product, AI Product Managers, Engineering Leads designing org-wide AI strategy

---

## Introduction: The Core Insight

**The problem**:
- Teams treat AI tools as individual productivity hacks (everyone using ChatGPT/Claude differently)
- No shared capabilities across teams (each designer has their own prompts, no standardization)
- Enterprise needs (compliance, cost tracking, quality standards) ignored
- Knowledge silos at personal level, nothing feeds back to org

**The insight**:
- AI capabilities need to be organized in 3 tiers: Personal → Team → Enterprise
- Each tier has different purposes, governance, and sharing models
- Information flows bidirectionally (personal discoveries → team standards → enterprise knowledge)
- Architecture determines what's possible at each level

**What this framework helps you design**:
- Which capabilities belong at which tier
- How personal agents connect to team-level agents connect to enterprise infrastructure
- Governance model (who can create/modify/access what)
- Cost attribution and quality standards across tiers

---

## The 3-Tier Architecture

### Tier 1: Personal Workspace (Individual Contributors)

**Purpose**: Productivity amplification for individual roles

**Characteristics**:
- Each role has specialized agents/tools
- Customizable by individual (personal memory, preferences)
- Outputs must meet team standards (quality gates)
- Discoveries can be promoted to team level

**By Role**:

**PM**:
- Research synthesis agent (NotebookLM for competitive analysis)
- Roadmap prioritizer (Claude for RICE scoring, trade-off analysis)
- Competitive analyst (Glean for synthesizing market research)

**Designer**:
- Component generator (Figma Make for design system components)
- Design validator agent (checks accessibility, design system compliance)
- Prototype builder (V0 for rapid prototyping)

**Engineer**:
- Copilot / Claude Code (coding assistance)
- Code-review agent (checks standards, suggests improvements)
- Test generator (creates unit/integration tests)

**Researcher**:
- Interview synthesizer (themes, patterns from user interviews)
- Sentiment analyzer (Gemini for analyzing qualitative data)
- Report generator (synthesizes findings into shareable reports)

**Key design questions**:
- Memory persistence: Does each agent retain conversation history, or start fresh each session?
- Context sharing: Can PM's competitive analysis feed into Designer's component generator?
- Capability governance: Who can create new personal agents? Modify existing ones?
- Cost attribution: How do we track personal vs team vs enterprise costs?
- Quality standards: What outputs require review before sharing to team level?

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
- Feature-variant generator (creates A/B test variants following team standards)
- Workflow automator (team-specific workflows, e.g., PRD → tech spec → tasks)
- Team-level prompt library (Claude Projects with team knowledge, standards, patterns)

**Platform & Shared Tools**:
- Design-system enforcer (validates component usage, flags violations)
- CI/CD quality gate agent (checks code quality, test coverage, security before merge)

**Key design questions**:
- Memory boundaries: How does team context stay separate from other teams? When should it merge?
- Information flow: How do personal discoveries become team standards? What's the promotion process?
- Cross-team sharing: Can design team's component library be accessed by eng team's agents?
- Governance: Who owns team-level agents? Who can modify prompts/context?
- Quality enforcement: How do we ensure team agents maintain standards?

---

### Tier 3: Enterprise Infrastructure (Org-wide)

**Purpose**: Institutional memory, compliance, governance, orchestration

**Characteristics**:
- Queryable by all tiers (personal and team agents can access)
- Enforces org-wide standards (brand, regulatory, privacy)
- Routes requests to appropriate agents
- Auditable and traceable

**Knowledge & Memory**:
- Glean (institutional search across all docs, decisions, conversations)
- Decision-history retriever (why did we decide X? what were the tradeoffs?)

**Compliance & Governance**:
- Brand/regulatory checker (ensures outputs meet brand guidelines, legal requirements)
- Data privacy verifier (flags PII/sensitive data in outputs before sharing)

**Orchestration & Meta**:
- Agent router (directs user request to appropriate personal/team/enterprise agent)
- Workflow orchestrator (coordinates multi-agent workflows across tiers)

**Key design questions**:
- Access control: Which enterprise agents are accessible to all vs restricted?
- Audit trail: How do we track usage, decisions, and outputs across all tiers?
- Cost allocation: How do we attribute enterprise infrastructure costs back to teams?
- Knowledge curation: How does information flow from teams → enterprise knowledge base?
- Orchestration logic: When does a request need multi-tier coordination?

---

## Access Patterns: How Teams Interact with AI

### Pattern 1: Embedded AI Features & Functionality

**What it is**: AI capabilities built into existing tools your team already uses

**Examples**:
- Figma AI features (generative fill, text-to-design)
- Google Workspace Gemini (email drafting, doc summarization)
- Linear AI (issue writing, triage)
- Notion AI (page generation, database queries)

**When to use**:
- Team already lives in the tool
- AI feature is directly related to primary task
- No workflow context-switching needed

**Governance considerations**:
- How do embedded features access team/enterprise context?
- Can outputs be reviewed before publishing?
- How do we track costs across embedded features?

---

### Pattern 2: Integrated Assistants and Coding Agents

**What it is**: Standalone AI assistants accessed via plugins, extensions, or integrations

**Examples**:
- Claude / Gemini web & desktop apps with custom integrations
- AI-assisted coding tools (Figma Make, Cursor, V0)
- Research tools (NotebookLM with custom data sources)
- Custom agents via plugins / MCP servers

**When to use**:
- Need more flexibility than embedded features
- Task requires cross-tool context (e.g., Figma → Linear → GitHub)
- Want to standardize prompts/workflows across tools

**Governance considerations**:
- How do assistants access team-level context (Claude Projects, MCP servers)?
- Can personal assistants connect to enterprise knowledge?
- How do we ensure assistants follow team standards?

---

### Pattern 3: Purpose-Built & Deployed Tools

**What it is**: Custom-built AI tools deployed for specific workflows

**Examples**:
- Knowledge retrieval & summarization (RAG via NotebookLM, Glean)
- Pre-built workflows (n8n, Elven for design-to-code)
- Custom agents deployed via internal tools

**When to use**:
- Workflow doesn't fit into existing tools
- Need strict governance/compliance
- High-volume repetitive tasks (worth engineering investment)

**Governance considerations**:
- Who can deploy custom tools?
- How do custom tools integrate with team/enterprise tiers?
- What's the maintenance model (who owns, updates, retires)?

---

## Key Architectural Decisions

### Decision 1: Memory Persistence

**Question**: Which agents should retain conversation history vs start fresh each session?

**Considerations**:
- **Personal agents**: Long-term memory across sessions (e.g., PM's competitive analysis builds over time)
- **Team agents**: Shared memory accessible to all team members (e.g., design system knowledge)
- **Enterprise agents**: Institutional memory (decision history, past projects)

**Tradeoffs**:
- Persistent memory = better context, but potential for stale information
- Fresh sessions = always current, but lose historical context

**Design principle**: Default to persistent for team/enterprise, configurable for personal

---

### Decision 2: Context Sharing

**Question**: How should agents share context within teams vs across organizational boundaries?

**Levels of sharing**:
- **Within personal tier**: PM's research → PM's roadmap prioritizer (same individual)
- **Personal → Team**: Designer's validated component → Team design system (promotion)
- **Team → Enterprise**: Team decisions → Enterprise decision history (institutional memory)
- **Cross-team**: Design team's components → Eng team's code generator (collaboration)

**Governance**:
- What context requires approval before sharing?
- How do we prevent sensitive context from crossing boundaries?
- When should cross-team context be mediated by enterprise tier?

**Design principle**: Explicit promotion between tiers, implicit sharing within tier

---

### Decision 3: Capability Governance

**Question**: Who can create new agents, modify existing ones, or access sensitive capabilities?

**Governance model**:
- **Personal tier**: Individuals can create/customize, outputs must meet quality standards
- **Team tier**: Team leads approve new agents, team members can configure
- **Enterprise tier**: Central team creates/maintains, access controlled by role

**Controls**:
- Agent creation: Who can spin up new agents at each tier?
- Agent modification: Who can change prompts, context, tools?
- Capability access: Which roles can access compliance checkers, decision history, etc.?
- Output gates: What requires review before sharing to next tier?

**Design principle**: Liberal at personal tier, governed at team tier, restricted at enterprise tier

---

### Decision 4: Cost Attribution

**Question**: How do we track and allocate token usage across personal, team, and enterprise agents?

**Attribution model**:
- **Personal agents**: Attributed to individual (personal budget or team pool)
- **Team agents**: Attributed to team (team budget, tracked by project)
- **Enterprise agents**: Attributed to org (shared infrastructure cost)

**Tracking mechanisms**:
- Tag all API calls with tier + team + individual
- Dashboard showing cost by role, team, tier
- Alerts for unusual usage patterns
- Budgets with soft/hard limits

**Design principle**: Transparent attribution, soft limits at personal/team, hard limits at enterprise

---

### Decision 5: Quality Standards

**Question**: What constitutes "good enough" output at each tier, and how do we enforce it?

**Quality criteria by tier**:
- **Personal**: Meets individual's standards (self-review)
- **Team**: Meets team standards (peer review, automated checks)
- **Enterprise**: Meets org standards (compliance, brand, legal)

**Enforcement mechanisms**:
- Personal → Team promotion: Quality gate agent reviews before sharing
- Team outputs: CI/CD quality gate, design system enforcer
- Enterprise: Brand/regulatory checker, data privacy verifier

**Examples**:
- Designer's component → Design validator checks accessibility, design system compliance
- Engineer's code → Code-review agent checks standards, test coverage
- PM's feature spec → Completeness checker ensures all sections filled

**Design principle**: Self-governed at personal, automated at team, enforced at enterprise

---

## Real Examples: How Teams Have Designed This

### Example 1: Webflow (Design-to-Code Workflow)

**Architecture**:
- **Personal**: Designers use Figma Make (component generator) + V0 (prototyping)
- **Team**: Figma + MCP servers connect to team component library (Claude Projects)
- **Enterprise**: Design system enforcer validates components before production

**Access pattern**: Integrated Assistants (Figma Make via MCP)

**Key decisions**:
- Memory: Team component library persistent, designer sessions ephemeral
- Context sharing: Validated components promoted from personal → team library
- Governance: Designers can generate, team lead approves promotion to library
- Cost: Personal budget for exploration, team budget for validated components
- Quality: Automated accessibility + design system checks before promotion

**Result**: 40% faster design-to-code, 95% component compliance

---

### Example 2: Linear (Issue Triage & Writing)

**Architecture**:
- **Personal**: Engineers use AI-assisted issue writing (embedded Linear AI)
- **Team**: Issue triage agent categorizes, prioritizes, routes (Linear AI with project context)
- **Enterprise**: N/A (team-level only, no enterprise tier yet)

**Access pattern**: Embedded AI features (Linear AI)

**Key decisions**:
- Memory: Shared team context (project goals, priorities, assignment logic)
- Context sharing: All issues visible to team, categorization logic shared
- Governance: Anyone can write issues, triage agent applies team standards
- Cost: Team-level, attributed to Linear subscription
- Quality: Triage agent ensures consistent categorization, priority scoring

**Result**: 10 hours/week saved, 95% classification accuracy

---

### Example 3: Notion (Template & Content Generation)

**Architecture**:
- **Personal**: Individual template creation (Notion AI)
- **Team**: Template library (Claude Projects with team patterns)
- **Enterprise**: Brand/regulatory checker ensures compliance

**Access pattern**: Embedded AI + Integrated Assistants

**Key decisions**:
- Memory: Team template patterns persistent, personal sessions fresh
- Context sharing: Approved templates → team library, team library → personal generation
- Governance: Anyone can create, team lead approves for library, enterprise checks brand compliance
- Cost: Individual Notion AI usage + team Claude Projects subscription
- Quality: Brand checker (enterprise) + peer review (team) before library promotion

**Result**: 85% faster template creation, $26K/month designer time savings

---

## Implementation Roadmap

### Phase 1: Audit Current State (Week 1-2)

**Map existing AI usage**:
- Which tools are individuals using? (ChatGPT, Claude, Copilot, etc.)
- What workflows already have AI embedded? (Figma, Notion, Linear, etc.)
- What team-level capabilities exist? (Shared prompts, Claude Projects, etc.)
- What enterprise needs are unmet? (Compliance, cost tracking, quality standards)

**Questions to answer**:
- Where are the silos? (personal knowledge not flowing to team)
- Where are the gaps? (no team-level standardization)
- Where are the risks? (ungoverned personal usage, cost overruns)

---

### Phase 2: Design Tier Structure (Week 3-4)

**For each role, define**:
- Personal agents needed (what tools/workflows for PM, Designer, Engineer, Researcher?)
- Team agents needed (what shared capabilities across team?)
- Enterprise agents needed (what org-wide infrastructure?)

**Define boundaries**:
- What context stays personal? What gets promoted to team? What flows to enterprise?
- Who can create/modify agents at each tier?
- How do outputs get reviewed before promotion?

**Choose access patterns**:
- Which workflows use embedded AI features?
- Which use integrated assistants?
- Which need purpose-built tools?

---

### Phase 3: Implement Personal Tier (Week 5-8)

**Start with high-value workflows**:
- PM: Research synthesis (NotebookLM) + Roadmap prioritizer (Claude)
- Designer: Component generator (Figma Make) + Design validator
- Engineer: Coding assistance (Claude Code / Cursor) + Code review agent
- Researcher: Interview synthesizer + Report generator

**Build quality gates**:
- Personal → Team promotion criteria (what makes a component "team-ready"?)
- Automated checks (design system compliance, code standards, completeness)

---

### Phase 4: Implement Team Tier (Week 9-12)

**Deploy shared capabilities**:
- Team-level prompt libraries (Claude Projects with standards, patterns, examples)
- Workflow automators (design-to-code, PRD → tasks, etc.)
- Platform tools (design system enforcer, CI/CD quality gates)

**Set up governance**:
- Team leads approve new agents
- Cost attribution by team
- Quality standards enforced automatically

---

### Phase 5: Implement Enterprise Tier (Week 13-16)

**Deploy infrastructure**:
- Knowledge & memory (Glean for institutional search, decision history)
- Compliance & governance (brand checker, privacy verifier)
- Orchestration (agent router, workflow orchestrator)

**Set up monitoring**:
- Cost tracking across all tiers
- Quality metrics (compliance rate, error rate)
- Usage patterns (who's using what, for what tasks)

---

## Integration with 4 C's Framework

### Context (All tiers, especially Team → Enterprise)
- **Personal**: Individual context (research notes, past designs, code patterns)
- **Team**: Shared context (design system, coding standards, project knowledge)
- **Enterprise**: Institutional context (decision history, brand guidelines, compliance rules)
- **Assessment**: Is context accessible at the right tier? Does it flow between tiers?

### Craft (Personal + Team tiers)
- **Personal**: Role-specific techniques codified as agents (design validator, code reviewer)
- **Team**: Team standards as Claude Skills, prompt libraries
- **Assessment**: Are best practices codified? Can new team members access them?

### Coordination (Team + Enterprise tiers)
- **Team**: Workflow automators connect personal outputs to team inputs
- **Enterprise**: Agent router + workflow orchestrator coordinate cross-team work
- **Assessment**: Are handoffs automated? Do teams coordinate via agents?

### Capability (All tiers)
- **Personal**: Can individuals use tier-appropriate agents?
- **Team**: Can team members configure/customize team agents?
- **Enterprise**: Who maintains enterprise infrastructure?
- **Assessment**: Do roles reflect agent capabilities at each tier?

---

## Common Pitfalls

### Pitfall 1: Personal Silos (No Team Tier)
**What it looks like**: Everyone uses ChatGPT differently, no shared capabilities

**Why it fails**: Personal knowledge doesn't scale, new team members start from zero, quality varies wildly

**Fix**: Build team tier (shared prompts, Claude Projects, validated workflows)

---

### Pitfall 2: Over-Centralization (Enterprise-Only)
**What it looks like**: "We'll build one AI system for everyone"

**Why it fails**: Doesn't fit anyone's workflow, too slow to adapt, kills experimentation

**Fix**: Personal tier for exploration, team tier for standardization, enterprise for governance

---

### Pitfall 3: No Governance (Free-For-All)
**What it looks like**: Everyone can create agents, no cost tracking, no quality standards

**Why it fails**: Cost overruns, compliance risks, quality degradation

**Fix**: Define governance model (who can create/modify at each tier, quality gates, cost attribution)

---

### Pitfall 4: Wrong Access Pattern
**What it looks like**: Building custom tool when embedded feature exists, or vice versa

**Why it fails**: Wasted engineering effort, poor adoption (doesn't fit workflow)

**Fix**: Map workflow to access pattern (embedded → integrated → purpose-built, in that order)

---

### Pitfall 5: No Information Flow Between Tiers
**What it looks like**: Personal agents don't feed team knowledge, team agents don't access enterprise context

**Why it fails**: Silos persist, institutional learning doesn't happen, same mistakes repeated

**Fix**: Design explicit promotion paths (personal → team → enterprise, with quality gates)

---

## See Also

- **[4 C's Framework](#)** - How architecture maps to Context, Craft, Coordination, Capability
- **[Role Playbooks](#)** - What personal agents each role needs
- **[Context Engineering Library](#)** - Team-level Claude Skills and prompt libraries
- **[Workflow Templates](#)** - Agentic design patterns for team/enterprise orchestration

---

## Bottom Line

**The 3-tier architecture**:
1. **Personal Workspace** (Individual Contributors): Role-specific agents for productivity amplification
2. **Team/Product Level** (Shared): Standardized capabilities, institutional knowledge, workflow automation
3. **Enterprise Infrastructure** (Org-wide): Compliance, governance, knowledge, orchestration

**Three access patterns**:
1. **Embedded AI**: Features in existing tools (Figma, Linear, Notion)
2. **Integrated Assistants**: Standalone AI with plugins/MCP (Claude, Cursor, NotebookLM)
3. **Purpose-Built Tools**: Custom workflows for specific needs (n8n, Elven, custom agents)

**Five key decisions**:
1. **Memory persistence**: What retains history across sessions?
2. **Context sharing**: How does knowledge flow between tiers?
3. **Capability governance**: Who can create/modify agents?
4. **Cost attribution**: How do we track usage by tier/team/individual?
5. **Quality standards**: What's "good enough" at each tier?

**Critical insight**: Information must flow bidirectionally (personal discoveries → team standards → enterprise knowledge, and vice versa). Without flow, you get silos.

---

**Status**: Outline rewritten to match organizational architecture model
**Next Step**: Jon approves → expand to full draft in `drafts/` folder
