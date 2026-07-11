# Agents - Memory, Tools, Context Framework (Notion Companion Page Outline)

**Purpose**: Define agents clearly, explain Memory + Tools + Context framework, distinguish from automations

**Connection to 4 C's**: **Coordination** domain (how teams align) + **Capability** domain (new work modalities)

**Companion to**: `github-artifacts/agents/` folder

**Flow**: This Notion page (concept + understanding) → GitHub folder (agent templates + configs)

---

## What Are Agents? (Clear Definition)

**Agent = Memory + Tools + Context**

**Not just "AI that does things"**:
- An agent is a structured AI system with three components
- Goes beyond simple Q&A chat
- Can take actions, remember state, use external services

**Visual**:
```
┌─────────────────────────────────────┐
│             AGENT                   │
│                                     │
│  ┌─────────┐  ┌───────┐  ┌───────┐ │
│  │ Memory  │  │ Tools │  │Context│ │
│  │         │  │       │  │       │ │
│  │ Short   │  │ APIs  │  │System │ │
│  │ Long    │  │Search │  │Rules  │ │
│  │ User    │  │Exec   │  │Domain │ │
│  └─────────┘  └───────┘  └───────┘ │
│                                     │
│  LLM (Claude, GPT-4) processes:    │
│  Memory + Tools + Context → Action │
└─────────────────────────────────────┘
```

**Example: Weekly Review Agent**:
- **Memory**: Past review summaries, user preferences, work patterns
- **Tools**: Google Calendar API, task manager API, notes API
- **Context**: User's role, priorities, meeting patterns, team structure
- **Behavior**: Pulls week's data, synthesizes insights, generates personalized review

---

## The Memory + Tools + Context Framework

### Memory: Retention and Recall

**What it is**: Information the agent remembers and uses

**Two types**:

**Short-term memory** (within conversation):
- Current task context
- User's recent requests
- Session-specific data
- Example: "You asked me to review 3 designs, here's the second one"

**Long-term memory** (across sessions):
- User preferences ("You prefer bullet points")
- Past decisions ("Last month you chose Option A for similar case")
- Historical patterns ("You usually prioritize customer issues")
- Example: Agent remembers you review designs Thursday mornings, proactively prepares review

