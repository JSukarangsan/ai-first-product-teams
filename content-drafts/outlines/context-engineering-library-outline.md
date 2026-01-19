# Context Engineering Library - Outline

**Version**: 2.0
**Last Updated**: 2026-01-15
**Status**: Complete outline, awaits content extraction
**Format**: How-to guide (not marketing)
**Target Audience**: Product teams, Designers, PMs, Engineers adopting AI tools

---

## Introduction: What Is Context Engineering?

### The Core Insight

**The Fundamental Equation:**
```
AI Output Quality = f(Context Quality)
```

**What This Means:**
The quality of AI-generated work depends entirely on the quality of context you provide. More context = better outputs. But random context doesn't help—it must be **structured, relevant, and retrievable**.

**The Problem:**
- Most teams use AI tools with generic prompts ("write a PRD", "review this design")
- AI has no company context (brand voice, past decisions, design standards)
- Results are generic, require heavy editing, don't match company standards
- Teams abandon AI tools ("AI doesn't work for our use case")

**The Reality:**
AI tools CAN work for company-specific use cases—but only if you engineer the context systematically.

---

### The Practice: Systematic Context Provision

**Context Engineering is:**
The practice of structuring, organizing, and delivering context to AI systems in ways that maximize output quality and consistency.

**Not Just Prompting:**
- **Prompting**: Ad-hoc instructions for a single task ("write this email")
- **Context Engineering**: Systematic context structures for repeatable tasks ("write emails following our brand voice, using past email examples as templates")

**The Difference:**
- **Without Context Engineering**: Every prompt is manual, outputs are inconsistent, requires heavy human review
- **With Context Engineering**: Prompts become reusable protocols, outputs are consistent, minimal human review needed

---

### The Library: Ready-to-Use Context Artifacts

**What This Library Provides:**
5 types of context artifacts you can use immediately to improve AI output quality:

1. **Claude Skills** - Behavioral protocols for repeatable tasks
2. **System Instructions** - Identity definitions for consistent AI behavior
3. **Agents** - Orchestrated workflows with tools + memory
4. **Workflow Templates** - Agentic design patterns (sequential, parallel, orchestrator)
5. **Downloadable Templates** - Documents and tools (ROI calculators, rubrics, PRDs)

**How to Use:**
- **Browse by use case** (design workflows, PM workflows, research workflows)
- **Browse by maturity level** (beginner → intermediate → advanced)
- **Browse by context type** (domain, technical, institutional, process)
- **Download and adapt** (all artifacts are templates, customize for your context)

---

## The Four Types of Context

### Framework Overview

**The Core Framework:**
AI needs four distinct types of context to produce company-specific outputs. Each type addresses different questions AI must answer:

1. **Domain Context**: "What product/features are we building?" (Product knowledge)
2. **Technical Context**: "How do we build it?" (Design systems, code patterns, architecture)
3. **Institutional Context**: "Why do we do it this way?" (Brand, legal, compliance, past decisions)
4. **Process Context**: "How do we work together?" (Workflows, approvals, documentation standards)

**Why Four Types:**
- **Domain alone**: AI knows what you're building but not how, why, or the process
- **Technical alone**: AI knows implementation patterns but not product context, constraints, or workflows
- **Institutional alone**: AI knows constraints but not what to build, how to build, or workflows
- **Process alone**: AI knows workflows but not product knowledge, implementation, or constraints
- **All four together**: AI understands the complete picture (product + implementation + constraints + process)

**When to Prioritize Which:**
- **Start with Domain + Process** (30-50% faster) - what we're building + how we work
- **Add Technical** (50-70% faster) - how we implement (design system, code standards)
- **Add Institutional** (70-90% faster) - why we make certain decisions (brand, legal, past learnings)

---

### Type 1: Domain Context (Product Knowledge)

#### What It Is

**Definition:**
Product-specific knowledge about what you're building, user problems you're solving, features you're shipping, and customer insights driving decisions.

**The Questions It Answers:**
- What features exist in our product?
- What problems are we solving for customers?
- What user research have we done?
- What's on our roadmap and why?
- How do our features connect to each other?

