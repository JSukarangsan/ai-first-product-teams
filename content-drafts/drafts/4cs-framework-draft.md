# The 4 C's Framework: Four Interrelated Domains of AI Adoption

**Purpose**: Establish a holistic model for AI adoption in product teams that addresses the interconnected nature of context, craft, coordination, and capability development.

**The Core Insight**: AI adoption is not like buying software. While AI is powerful technology, successful integration requires human and cultural consideration as much as it requires understanding of a company's data and systems. Product teams that treat AI as purely a technology problem struggle with scattered context, inconsistent practices, manual handoffs, and unclear role evolution.

This framework organizes AI-enhanced product development around four interrelated domains. You can address each domain independently, but the most powerful transformation happens when you evolve all four together.

---

## The Four Domains

### Context: How Information Flows

**What it is**: The accessibility and organization of your team's knowledge—research insights, design systems, code patterns, product decisions, customer data.

**Why it matters**: AI's impact depends on the context it can access. Scattered, unorganized information limits AI to generic outputs. Centralized, structured, AI-accessible context enables sophisticated, organization-specific work.

**The challenge**: Your strongest assets exist but aren't "AI-ready"—design systems live in Figma, research in Notion, code patterns in GitHub, decisions in Google Docs. AI agents can't leverage what they can't access or understand.

**What success looks like**:
- Design system documentation accessible via Claude Projects or MCP servers
- Research repositories structured for AI consumption, not just human reading
- Code patterns documented with context about when/why to use them
- Product decisions preserved with rationale, not just outcomes
- Customer insights organized by theme, use case, and product area

**Real example: Notion's template generation**
- **Context challenge**: Template patterns, component library, brand guidelines scattered across tools
- **Solution**: Centralized in Claude Projects with structured relationships (which patterns → which use cases → which components)
- **Result**: AI agent generates on-brand templates because it has access to organizational context, not just generic knowledge
- **Impact**: 85% faster template creation, $26K/month designer time savings

---

### Craft: How Work Gets Done

**What it is**: The tools and practical AI techniques that drive excellence—prompting, reviewing, chaining, workflow design. The codified best practices that make AI-assisted work consistently high-quality.

**Why it matters**: Individual expertise doesn't scale. Teams with strong craft have documented, reusable techniques that work across people and evolve as tools advance. Teams without craft see inconsistent quality and rebuild approaches for every task.

**The challenge**: Each team member develops their own AI workflow. What works for your best practitioners stays tacit knowledge. Tools evolve faster than documentation captures. No shared language for "good" AI-assisted work.

**What success looks like**:
- Reusable prompting templates for common tasks (PRD generation, design review, code analysis)
- Clear review protocols for evaluating AI output quality
- Documented chaining strategies for complex multi-step workflows
- Tool selection criteria (which tools for which tasks, when to compose vs single-purpose)
- Rapid adaptation mechanisms as AI capabilities expand

**Real example: Linear's issue triage craft**
- **Craft challenge**: Each engineer had their own approach to using AI for issue classification
- **Solution**: Standardized prompting template (analyze context + related work + priority signals), defined review protocol (verify classification, accept 85% of recommendations), documented chaining strategy (categorization → priority + assignment)
- **Result**: Consistent quality across team, new engineers productive immediately
- **Impact**: 10 hours/week coordination time saved, 95% issue classification accuracy

---

### Coordination: How Teams Align

**What it is**: The processes that turn specialized work into team progress—cross-team handoffs, decision workflows, status updates, approval processes. The orchestration layer that connects individual work into collective output.

**Why it matters**: Even brilliant individual work loses value if handoffs are slow, context gets lost in translation, or decisions require excessive back-and-forth. Coordination overhead is the invisible tax on velocity.

**The challenge**: Handoffs remain manual (design → engineering waits days), context doesn't travel with work (decisions made in one tool require re-communication in another), status tracking needs human intervention (constant "what's the status?" questions).

**What success looks like**:
- Automated handoffs that preserve context (design intent flows to engineering implementation)
- Decision workflows with clear escalation rules (AI handles routine approvals, humans focus on strategic choices)
- Status visibility without manual updates (progress tracked automatically from work artifacts)
- Cross-functional alignment that scales (product, design, engineering synchronized without constant meetings)

**Real example: Superhuman's design-to-code handoff**
- **Coordination challenge**: Designer completes Figma mockup → exports → Slack to eng → eng imports → questions about spacing/colors → 2-3 day cycle
- **Solution**: MCP server connects Figma to Claude Project with component library context. AI extracts design tokens, generates component code following established patterns, preserves design rationale in code comments
- **Result**: Design-to-engineering handoff automated, 3-day cycle → same-day cycle
- **Impact**: 67% reduction in design-eng clarification overhead, designers iterate faster knowing eng won't be blocked