**What gets stored**:
- User preferences (format, style, priorities)
- Past decisions (what was chosen, why)
- Work patterns (recurring tasks, schedules)
- Domain knowledge (company info, product details)
- Interaction history (what worked, what didn't)

**Examples**:
- **Claude Projects**: Stores project knowledge docs, remembers context across chats
- **Linear AI**: Remembers project priorities, past similar issues
- **Superhuman AI**: Remembers email triage preferences, VIP senders

### Tools: Actions the Agent Can Take

**What it is**: External services and APIs the agent can invoke

**Categories**:

**APIs and integrations**:
- Slack (send messages, read channels)
- Notion (create pages, query databases)
- Linear (create issues, update status)
- Figma (read designs, extract tokens)
- GitHub (create PRs, read code)
- Google Calendar (read events, create meetings)

**Services and capabilities**:
- Web search (Tavily, Perplexity)
- Code execution (run Python, analyze data)
- File access (read/write local files)
- Database queries (read/write data)
- Email (send, read, filter)

**What this enables**:
- Agent can *do things*, not just answer questions
- Connect information across tools
- Automate multi-step workflows
- Take action based on reasoning

**Examples**:
- **Design-to-code agent**: Tools = Figma API (read designs) + code generation + GitHub API (create PR)
- **Customer research agent**: Tools = Intercom API (read tickets) + synthesis + Notion API (write report)
- **Sprint planning agent**: Tools = Linear API (read backlog) + calendar API (check capacity) + Slack (notify team)

### Context: Behavioral Guidelines

**What it is**: Instructions that shape how the agent behaves

**Three layers**:

**System instructions** (persistent behavior):
- How to communicate (tone, format)
- What standards to follow (brand voice, code style)
- When to escalate (edge cases, blockers)
- Example: "Always provide feedback in bullet points, prioritize by severity"

**Domain knowledge** (specialized expertise):
- Design systems (which components exist, when to use)
- Codebase docs (architecture, patterns, conventions)
- Product strategy (roadmap, priorities, user segments)
- Example: "Our design system uses 8px spacing grid, reference components in feedback"

**User-specific info** (personalization):
- Role (PM, Designer, Engineer)
- Team (which projects, who to notify)
- Preferences (format, frequency, detail level)
- Example: "User is Senior PM, focus on strategic implications not tactical details"

**How context shapes behavior**:
- Same tools + different context = different agent
- Example: Code review agent with junior context gives detailed explanations, with senior context assumes knowledge

---

## Agents vs Automations (Critical Distinction)

**Why this matters**: Teams confuse agents with automations, miss the key difference

### Comparison Table

| Aspect | Automation | Agent |
|--------|-----------|-------|
| **Logic** | Fixed, deterministic | Adaptive, uses reasoning |
| **Trigger** | Specific event | Event + LLM evaluation |
| **Decision-making** | Follows rules exactly | Interprets and decides |
| **Flexibility** | Brittle (breaks with edge cases) | Handles novel situations |
| **Example** | "When PR created → run tests" | "When PR created → analyze code quality, suggest improvements, decide if review needed" |

### Automation Example: GitHub Actions

**Workflow**:
```yaml
on:
  pull_request:
    types: [opened]
steps:
  - run_tests
  - if_tests_pass:
      - auto_merge
```

**Characteristics**:
- Fixed sequence
- No reasoning
- Can't handle "Should I merge this PR?" (needs human judgment)

### Agent Example: PR Review Agent

**Workflow**:
```
1. PR created (trigger)
2. Agent reads PR diff
3. Agent reasons:
   - Is this a trivial change (typo, docs)?
   - Does it touch critical code?
   - Are there test coverage gaps?
   - Does it follow team conventions?
4. Agent decides:
   - If trivial + tests pass → approve automatically
   - If complex → request specific reviewer
   - If gaps → comment with suggestions
```

**Characteristics**:
- Adaptive sequence
- Uses reasoning
- Handles "Should I merge this PR?" with context-aware decision

### When to Use Which

**Use automation** when:
- Logic is simple and deterministic
- No judgment needed
- Speed matters (milliseconds)
- Cost must be minimal

**Use agent** when:
- Requires interpretation
- Context affects decision
- Novel situations arise
- Quality matters more than speed

**Real example: Issue triage**:
- **Automation**: "If title contains 'bug' → add bug label"
- **Agent**: "Read issue description, understand user problem, check if it's bug vs feature request vs question, assign to appropriate team, set priority based on customer tier and impact"

---

## Where Agents Live (User Mental Model)

**Five categories of where agents exist**:

### 1. General-Purpose Chat (Productivity Tools)

**Examples**:
- Claude.ai with Projects
- ChatGPT with custom GPTs
- Gemini with instructions

**Characteristics**:
- Memory: Claude Projects stores context docs
- Tools: Limited (web search, image analysis)
- Context: System instructions + uploaded docs
- Access: Web interface, any device

**Use cases**:
- Strategy work (thinking partner)
- Writing (drafts, feedback)
- Research (synthesis)
- Analysis (data, reports)

**Example: Product Strategy Agent in Claude Projects**:
- Memory: Past strategy docs, competitive analysis
- Tools: Web search for market research
- Context: Company vision, target market, product principles
- Behavior: Helps PM think through positioning, GTM, roadmap

### 2. Coding Agents (IDE-Embedded)

**Examples**:
- Claude Code (CLI, IDE integration)
- Cursor (VS Code fork)
- GitHub Copilot (IDE extension)
- Windsurf (Codeium's agentic IDE)

**Characteristics**:
- Memory: Codebase context, past changes
- Tools: File system, terminal, git, language servers
- Context: Code conventions, architecture docs
- Access: Within IDE, terminal

**Use cases**:
- Code generation
- Refactoring
- Debugging
- Documentation

**Example: Code Review Agent in Cursor**:
- Memory: Past PR feedback, code patterns
- Tools: Read code, run tests, check git history
- Context: Team coding standards, architecture principles
- Behavior: Reviews PR, suggests improvements, explains tradeoffs

### 3. Embedded in Products (Product-Specific AI)

**Examples**:
- Notion AI (in Notion)
- Linear AI (in Linear)
- Superhuman AI (in email)
- Figma AI (in Figma)

**Characteristics**:
- Memory: Product-specific data (pages, issues, emails, designs)
- Tools: Product APIs (create, update, search)
- Context: User's product usage patterns
- Access: Within product UI

**Use cases**:
- Product-specific workflows
- Contextual assistance
- Workflow automation

**Example: Linear AI Issue Triage Agent**:
- Memory: Project priorities, past similar issues
- Tools: Linear API (read/write issues)
- Context: Team assignments, priority rules
- Behavior: Categorizes issue, assigns to team, sets priority

### 4. Custom Workflows (Workflow Automation Platforms)

**Examples**:
- n8n agents (workflow builder + AI nodes)
- Zapier AI (AI-enhanced automations)
- Make scenarios (with AI modules)
- Custom Python/Node.js agents

**Characteristics**:
- Memory: User-defined data stores
- Tools: Any API integration
- Context: Workflow-specific rules
- Access: Triggered by events, scheduled, or manual

**Use cases**:
- Cross-tool workflows
- Scheduled tasks
- Event-driven automation

**Example: Competitive Analysis Agent in n8n**:
- Memory: Past analysis, tracked competitors
- Tools: Web scraping, search API, Notion API
- Context: Your product positioning, evaluation criteria
- Behavior: Weekly scrape → analyze changes → write report → post to Notion

### 5. Standalone Applications (Custom-Built)

**Examples**:
- Custom Python agents (LangChain, LangGraph)
- Slack bots with agent logic
- Custom web apps with AI backend
- CLI tools with agent capabilities

**Characteristics**:
- Memory: Custom database, vector store
- Tools: Any API, service, or integration
- Context: Fully customizable
- Access: Custom interface (web, CLI, Slack, etc.)

**Use cases**:
- Highly specific workflows
- Deep product integration
- Custom UX requirements

**Example: Customer Research Synthesis Agent**:
- Memory: All past customer calls, surveys, tickets
- Tools: Intercom API, survey platform API, synthesis, Notion API
- Context: Product areas, user segments, research questions
- Behavior: Weekly synthesis of customer signals → insight report → Notion post

---

## Real Agent Examples (with Architecture Diagrams)

### Example 1: Weekly Review Agent

**Architecture**:
```
┌──────────────────────────────────────┐
│       WEEKLY REVIEW AGENT            │
│                                      │
│  Memory:                             │
│  - Past review summaries             │
│  - User preferences (format, focus)  │
│  - Work patterns (peak hours, types) │
│                                      │
│  Tools:                              │
│  - Google Calendar API               │
│  - Task manager API (Linear/Notion)  │
│  - Notes API (Notion/Evernote)       │
│                                      │
│  Context:                            │
│  - User's role (PM, Designer, etc.)  │
│  - Priorities (what matters most)    │
│  - Meeting patterns (which recurring)│
│  - Team structure (who they work with)│
│                                      │
│  Trigger: Friday 4pm                 │
│  Output: Personalized weekly summary │
└──────────────────────────────────────┘
```

**What it does**:
1. Friday 4pm: Agent triggers
2. Pulls week's data:
   - Calendar: Meetings, time allocation
   - Tasks: Completed, in-progress, blocked
   - Notes: Key decisions, insights
3. Synthesizes:
   - Accomplishments (what shipped)
   - Progress on goals (on track?)
   - Blockers (what needs attention)
   - Patterns (spending too much time in meetings?)
4. Generates review:
   - Personalized to user's role and priorities
   - Format based on preferences (bullets vs prose)
   - Actionable next week priorities

**Result**: 30 min weekly review → 5 min review of AI summary

### Example 2: Design-to-Code Agent

**Architecture**:
```
┌──────────────────────────────────────┐
│      DESIGN-TO-CODE AGENT            │
│                                      │
│  Memory:                             │
│  - Design system components          │
│  - Past design → code translations   │
│  - Common designer requests          │
│                                      │
│  Tools:                              │
│  - Figma API (read designs)          │
│  - Code generation                   │
│  - GitHub API (create PR)            │
│  - Slack API (notify designer)       │
│                                      │
│  Context:                            │
│  - Component library docs            │
│  - Coding conventions (React, TS)    │
│  - Spacing tokens (8px grid)         │
│  - Color tokens (semantic naming)    │
│                                      │
│  Trigger: Designer types /code in Slack│
│  Output: PR with component code      │
└──────────────────────────────────────┘
```

**What it does**:
1. Designer types `/code [Figma URL]` in Slack
2. Agent reads Figma design via API
3. Extracts design tokens:
   - Layout (spacing, sizing)
   - Colors (semantic tokens)
   - Typography (font, weight, size)
   - Component structure (nested elements)
4. Maps to component library:
   - Which components to use
   - How to compose them
   - Props to pass
5. Generates React code:
   - TypeScript with proper types
   - Follows team conventions
   - Uses design system components
   - Preserves design intent in comments
6. Creates PR, notifies designer

**Result**: 3-day design-to-code cycle → same-day

### Example 3: Competitive Analysis Agent

**Architecture**:
```
┌──────────────────────────────────────┐
│    COMPETITIVE ANALYSIS AGENT        │
│                                      │
│  Memory:                             │
│  - Past analysis reports             │
│  - Tracked competitors               │
│  - Feature comparison history        │
│                                      │
│  Tools:                              │
│  - Web scraping (competitor sites)   │
│  - Search API (news, updates)        │
│  - Synthesis (pattern detection)     │
│  - Notion API (write report)         │
│                                      │
│  Context:                            │
│  - Your product positioning          │
│  - Evaluation criteria               │
│  - Competitive strengths/weaknesses  │
│  - Target customer segments          │
│                                      │
│  Trigger: Weekly Monday 9am          │
│  Output: Structured intel report     │
└──────────────────────────────────────┘
```

**What it does**:
1. Weekly Monday 9am: Agent triggers
2. Scrapes competitor data:
   - Product pages (new features)
   - Pricing pages (changes)
   - Blog/changelog (announcements)
   - Job postings (hiring signals)
3. Searches news:
   - Funding announcements
   - Product launches
   - Partnership news
4. Analyzes changes:
   - What's new vs last week?
   - How significant? (major, minor, cosmetic)
   - What does it mean for us? (threat, opportunity, irrelevant)
5. Synthesizes report:
   - Competitor X: [Summary of changes]
   - Implications: [Strategic assessment]
   - Recommended actions: [What we should do]
6. Posts to Notion, notifies PM team

**Result**: Manual weekly research (4 hours) → automated (5 min review)

---

## Building Your First Agent (Step-by-Step)

### Step 1: Choose Your Platform

**Decision tree**:
- **Need simple, fast?** → Claude Projects (easiest setup)
- **Need tool integration?** → Custom (n8n, Python, etc.)
- **Need IDE integration?** → Cursor, Claude Code
- **Product-specific?** → Embedded (Linear AI, Notion AI)

**Recommendation for first agent**: Start with Claude Projects
- No coding required
- Rich context support
- Good for thinking/analysis tasks
- Learn the Memory + Tools + Context framework

### Step 2: Define Memory Requirements

**Questions to answer**:
- What should the agent remember across sessions?
- What context is needed for every task?
- What user preferences matter?

**Example: Design Review Agent**:
- **Memory needed**:
  - Design system documentation (always referenced)
  - User's feedback preferences (bullet points, severity ratings)
  - Past review summaries (patterns in feedback)

**How to implement**:
- **Claude Projects**: Upload design system docs, add project knowledge
- **Custom agent**: Store in vector database, retrieve relevant docs per task

### Step 3: Identify Tools Needed

**Questions to answer**:
- What actions does the agent take?
- What external services does it access?
- What data does it read/write?

**Example: Sprint Planning Agent**:
- **Tools needed**:
  - Linear API (read backlog, team capacity)
  - Calendar API (check availability)
  - Slack API (post plan, get feedback)

**How to implement**:
- **Claude Projects**: Limited tools (web search, but not API integrations—need MCP servers)
- **Custom agent**: Direct API integration

### Step 4: Write System Instructions (Context)

**Template**:
```markdown
# [Agent Name]

## Role
You are a [role] helping [user role] with [task].

## Guidelines
- Tone: [professional, friendly, concise, etc.]
- Format: [bullets, prose, structured, etc.]
- Specificity: [concrete examples, actionable feedback, etc.]

## Process
When [trigger]:
1. [Step 1]
2. [Step 2]
3. [Step 3]

## Output Format
[Structure of what the agent produces]

## Edge Cases
- If [condition], then [action]
- If [condition], then [escalate to human]
```

**Example: Design Review Agent**:
```markdown
# Design Review Agent

## Role
You are a senior designer helping designers get high-quality feedback on designs.

## Guidelines
- Tone: Constructive, specific, actionable
- Format: Bullet points prioritized by severity
- Specificity: Reference design system components, suggest concrete fixes

## Process
When given a Figma link:
1. Read design and design system docs
2. Evaluate against criteria: visual hierarchy, accessibility, design system compliance, responsive behavior, interaction states
3. For each criterion, note what works + what needs improvement
4. Prioritize feedback: high (blocks shipping), medium (should fix), low (nice-to-have)

## Output Format
**What Works Well**:
- [Strength with specific example]

**What Needs Improvement**:
**High Priority**:
- [Issue] → Suggested fix: [concrete action] → Reference: [design system component]

**Medium Priority**:
- [Issue] → Suggested fix: [concrete action]

**Low Priority**:
- [Issue] → Suggestion: [optional improvement]

## Edge Cases
- If design uses non-standard components, flag for design system team review
- If accessibility issues found, escalate to accessibility specialist
```

### Step 5: Test with Real Scenarios

**Process**:
1. Run agent on real task
2. Evaluate output quality
3. Identify gaps or errors
4. Refine memory, tools, or context
5. Repeat

**What to test**:
- **Accuracy**: Is information correct?
- **Completeness**: Did it address everything?
- **Tone**: Is communication appropriate?
- **Format**: Is output structure helpful?
- **Edge cases**: How does it handle unusual situations?

### Step 6: Iterate Based on Output Quality

**Common adjustments**:
- **Memory**: Add missing context docs
- **Tools**: Integrate additional APIs
- **Context**: Refine system instructions for clarity
- **Process**: Adjust step-by-step workflow

**Real example: Issue Triage Agent iteration**:
- **v1**: Categorizes issues (bug, feature, question)
- **Feedback**: Missed priority signals (customer tier, revenue impact)
- **v2**: Added priority logic
- **Feedback**: Assigned to wrong teams (lacked team expertise context)
- **v3**: Added team assignment logic
- **Feedback**: Security issues needed immediate escalation
- **v4**: Added edge case handling
- **Result**: 95% accuracy, now production-ready

---

## Integration with GitHub Agent Templates

**This Notion page**: Explains what agents are and how they work

**GitHub folder**: Contains agent templates and configurations you can use

**→ Link to GitHub Agent Templates**: [github-artifacts/agents/](link)

**What you'll find there**:
- Weekly Review Agent (synthesis + planning)
- Competitive Analysis Agent (research + reporting)
- User Feedback Synthesizer (insight extraction)
- Design-to-Code Translator (Figma → React)
- API Documentation Generator (code → docs)
- Sprint Planning Assistant (capacity + prioritization)
- Research Report Generator (synthesis + structure)
- QA Automation Agent (test generation)

**Each template includes**:
- Memory requirements (what to store)
- Tools needed (APIs, services)
- Context/system instructions (behavioral guidelines)
- Example configurations (Claude Projects, n8n, Python)
- Usage guide (how to adapt for your team)

---

## See Also

- **[Context Engineering Library](#)** - Agents as integration of Skills + Instructions + Context
- **[Tooling & Agent Architecture](#)** - Layer 2 orchestration (where agents live)
- **[Workflow Templates](#)** - Agentic design primitives for multi-agent systems
- **[4 C's Framework - Coordination Domain](#)** - Agents as coordination automation

---

## Bottom Line

**Agent = Memory + Tools + Context**

**Memory**: What it remembers (user preferences, past decisions, work patterns)

**Tools**: What it can do (APIs, search, code execution, file access)

**Context**: How it behaves (system instructions, domain knowledge, user info)

**Not automation**: Agents reason and adapt, automations follow fixed rules

**Where they live**: General chat, coding IDEs, embedded in products, workflow platforms, standalone apps

**Start here**: Claude Projects (easiest), define memory needs, identify tools, write context, test and iterate

**→ GitHub folder**: Ready-to-use agent templates you can adapt

---

**Status**: Outline ready for review
**Next Step**: Jon approves → expand to full Notion page draft in `drafts/` folder