**Why It Matters:**
Without domain context, AI generates features/designs that:
- Solve wrong problems (not actual customer pain points)
- Ignore existing features (reinvent what already exists)
- Miss product strategy (features that don't align with roadmap)
- Lack customer grounding (not based on real user research)

#### Common Sources

**Where This Context Lives:**

**Product Management Tools:**
- Jira projects (epics, user stories, acceptance criteria)
- Asana boards (features, tasks, project status)
- PRDs (product requirements documents)
- Roadmap decks (strategic themes, priorities)

**Research Tools:**
- Dovetail (user interview synthesis)
- UserTesting (usability test results)
- Customer feedback databases (support tickets, NPS)
- User personas and journey maps

**Design Tools:**
- Figma (feature specs, user flows)
- Miro (product strategy maps, user journeys)
- FigJam (brainstorming, feature ideation)

**Documentation:**
- Notion (product specs, feature docs)
- Google Docs (strategy docs, one-pagers)
- Airtable (feature databases, customer insights)

#### How to Make It AI-Accessible

**Level 1: Upload Key Documents**
- Upload 5-10 critical PRDs to Claude Projects
- Add product roadmap deck
- Include user research synthesis docs
- **Time**: 1-2 hours | **Impact**: 30% improvement in product-relevant outputs

**Level 2: Structured Knowledge Base**
- Organize all PRDs, user research, feature specs in searchable format
- Tag by feature area, user problem, customer segment
- Create product glossary (feature names, user terminology)
- **Time**: 8-12 hours | **Impact**: 50% improvement + consistency across team

**Level 3: RAG or MCP Integration**
- Implement RAG with vector database (query "features for power users" → retrieves relevant PRDs)
- Or MCP server connecting to Jira, Notion, Airtable (AI reads live product data)
- Enable bidirectional (AI can read AND write to product docs)
- **Time**: 40-80 hours | **Impact**: 70% improvement + always up-to-date

#### Real Examples

**Example 1: Feature Ideation with Domain Context**
```
WITHOUT Domain Context:
User: "Generate ideas for improving notifications"
AI: "Add push notifications, email digests, in-app badges" (generic features)

WITH Domain Context (AI has access to user research showing notification fatigue):
User: "Generate ideas for improving notifications"
AI: "Based on your user research (source: UserTesting Q3 2025), 68% of users report notification fatigue.
Instead of MORE notifications, consider:
1. Smart bundling (group related notifications)
2. User-controlled quiet hours
3. Notification priority levels (urgent vs. FYI)
These align with your roadmap theme 'User Control & Transparency.'"
```

**Example 2: PRD Creation with Domain Context**
```
WITHOUT Domain Context:
User: "Draft PRD for search improvements"
AI: [Generates generic search features without product context]

WITH Domain Context (AI has access to past PRDs, user research, roadmap):
User: "Draft PRD for search improvements"
AI: "Based on past PRD structure (source: Search V1 PRD) and user research (source: Search Usability Study Q2 2025),
here's a draft PRD:

**Problem**: 42% of users can't find documents they created (cite: Usability Study)
**User Stories**: References your existing user story format from past PRDs
**Success Metrics**: Uses your standard metrics framework (adoption, engagement, satisfaction)
**Dependencies**: Notes dependency on Search V1 (already shipped) and Document Tagging (on roadmap Q1 2026)"
```

#### Use Cases by Role

**Product Managers:**
- Draft PRDs referencing past PRD structure and user research
- Generate feature ideas grounded in customer pain points
- Prioritize features based on roadmap themes and user data
- Create user stories following company template

**Designers:**
- Design features that solve actual user problems (not generic patterns)
- Reference past design decisions for consistency
- Ground design choices in user research findings
- Validate designs against product strategy

**Engineers:**
- Understand product context when implementing features
- Make technical trade-offs aligned with product priorities
- Reference past implementations for consistency
- Ask product questions during implementation

---

### Type 2: Technical Context (Implementation Knowledge)

#### What It Is

**Definition:**
Design system components, code patterns, architecture decisions, API specifications, and technical standards that define HOW you build.

**The Questions It Answers:**
- What components exist in our design system?
- What code patterns should we follow?
- What architecture decisions have we made?
- What APIs do we use and how?
- What are our technical standards (performance, security, accessibility)?

**Why It Matters:**
Without technical context, AI generates implementations that:
- Don't match design system (generic buttons, not YOUR button component)
- Violate code standards (wrong naming, anti-patterns, security issues)
- Ignore architecture decisions (reinvent patterns you already use)
- Miss accessibility requirements (don't follow WCAG standards)

#### Common Sources

**Where This Context Lives:**

**Design Systems:**
- Figma (design components, tokens, usage guidelines)
- Storybook (component library, documentation)
- Zeroheight (design system documentation)
- Tokens Studio (design token management)

**Code Repositories:**
- GitHub (code patterns, architecture docs, ADRs)
- Internal wikis (coding standards, best practices)
- API documentation (endpoint specs, authentication)
- Architecture Decision Records (ADRs)

**Testing & Quality:**
- Testing dashboards (test coverage, performance metrics)
- Accessibility audit reports (WCAG compliance)
- Performance monitoring (Core Web Vitals, API latency)

**Documentation:**
- Internal wikis (technical standards, setup guides)
- README files (component usage, API integration)
- Confluence (architecture diagrams, technical specs)

#### How to Make It AI-Accessible

**Level 1: Upload Key Documentation**
- Upload design system docs to Claude Projects
- Add coding standards document
- Include API documentation
- **Time**: 2-4 hours | **Impact**: 40% improvement in standards compliance

**Level 2: MCP for Design System or Code Standards**
- Figma MCP (AI reads design components directly from Figma)
- GitHub MCP (AI reads code patterns from repository)
- Create searchable component catalog
- **Time**: 12-20 hours | **Impact**: 60% improvement + always up-to-date

**Level 3: Full RAG Integration**
- Vector database with design system, code standards, ADRs, API docs
- AI retrieves relevant technical context at query time
- Bidirectional (AI can read components AND suggest improvements)
- **Time**: 60-100 hours | **Impact**: 80% improvement + proactive detection

#### Real Examples

**Example 1: Component Generation with Technical Context**
```
WITHOUT Technical Context:
User: "Create a button component"
AI: [Generates generic button with basic HTML/CSS]

WITH Technical Context (AI has access to design system via Figma MCP):
User: "Create a button component"
AI: "Based on your design system (source: Figma - Components/Button):

Variants:
- Primary (brand-primary color, 16px padding, medium weight font)
- Secondary (brand-secondary color, 16px padding, medium weight font)
- Tertiary (transparent background, brand-primary text)

Sizes:
- Small (32px height, 12px/24px padding)
- Medium (40px height, 16px/32px padding)
- Large (48px height, 20px/40px padding)

States: default, hover, active, disabled, loading

Accessibility:
- Min touch target: 44x44px (WCAG 2.1 AA)
- ARIA labels required
- Keyboard navigation support

Naming: Button, Button--primary, Button--small"
```

**Example 2: Code Review with Technical Context**
```
WITHOUT Technical Context:
User: "Review this code for best practices"
AI: [Generic code review suggestions]

WITH Technical Context (AI has access to company code standards):
User: "Review this React component"
AI: "Code review based on your standards (source: Engineering Wiki - React Standards):

✅ Follows naming convention (PascalCase for components)
✅ Includes TypeScript types
❌ Missing error boundary (company standard: all components must have error handling)
❌ Using inline styles (company standard: use styled-components or CSS modules)
❌ No accessibility testing (company standard: all components must pass axe-core checks)

Performance:
- Consider memoizing expensive calculations (see: Performance Guide)
- Add React.memo for components that re-render frequently

Security:
- Validate user input before rendering (XSS prevention)
- Reference: Security Guidelines - Input Validation"
```

#### Use Cases by Role

**Designers:**
- Generate designs using actual design system components (not generic patterns)
- Validate designs against design tokens (spacing, colors, typography)
- Check accessibility compliance (WCAG 2.1 AA standards)
- Reference past design decisions for consistency

**Engineers:**
- Write code following company coding standards
- Use established architecture patterns (not reinvent)
- Reference API documentation for correct implementation
- Get code reviews that enforce company standards

**Product Managers:**
- Understand technical constraints when spec'ing features
- Reference architecture decisions in PRDs
- Validate feasibility against technical standards
- Communicate technical trade-offs accurately

---

### Type 3: Institutional Context (Organizational Knowledge)

#### What It Is

**Definition:**
Organizational constraints (legal, brand, compliance), past decisions and their rationales, failed experiments and lessons learned, successful patterns to replicate.

**The Questions It Answers:**
- Why do we make decisions this way?
- What have we tried before (and why did it fail/succeed)?
- What are our brand guidelines?
- What legal/compliance constraints must we follow?
- What organizational principles guide us?

**Why It Matters:**
Without institutional context, AI generates work that:
- Violates brand guidelines (wrong voice, visual identity)
- Ignores legal constraints (GDPR, accessibility laws, compliance)
- Repeats past failures (suggests features already tried and failed)
- Misses organizational values (contradicts company principles)

#### Common Sources

**Where This Context Lives:**

**Brand & Marketing:**
- Brand guidelines (voice, visual identity, messaging)
- Marketing decks (positioning, value props, messaging)
- Content style guides (tone, terminology, grammar)

**Legal & Compliance:**
- Legal docs (terms of service, privacy policy, GDPR compliance)
- Compliance guidelines (industry regulations, data handling)
- Accessibility standards (WCAG, ADA compliance requirements)

**Strategy & History:**
- Strategy decks (company vision, mission, values)
- Post-mortems (failed experiments, lessons learned)
- Success stories (what worked well, why, how to replicate)
- Architecture Decision Records (why we chose this approach)

**Documentation:**
- Confluence (organizational knowledge, past decisions)
- Google Drive (strategy docs, legal docs, brand guidelines)
- Internal wikis (company history, culture docs, principles)

#### How to Make It AI-Accessible

**Level 1: Upload Core Documents**
- Upload brand guidelines to Claude Projects
- Add legal/compliance docs
- Include key strategy decks and post-mortems
- **Time**: 2-4 hours | **Impact**: 30% improvement in brand/compliance alignment

**Level 2: Organized Knowledge Base**
- Centralize all brand, legal, compliance, strategy docs
- Tag by category (brand, legal, past decisions, successes, failures)
- Create decision log (why we made each major decision)
- **Time**: 12-20 hours | **Impact**: 50% improvement + organizational memory

**Level 3: RAG with Institutional Memory**
- Vector database with brand guidelines, legal docs, ADRs, post-mortems
- AI retrieves relevant constraints and past decisions at query time
- Proactive detection (AI flags when suggestion violates past learnings)
- **Time**: 40-80 hours | **Impact**: 70% improvement + prevents repeating mistakes

#### Real Examples

**Example 1: Feature Ideation with Institutional Context**
```
WITHOUT Institutional Context:
User: "Generate ideas for monetization"
AI: "Add ads, freemium model, subscription tiers" (generic suggestions)

WITH Institutional Context (AI has access to past experiments and brand values):
User: "Generate ideas for monetization"
AI: "Based on past experiments and company values:

⚠️ Avoid: Display ads (tested Q2 2024, 40% user churn, violates brand principle 'respect user attention')

✅ Consider:
1. Premium features tier (aligns with freemium model tested Q3 2024, 18% conversion)
2. Team plans (market research shows demand from SMBs, no past experiment)
3. API access tier (requested by 200+ users, low implementation cost)

Brand Alignment: All options align with brand value 'user choice and control' (source: Brand Guidelines 2025)"
```

**Example 2: Design Review with Institutional Context**
```
WITHOUT Institutional Context:
User: "Review this landing page design"
AI: [Generic design feedback]

WITH Institutional Context (AI has access to brand guidelines and past learnings):
User: "Review this landing page design"
AI: "Design review against brand guidelines (source: Brand Guidelines 2025):

Brand Alignment:
✅ Color palette matches brand colors
✅ Typography uses brand fonts (Inter for headers, System for body)
❌ Voice is too formal (brand guideline: 'direct and practical, no fluff')
❌ CTA copy is vague (brand guideline: 'always actionable, specific')

Legal Compliance:
❌ Missing cookie consent banner (GDPR requirement)
❌ No accessibility statement link (ADA compliance)

Past Learnings:
✅ Avoids carousel (A/B test Q1 2024: -25% engagement)
⚠️ Consider social proof (A/B test Q3 2024: +18% conversion with testimonials)"
```

#### Use Cases by Role

**Product Managers:**
- Reference past experiments (don't repeat failures)
- Ensure features align with company values
- Validate ideas against legal/compliance constraints
- Ground decisions in organizational learnings

**Designers:**
- Follow brand guidelines (voice, visual identity)
- Ensure accessibility compliance (WCAG, ADA)
- Reference past design decisions (consistency)
- Avoid patterns that failed in past tests

**Marketers:**
- Maintain brand voice across all content
- Reference successful messaging patterns
- Ensure legal compliance (claims, data usage)
- Ground campaigns in company values

---

### Type 4: Process Context (Workflow Knowledge)

#### What It Is

**Definition:**
Workflow templates, approval chains, documentation standards, team communication patterns, success metrics/KPIs, stakeholder requirements, review processes.

**The Questions It Answers:**
- How do we get work done?
- Who approves what?
- What's our documentation standard?
- How do teams communicate?
- What metrics define success?
- What's our review process?

**Why It Matters:**
Without process context, AI generates work that:
- Skips required steps (missing approvals, reviews, documentation)
- Uses wrong format (doesn't follow team templates)
- Ignores stakeholders (misses required sign-offs)
- Can't integrate into workflows (doesn't fit existing processes)

#### Common Sources

**Where This Context Lives:**

**Project Management Tools:**
- Asana (workflows, approval chains, task dependencies)
- Jira (sprint processes, ticket formats, story point estimation)
- Monday (project timelines, stakeholder requirements)
- Linear (issue templates, status workflows)

**Documentation:**
- Google Docs (workflow templates, process docs)
- Notion (team playbooks, runbooks, SOPs)
- Internal wikis (onboarding guides, process maps)
- Slack channels (communication patterns, decision logs)

**Metrics & Reporting:**
- KPI dashboards (success metrics, team velocity)
- OKR docs (objectives, key results, progress tracking)
- Retrospective notes (process improvements, blockers)
- Status reports (project health, team capacity)

**Templates:**
- PRD templates (company-standard structure)
- Design brief templates (required sections)
- Code review checklists (steps to follow)
- Meeting agendas (standard formats)

#### How to Make It AI-Accessible

**Level 1: Upload Key Templates & Processes**
- Upload PRD template, design brief template, code review checklist
- Add workflow diagrams (approval chains, review processes)
- Include KPI dashboard screenshots or docs
- **Time**: 2-4 hours | **Impact**: 40% improvement in workflow compliance

**Level 2: Structured Process Documentation**
- Document all workflows (feature development, design review, code deployment)
- Create approval chain maps (who reviews what, in what order)
- Standardize communication patterns (Slack channels, meeting formats)
- **Time**: 12-20 hours | **Impact**: 60% improvement + onboarding acceleration

**Level 3: MCP or Workflow Automation**
- MCP to Jira, Asana, Linear (AI reads actual workflow state)
- Workflow automation (AI triggers next step when previous completes)
- Process analytics (AI suggests improvements based on bottlenecks)
- **Time**: 60-100 hours | **Impact**: 80% improvement + continuous optimization

#### Real Examples

**Example 1: PRD Creation with Process Context**
```
WITHOUT Process Context:
User: "Draft a PRD"
AI: [Generates PRD with generic structure]

WITH Process Context (AI has access to PRD template and approval workflow):
User: "Draft a PRD for search improvements"
AI: "Based on your PRD template (source: Notion - PM Playbook):

**Required Sections** (per template):
- Executive Summary
- Problem Statement (validated with user research)
- User Stories (using standard format: As a [user], I want [goal], so that [benefit])
- Acceptance Criteria (must be testable)
- Success Metrics (using OKR framework)
- Technical Feasibility (reviewed by Engineering lead)
- Dependencies (upstream/downstream features)
- Risks & Mitigations

**Approval Workflow** (per process doc):
1. Draft → PM reviews for completeness
2. PM → Design reviews for feasibility
3. Design → Engineering reviews for technical approach
4. Engineering → Product Lead approves for roadmap inclusion

**Required Attachments**:
- User research synthesis (from Dovetail)
- Design mockups (from Figma)
- Technical spec (from Engineering)

Next Step: Tag @design-lead and @engineering-lead for review"
```

**Example 2: Design Review with Process Context**
```
WITHOUT Process Context:
User: "Review this design"
AI: [Generic design feedback]

WITH Process Context (AI has access to design review checklist and process):
User: "Review this checkout flow design"
AI: "Design review following your process (source: Design Playbook - Review Checklist):

**Review Checklist** (per standard):
✅ Visual hierarchy (CTAs prominent, scannability high)
✅ Accessibility (WCAG 2.1 AA compliant)
✅ Brand alignment (colors, typography, voice)
⚠️ UX best practices: Missing error state designs
❌ Design system compliance: Using custom button instead of design system Button component
❌ Responsive design: No mobile breakpoints shown

**Process Requirements**:
❌ Missing: Accessibility audit (required before engineering handoff)
❌ Missing: Product Lead sign-off (required for checkout changes)
⚠️ Reminder: Engineering needs Figma Dev Mode link (standard handoff format)

**Next Steps** (per workflow):
1. Add error state designs
2. Replace custom button with design system component
3. Create mobile breakpoints
4. Run accessibility audit (axe DevTools)
5. Get Product Lead approval
6. Tag @engineering-lead with Dev Mode link"
```

#### Use Cases by Role

**Product Managers:**
- Draft PRDs following company template
- Trigger correct approval workflow
- Include required sections and stakeholders
- Track progress against process milestones

**Designers:**
- Follow design review checklist
- Ensure required design deliverables
- Get correct stakeholder sign-offs
- Integrate with engineering handoff process

**Engineers:**
- Follow code review checklist
- Include required documentation
- Trigger CI/CD workflows correctly
- Tag appropriate reviewers per process

---

## How the Four Types Work Together

### The Complete Picture

**Most Effective: All Four Types Combined**

**Foundation Layer: Domain + Technical**
- **Domain**: What we're building (product features, user problems)
- **Technical**: How we build it (design system, code patterns)
- Result: AI generates implementations that solve real problems using YOUR standards

**Constraint Layer: Institutional**
- **Institutional**: Why we make certain decisions (brand, legal, past learnings)
- Result: AI respects organizational constraints and avoids past mistakes

**Execution Layer: Process**
- **Process**: How we work together (workflows, approvals, communication)
- Result: AI outputs integrate into existing workflows without friction

**Together**: AI that builds the right thing, the right way, for the right reasons, following the right process.

### Example: Feature Development with All Four Types

**Scenario: Adding notification preferences to product**

**Domain Context (What):**
- User research: 68% of users report notification fatigue
- Product roadmap: Q1 2026 theme is "User Control & Transparency"
- Existing features: Notification center (shipped Q4 2025), email digests (in progress)

**Technical Context (How):**
- Design system: Use `ToggleSwitch` component for preferences
- Code pattern: Use `NotificationService` API for all notification logic
- Architecture: Preference state stored in user profile (database schema defined in ADR-023)

**Institutional Context (Why):**
- Brand guideline: "Respect user attention" (avoid dark patterns)
- Legal: GDPR requires explicit consent for marketing notifications
- Past learning: A/B test Q3 2025 showed users prefer granular controls over all-or-nothing

**Process Context (How We Work):**
- PRD template: Must include user research synthesis, success metrics (engagement, satisfaction)
- Approval workflow: PM → Design → Engineering → Product Lead
- Documentation: Engineering needs API spec, Design needs component usage guide
- Success metric: 30% of users customize preferences within 30 days (OKR: Improve user control)

**AI Output with All Four Types:**
```
AI generates:
- PRD referencing user research (Domain)
- Design using ToggleSwitch component (Technical)
- GDPR-compliant consent flow (Institutional)
- Follows approval workflow, includes required docs (Process)
```

**Result**: Feature that solves real user problem, implemented correctly, respects constraints, integrates into workflow.

---

## The 5 Artifact Libraries

### Library Overview

**Purpose:**
Each library contains ready-to-use artifacts that provide one or more Types of Context to AI.

**Format:**
All artifacts are templates—download, customize for your company context, deploy.

**Organization:**
- By artifact type (Skills, Instructions, Agents, Workflows, Templates)
- By use case (design, PM, engineering, research, operations)
- By context type (domain, technical, institutional, process)

### How Artifacts Map to Context Types

**Claude Skills** → Primarily **Process Context** (define HOW to approach tasks)
- Design Review Skill: Process for reviewing designs
- PRD Analysis Skill: Process for analyzing requirements
- Can also encode Technical Context (reference design system in skill steps)

**System Instructions** → Primarily **Institutional Context** (define WHO the AI is, company values)
- Brand Voice Instruction: Maintains company voice (Institutional)
- Can also encode Process Context (general workflow guidance)

**Agents** → All Four Context Types (Behavioral + Identity + Knowledge + Workflow)
- Domain: Agent accesses product data, user research
- Technical: Agent references design system, code standards
- Institutional: Agent follows brand guidelines, compliance rules
- Process: Agent follows approval workflows, documentation standards

**Workflow Templates** → Primarily **Process Context** (orchestration patterns)
- Sequential workflows: Define step-by-step processes
- Can also access Domain + Technical Context (workflows retrieve product/technical knowledge)

**Downloadable Templates** → Primarily **Process Context** (standardized formats)
- PRD Template: Defines required sections (Process)
- Can also encode Domain Context (template includes product structure)

---

### Library 1: Claude Skills

**What They Are:**
Reusable behavioral protocols packaged as Claude Skills (SKILL.md files).

**Context Types Provided:**
- **Primary**: Process Context (HOW to approach tasks)
- **Secondary**: Technical Context (can reference design system, code standards in steps)

**When to Use:**
- Repeatable tasks with clear process (design review, PRD analysis, research synthesis)
- Want to encode expert methodology (senior designer process → skill for team)
- Need team consistency (everyone uses same review criteria)

**Examples:**
- **Design Review Skill** (Process + Technical): Reviews designs following company process, references design system
- **PRD Analysis Skill** (Process + Domain): Analyzes PRDs following company checklist, references past PRDs
- **Research Synthesis Skill** (Process): Synthesizes user interviews following research methodology

**[Link to Claude Skills Companion →]**

---

### Library 2: System Instructions

**What They Are:**
Cross-platform identity definitions for AI assistants (ChatGPT, Claude, Gemini, etc.)

**Context Types Provided:**
- **Primary**: Institutional Context (WHO the AI is, company values, brand voice)
- **Secondary**: Process Context (general workflow guidance)

**When to Use:**
- Need consistent AI behavior across sessions
- Want cross-platform consistency (ChatGPT, Claude, Gemini use same identity)
- Have strong brand voice or company culture to maintain

**Examples:**
- **Brand Voice System Instruction** (Institutional): Maintains company voice, embodies brand values
- **PM Assistant System Instruction** (Institutional + Process): PM-specific persona, general PM workflow guidance
- **Design Assistant System Instruction** (Institutional + Technical): Design-specific persona, references design principles

**[Link to System Instructions Companion →]**

---

### Library 3: Agents

**What They Are:**
Persistent AI assistants with skills + tools + memory + orchestration logic.

**Context Types Provided:**
- **All Four Types**: Domain, Technical, Institutional, Process (agents access all context via MCP, RAG, skills)

**When to Use:**
- Recurring workflows that benefit from automation (weekly design review, customer feedback analysis)
- Tasks requiring tool use (API calls, file access, database queries)
- Need memory across sessions (agent remembers past interactions)

**Examples:**
- **Weekly Design Reviewer Agent** (All Four): Accesses design system (Technical), follows review process (Process), applies brand guidelines (Institutional), references product context (Domain)
- **Customer Feedback Analyzer Agent** (Domain + Process): Accesses customer data (Domain), follows analysis workflow (Process)
- **Design System Curator Agent** (Technical + Process): Monitors design system (Technical), follows curation workflow (Process)

**[Link to Agents Companion →]**

---

### Library 4: Workflow Templates

**What They Are:**
Agentic design patterns for orchestrating multi-step AI workflows.

**Context Types Provided:**
- **Primary**: Process Context (orchestration patterns, workflow logic)
- **Secondary**: Domain + Technical (workflows retrieve product/technical knowledge)

**When to Use:**
- Multi-step tasks requiring orchestration (research → synthesis → design → review)
- Tasks involving multiple AI calls (parallel processing, sequential refinement)
- Need to chain skills, tools, or agents together

**Examples:**
- **Research → Insight → Design** (Process + Domain): Sequential workflow accessing user research (Domain)
- **Design → Code → Deploy** (Process + Technical): Sequential workflow referencing design system, code standards (Technical)
- **Quality Gate Workflow** (Process + Technical + Institutional): Orchestrator workflow checking design system compliance (Technical), brand alignment (Institutional)

**[Link to Workflow Templates Companion →]**

---

### Library 5: Downloadable Templates

**What They Are:**
Ready-to-use documents, spreadsheets, and tools for common product team tasks.

**Context Types Provided:**
- **Primary**: Process Context (standardized formats, required sections)
- **Secondary**: Domain (templates encode product structure)

**When to Use:**
- Need starting point for document (PRD, design spec, research plan)
- Want consistent format across team (everyone uses same PRD template)
- Can benefit from AI-assisted completion (template + AI = faster creation)

**Examples:**
- **PRD Template** (Process + Domain): Defines required sections (Process), includes product structure (Domain)
- **Design Brief Template** (Process): Defines required sections for design projects
- **Accessibility Audit Template** (Technical + Process): Defines WCAG checklist (Technical), audit process (Process)

**[Link to Downloadable Templates Companion →]**

---

## Implementation Roadmap

### Phase 1: Foundation (Domain + Process Context)

**Goal**: Establish core context for 30-50% productivity boost

**What to Implement:**
- **Domain Context**: Upload 5-10 key PRDs, user research docs, product roadmap
- **Process Context**: Upload PRD template, design review checklist, approval workflows
- **Artifacts**: 2-3 Claude Skills, 2-3 Downloadable Templates

**Time Investment**: 6-10 hours

**Expected Outcome**:
- AI generates product-relevant outputs (references YOUR product, not generic)
- AI follows company processes (uses YOUR templates, not generic formats)
- 30-50% faster on repeatable tasks

**Success Metrics:**
- Output relevance (AI references actual product features)
- Format consistency (AI uses company templates)
- Time saved per task

---

### Phase 2: Standards (Add Technical Context)

**Goal**: Add implementation standards for 50-70% productivity boost

**What to Implement:**
- **Technical Context**: Design system docs, code standards, API documentation
- **Implementation**: Figma MCP or design system RAG, GitHub MCP for code patterns
- **Artifacts**: 1-2 Agents (Design System Curator, Code Review Agent)

**Time Investment**: 16-24 hours

**Expected Outcome**:
- AI generates implementations matching YOUR standards (design system, code patterns)
- AI validates compliance automatically (design system check, code review)
- 50-70% faster on implementation tasks

**Success Metrics:**
- Standards compliance (AI outputs match design system, code standards)
- Review time reduction (less manual checking needed)
- Consistency across team

---

### Phase 3: Institutional Memory (Add Institutional Context)

**Goal**: Add organizational constraints for 70-90% productivity boost

**What to Implement:**
- **Institutional Context**: Brand guidelines, legal docs, ADRs, post-mortems
- **Implementation**: RAG with brand/legal/past decisions knowledge base
- **Artifacts**: Advanced Agents (avoid past failures, enforce brand compliance)

**Time Investment**: 24-40 hours

**Expected Outcome**:
- AI respects organizational constraints (brand, legal, compliance)
- AI avoids repeating past failures (references post-mortems)
- 70-90% faster on end-to-end workflows

**Success Metrics:**
- Constraint compliance (AI follows brand guidelines, legal requirements)
- Mistake prevention (AI flags when suggestion violates past learnings)
- Cross-functional alignment

---

## Cross-References

### To Other Playbook Sections

**Enablement Guide:**
- Context Engineering Library defines the FOUR TYPES of context
- Enablement Guide defines the THREE PATTERNS for providing context (Behavioral, Identity, Informational)
- Use together: This library = WHAT context to provide; Enablement = HOW to provide it

**4 C's Framework (Operating Model):**
- **Context Domain**: This library IS the Context domain implementation
- **Craft Domain**: Skills and templates codify craft practices (use Technical + Process Context)
- **Coordination Domain**: Agents and workflows automate coordination (use all Four Types)
- **Capability Domain**: Maturity roadmap (Phase 1 → 2 → 3) maps to capability growth

**8 Universal Agentic Patterns:**
- **Insight Synthesis**: Requires Domain Context (user research, customer feedback)
- **Rapid Prototyping**: Requires Technical Context (design system, code standards)
- **Automated QA**: Requires Technical + Institutional Context (standards + compliance)
- **Living Docs**: Requires Process Context (documentation standards)
- **Proactive Detection**: Requires Institutional Context (past failures, compliance rules)
- **RAG**: Pattern for providing Domain, Technical, and Institutional Context
- **Multi-Agent Orchestration**: Requires Process Context (workflow orchestration)

**Role Playbooks:**
- **AI Product Manager**: Needs Domain + Process Context (product knowledge + PM workflows)
- **AI Designer**: Needs Technical + Institutional Context (design system + brand guidelines)
- **AI Ops Manager**: Needs Process + Institutional Context (workflows + compliance)
- **Forward Deployed Engineer**: Needs Technical + Domain Context (code standards + product knowledge)

---

## Bottom Line

### Key Takeaways

**1. Four Types of Context (Not Just One)**
- **Domain**: WHAT we're building (product features, user problems)
- **Technical**: HOW we build it (design system, code patterns)
- **Institutional**: WHY we make certain decisions (brand, legal, past learnings)
- **Process**: HOW we work together (workflows, approvals, communication)

**2. Start with Domain + Process (Fastest ROI)**
- Phase 1: Domain + Process → 30-50% faster
- Phase 2: Add Technical → 50-70% faster
- Phase 3: Add Institutional → 70-90% faster

**3. Five Artifact Libraries (Ready to Use)**
- **Claude Skills**: Process + Technical Context
- **System Instructions**: Institutional Context
- **Agents**: All Four Context Types
- **Workflow Templates**: Process + Domain Context
- **Downloadable Templates**: Process Context

**4. Progressive Implementation (Start Simple, Scale Up)**
- Don't try to provide all context at once
- Start with highest-ROI context (Domain + Process)
- Add Technical and Institutional as maturity grows

**5. Use with Enablement Guide**
- Context Engineering Library = WHAT context (Four Types)
- Enablement Guide = HOW to provide context (Three Patterns)
- Together = Complete implementation strategy

---

### Next Steps

**Week 1 (Domain + Process Context):**
1. Upload 5-10 key PRDs and product docs to Claude Projects
2. Upload PRD template and design review checklist
3. Download 2-3 Claude Skills from library
4. Test on real work, measure time savings

**Week 2-4 (Add Technical Context):**
1. Upload design system docs or implement Figma MCP
2. Add code standards documentation
3. Deploy Design System Curator Agent
4. Measure standards compliance improvement

**Month 2-3 (Add Institutional Context):**
1. Upload brand guidelines, legal docs, past learnings
2. Implement RAG with institutional knowledge base
3. Deploy agents that enforce brand/legal compliance
4. Calculate full ROI across all Four Types

---

**Ready to start? Begin with Domain + Process Context (Phase 1) for immediate productivity boost, then add Technical (Phase 2) and Institutional (Phase 3) as your context engineering maturity grows.**