---

### Capability: How Roles and Teams Grow

**What it is**: The evolution of roles, responsibilities, and career paths to fully leverage AI. How job descriptions, skill development, and growth ladders reflect "AI as teammate" rather than "AI as optional tool."

**Why it matters**: When roles don't evolve, teams use AI tactically (faster task completion) but miss strategic leverage (new capabilities unlocked). Capability development determines whether AI elevates your team or just makes them incrementally faster.

**The challenge**: Job descriptions don't reflect AI-enhanced responsibilities. Career progression unclear when AI handles tasks that used to define seniority. Skills development focuses on tools, not strategic AI leverage. Role boundaries blurring without intentional design.

**What success looks like**:
- Roles redefined around AI leverage (Designer = visual design + design system agent orchestration)
- New skill paths formalized (prompt engineering, context curation, AI output review as career-advancing skills)
- Growth ladders updated (Senior IC = can architect multi-agent workflows, not just work faster)
- Role evolution embraced (designer-engineer hybrid roles enabled by AI assistance)
- "AI as teammate" embedded in culture, not just process

**Real example: Vercel's AI-enhanced engineering roles**
- **Capability challenge**: Traditional eng role (write code, review PRs, ship features) didn't reflect AI opportunities
- **Solution**: Redefined Senior Engineer expectations—design agent workflows, curate code context for AI, review AI-generated code, build MCP servers, architect multi-agent systems
- **Result**: Engineers feel elevated (AI handles boilerplate, they focus on architecture), clear skill path (learn prompt engineering → AI output review → agent orchestration → MCP development)
- **Impact**: 3x feature velocity, higher engineer satisfaction (43% more time on "interesting problems" vs "boilerplate")

---

## How the Domains Interrelate

### You Can Address Each Domain Independently...

**Context alone**: Centralizing design system documentation improves individual work quality even without coordination automation or role changes.

**Craft alone**: Standardizing prompting templates increases consistency even if context remains scattered and roles unchanged.

**Coordination alone**: Automating design-to-eng handoff improves velocity even if broader context engineering isn't complete.

**Capability alone**: Updating job descriptions to include AI skills clarifies expectations even if workflows remain manual.

### ...But Holistic Transformation Is More Powerful

**Context + Craft**:
- **The synergy**: Rich context enables sophisticated craft techniques. Codified craft makes context more valuable.
- **Example**: Prompting for design system compliance only works if design system documentation is AI-accessible (context) AND you have proven prompt templates (craft).

**Craft + Coordination**:
- **The synergy**: Standardized craft makes coordination automatable. Coordination workflows amplify craft techniques.
- **Example**: Automated design-to-code handoff requires codified translation patterns (craft) to ensure consistent, high-quality handoffs (coordination).

**Coordination + Capability**:
- **The synergy**: New coordination models require new skills. Capability development makes advanced coordination possible.
- **Example**: AI-driven handoffs mean engineers need "AI output review" skills and designers need "context curation for agents" skills (capability) to make automated coordination work reliably.

**Context + Capability**:
- **The synergy**: Context curation becomes a core skill. Strong context enables individuals to accomplish work previously requiring multiple specialists.
- **Example**: PM with access to research context + design system context + codebase context can prototype features solo (capability) because all necessary knowledge is AI-accessible (context).

### The Webflow Pattern: All Four Together

**Context**: Design system centralized in Claude Projects, component library documented with usage patterns, code examples structured for AI consumption

**Craft**: Prompting patterns for style generation documented and shared, review protocols for AI-generated components established, chaining strategies for complex layouts codified

**Coordination**: Design-to-code handoff automated via MCP-connected Figma, design tokens extracted and applied automatically, context preserved through handoff

**Capability**: Designers learned prompt engineering and context curation, engineers learned AI output review and agent orchestration, roles evolved to leverage new workflows

**Result**: 40% faster design-to-code cycle, 60% reduction in design-eng clarification overhead, higher quality output (fewer visual bugs in production)

**Why it worked**: Webflow evolved all four domains together. Strong context enabled sophisticated craft, which made coordination automation reliable, which unlocked new capability in both designers and engineers. None of these domains would have delivered the same impact in isolation.

---

## Assessing Your Current State

Use these questions to evaluate maturity in each domain:

### Context Maturity

**Level 1 - Scattered**: Knowledge exists but lives in individual heads and disconnected tools. AI can only work from generic knowledge.

**Level 2 - Centralized**: Key assets (design systems, research, code patterns) documented but not structured for AI consumption.

**Level 3 - AI-Accessible**: Context organized in Claude Projects or MCP-accessible locations, structured with relationships and metadata.

**Level 4 - Dynamic**: Context updates automatically as product evolves, AI agents always working from current state.

**Assessment questions**:
- Where does valuable context currently live? Is it accessible to AI agents?
- How much time do team members spend reconstructing context for new tasks?
- Can AI agents access your design system? Research insights? Code patterns? Product decisions?

### Craft Maturity

**Level 1 - Individual**: Each person has their own AI workflow that works for them but doesn't scale.

**Level 2 - Documented**: Best practices captured but not actively maintained or enforced.

**Level 3 - Standardized**: Reusable templates, review protocols, and workflow patterns used team-wide.

**Level 4 - Evolving**: Rapid adaptation mechanisms capture new techniques as AI capabilities advance.

**Assessment questions**:
- Do you have reusable prompting templates for common tasks?
- How consistent is AI-assisted work quality across team members?
- How quickly do new tool capabilities get adopted team-wide?

### Coordination Maturity

**Level 1 - Manual**: All handoffs require human communication and context reconstruction.

**Level 2 - Partially Automated**: Some status updates or simple handoffs automated, most remain manual.

**Level 3 - Workflow-Driven**: Key handoffs automated with context preservation, humans focus on exceptions.

**Level 4 - Orchestrated**: Multi-step workflows span tools and teams, coordination overhead minimal.

**Assessment questions**:
- What's your slowest cross-team handoff? How much latency does it add?
- Where does context get lost in translation between teams?
- How much time is spent on status updates vs actual work?

### Capability Maturity

**Level 1 - Tool Users**: AI treated as optional productivity tool, roles unchanged.

**Level 2 - Skill Aware**: Team knows AI skills matter but not formalized in role expectations.

**Level 3 - Role Integrated**: Job descriptions include AI responsibilities, skill paths defined.

**Level 4 - Culturally Embedded**: "AI as teammate" is how work gets done, roles designed around AI leverage.

**Assessment questions**:
- Do job descriptions reflect AI-enhanced responsibilities?
- Are there clear skill paths for AI expertise (prompt engineering, agent orchestration)?
- How do growth ladders reward AI leverage vs traditional task execution?

---

## Evolution Paths: Where to Start

### Path 1: Context-First (Best for teams with strong existing assets)

**Start here if**: You have valuable design systems, research repositories, or code documentation that isn't currently AI-accessible.

**First steps**:
1. Audit context assets - identify highest-value knowledge
2. Centralize in Claude Projects or design MCP server architecture
3. Structure with relationships and metadata
4. Validate with craft techniques (can you now prompt effectively against this context?)

**Quick win**: Centralize design system documentation → enable AI-powered design system compliance checking

**Expands to**: Context accessibility enables craft sophistication → automated coordination → capability development

### Path 2: Craft-First (Best for teams with strong individual practitioners)

**Start here if**: You have team members already using AI effectively but techniques aren't standardized.

**First steps**:
1. Capture best practices from strongest practitioners
2. Create reusable prompting templates for common tasks
3. Define review protocols for AI output quality
4. Document tool selection criteria

**Quick win**: Standardize PRD generation prompts → consistent quality across all PMs

**Expands to**: Codified craft reveals context gaps → enables coordination automation → clarifies capability needs

### Path 3: Coordination-First (Best for teams with clear handoff bottlenecks)

**Start here if**: You have obvious friction points in cross-team workflows (design→eng, product→design, etc.).

**First steps**:
1. Map slowest handoffs and quantify latency
2. Identify context that needs to travel with work
3. Prototype automation for highest-friction handoff
4. Validate with real work, iterate

**Quick win**: Automate design-to-code handoff for one component type → prove ROI

**Expands to**: Coordination automation reveals context requirements → demands craft sophistication → drives capability evolution

### Path 4: Capability-First (Best for teams planning organizational transformation)

**Start here if**: You're redesigning org structure or planning significant role evolution.

**First steps**:
1. Define AI-integrated role responsibilities
2. Identify new skill paths (prompt engineering, agent orchestration)
3. Update growth ladders to reward AI leverage
4. Communicate capability vision team-wide

**Quick win**: Update Senior Designer job description to include "design system agent orchestration"

**Expands to**: Capability expectations drive coordination needs → require craft development → demand context accessibility

### The Holistic Path (Most Powerful)

**Approach**: Make progress across all four domains in parallel, recognizing interdependencies.

**Rhythm**:
- **Week 1-2**: Assess current state across all domains, identify biggest gaps
- **Week 3-4**: Quick wins in 2-3 domains (prove momentum)
- **Week 5-8**: Deeper work on interdependencies (how context enables craft, how craft enables coordination, etc.)
- **Week 9-12**: Integrate across all four, measure holistic impact

**Example quarterly roadmap**:
- **Context**: Centralize design system (weeks 1-4) + research repository (weeks 5-8)
- **Craft**: Standardize prompting templates (weeks 1-2) + review protocols (weeks 3-6) + chaining strategies (weeks 7-12)
- **Coordination**: Prototype design-to-code handoff (weeks 3-6) + roll out team-wide (weeks 7-12)
- **Capability**: Define AI-integrated roles (weeks 1-4) + communicate vision (weeks 5-8) + update growth ladders (weeks 9-12)

**Why this works**: Progress in each domain unblocks progress in others. Context accessibility enables craft sophistication, which makes coordination automation reliable, which clarifies capability requirements.

---

## Common Pitfalls

### Pitfall 1: Single-Domain Obsession

**What it looks like**: "We'll solve AI adoption by centralizing all our documentation" or "We just need better prompting templates"

**Why it fails**: One domain in isolation delivers limited value. Context without craft means knowledge exists but isn't leveraged. Craft without coordination means individual work quality improves but team velocity doesn't.

**Fix**: Even if starting with one domain, have a plan for how you'll expand to others. Context work should anticipate craft needs. Craft development should consider coordination implications.

### Pitfall 2: Tool-Driven vs Outcome-Driven

**What it looks like**: "We're adopting Claude Projects" (tool) vs "We're making our design system AI-accessible" (outcome)

**Why it fails**: Tools are means to ends. Claude Projects is one way to solve context accessibility, not the goal itself.

**Fix**: Define outcomes in each domain first (context: design system accessible, craft: consistent PRD quality, coordination: same-day design-to-code handoff, capability: designers can orchestrate agents). Then choose tools.

### Pitfall 3: "AI Replaces Humans" Framing

**What it looks like**: Capability evolution focused on elimination ("AI will do what designers used to do") vs elevation ("designers will orchestrate AI to do more sophisticated work")

**Why it fails**: Replacement framing kills adoption. Elevation framing drives engagement.

**Fix**: Frame capability evolution as expanding scope, not reducing headcount. Show how AI amplifies expertise rather than replacing it.

### Pitfall 4: Assuming Sequential Dependencies

**What it looks like**: "We need perfect context before we can work on craft" or "We can't update roles until coordination is automated"

**Why it fails**: Domains interrelate but don't strictly depend on each other. Waiting for perfection in one domain blocks progress in others.

**Fix**: Make parallel progress. Imperfect context still enables better craft. Manual coordination while building capability creates demand for automation.

---

## Integration with Product Process

### In Planning

**Use the 4 C's to evaluate initiatives**:
- Does this improve context accessibility? Enable better craft? Automate coordination? Develop capability?
- Which domains does this initiative advance? Is it single-domain or multi-domain?
- Are we balanced across all four domains or overindexing on one?

**Example**: "Build design-to-code automation"
- **Context**: Requires design system documentation AI-accessible
- **Craft**: Needs prompting patterns for style translation
- **Coordination**: Directly automates handoff
- **Capability**: Engineers learn AI output review, designers learn context curation
- **Assessment**: Multi-domain initiative, worth prioritizing

### In Execution

**Track domain balance**:
- Are you making progress across all four or stuck in one?
- Which domain is lagging and creating bottlenecks?
- What interdependencies are you discovering?

**Adjust as needed**:
- If coordination automation isn't working, check context (is necessary knowledge accessible?) and craft (are techniques standardized?)
- If capability development stalls, check if coordination and craft changes create demand
- If context work feels slow, validate with craft techniques (can you effectively prompt against this context?)

### In Retrospectives

**Assess domain maturity**:
- Where are you on the maturity scale for each domain?
- What moved you up a level? What blocked progress?
- Which domains are most mature? Which need attention?

**Plan next phase**:
- Which domain advances would unlock the most value?
- Where are interdependencies creating opportunities (context + craft, craft + coordination, etc.)?
- What's the right balance for next quarter?

---

## See Also

- **[Tooling & Agent Architecture](#)** - The 3-layer technical model that supports these domains
- **[8 Universal Agentic Patterns](#)** - Strategic patterns that span all four domains
- **[AI Product Manager Playbook](#)** - Tactical application of this framework for PMs
- **[AI Designer Playbook](#)** - Tactical application of this framework for designers
- **[How to Build Coordination Workflows](#)** - Implementation guide for Coordination domain
- **[Context Engineering Guide](#)** - Implementation guide for Context domain

---

**Bottom Line**: AI adoption is not a single-domain problem. Context, Craft, Coordination, and Capability interrelate. You can address each independently, but the most powerful transformation happens when you evolve all four together. Start where you have the most pain or the strongest assets, then expand to other domains as you discover interdependencies.
