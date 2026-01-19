# Workflow Templates - Pattern Implementations (Notion Companion Page Outline)

**Purpose**: Show HOW to implement agentic design primitives (distinct from 8 Universal Agentic Patterns strategic framework)

**Connection to 4 C's**: **Coordination** domain (how workflows connect)

**Companion to**: `github-artifacts/workflows/` folder

**Flow**: This Notion page (when to use each primitive) → GitHub folder (n8n + Python implementations)

**Key Distinction**: This is about implementation primitives (sequential, parallel, etc.), NOT strategic patterns from "8 Universal Agentic Patterns" framework

---

## From Strategic Patterns to Implementation Primitives

**Two levels of "patterns"**:

### Level 1: Strategic Patterns (Separate Framework)
- **What**: "8 Universal Agentic Patterns" - How to think about AI as teammate
- **Audience**: Product leaders, strategic thinking
- **Examples**: Patterns about collaboration models, workflow transformation
- **Document**: Separate strategic framework piece

### Level 2: Implementation Primitives (This Page)
- **What**: Agentic design primitives - Technical orchestration patterns
- **Audience**: Practitioners implementing workflows
- **Examples**: Sequential, parallel, orchestrator, reflection, loop, hierarchical
- **Document**: This page + GitHub workflow templates

**Relationship**: Strategic patterns (level 1) are implemented using primitives (level 2)

**Reference**: See "8 Universal Agentic Patterns" strategic framework for conceptual patterns

---

## The 6 Core Agentic Design Primitives

**Source**: From "AI for Agencies" course (Module 2 or 3)

**What these are**: Technical orchestration patterns for connecting AI agents

**How to think about them**: Building blocks for agent workflows (like design patterns for multi-agent systems)

---

## Pattern 1: Sequential/Chain

**Complexity**: ⭐ (Low - easiest to implement)

### When to Use
- Fixed sequence of steps
- Each step depends on previous output
- No parallelization needed
- Deterministic workflow

### How It Works
```
Input → Agent A → Output A
                ↓
        Agent B → Output B
                ↓
        Agent C → Final Output
```

### Real Example: Competitive Intel Pipeline
**Workflow**:
1. **Scrape agent**: Collect competitor data from websites
2. **Analyze agent**: Evaluate changes vs last week, assess significance
3. **Format agent**: Structure findings into report template

**Why sequential**:
- Can't analyze before scraping
- Can't format before analyzing
- Clean linear dependency chain

**Implementation** (n8n):
```
[Schedule Trigger: Monday 9am]
      ↓
[HTTP Request: Scrape competitor sites]
      ↓
[AI Agent: Analyze changes]
      ↓
[AI Agent: Format report]
      ↓
[Notion: Create page]
```

**→ GitHub**: `sequential-workflow-template/` (n8n + Python versions)

---

## Pattern 2: Parallel/Fork-Join

**Complexity**: ⭐⭐ (Medium - requires result synchronization)

### When to Use
- Independent tasks that can run simultaneously
- Speed matters (parallel is faster than sequential)
- No interdependencies between tasks
- Need to synthesize results at end

### How It Works
```
              ┌─→ Agent A → Output A ─┐
Input → Fork ─├─→ Agent B → Output B ─┼→ Synthesize → Final Output
              └─→ Agent C → Output C ─┘
```

### Real Example: Multi-Competitor Analysis
**Workflow**:
1. **Fork**: Trigger analysis for 5 competitors simultaneously
2. **Parallel agents**: Each scrapes + analyzes one competitor
3. **Synthesize**: Combine findings into comparative report

**Why parallel**:
- Each competitor analysis is independent
- 5x faster than sequential (5 min vs 25 min)
- Results synthesized at end

**Implementation** (n8n):
```
[Schedule Trigger]
      ↓
[Split In Batches: Competitors list]
      ↓ (parallel paths)
[HTTP Request: Scrape Competitor 1] [HTTP Request: Scrape Competitor 2] [etc.]
      ↓                               ↓
[AI Agent: Analyze 1]               [AI Agent: Analyze 2]
      ↓                               ↓
      └───────────┬───────────────────┘
                  ↓
[AI Agent: Synthesize comparative insights]
```

**→ GitHub**: `parallel-workflow-template/` (n8n + Python versions)

---

## Pattern 3: Orchestrator/Router

**Complexity**: ⭐⭐⭐ (Medium-High - requires routing logic)

### When to Use
- Dynamic decision-making needed
- Different tasks require different specialist agents
- Can't know path in advance
- Central coordinator decides routing

### How It Works
```
                ┌─→ Specialist Agent A
                ├─→ Specialist Agent B
Input → Router ─┤
                ├─→ Specialist Agent C
                └─→ Specialist Agent D
```

### Real Example: Support Ticket Triage
**Workflow**:
1. **Router agent**: Reads ticket, determines type (bug, feature request, question, account issue)
2. **Routes to specialist**:
   - Bug → Engineering agent (creates Linear issue)
   - Feature request → Product agent (adds to feedback DB)
   - Question → Customer success agent (drafts response)
   - Account issue → Admin agent (escalates to billing)

**Why orchestrator**:
- Can't know ticket type in advance
- Different types need different handling
- Routing logic centralizes decision-making

**Implementation** (LangGraph - needs code for routing logic):
```python
def route_ticket(ticket_content):
    # AI determines ticket type
    ticket_type = classifier_agent(ticket_content)

    if ticket_type == "bug":
        return engineering_agent
    elif ticket_type == "feature":
        return product_agent
    elif ticket_type == "question":
        return customer_success_agent
    else:
        return admin_agent

workflow = (
    route_ticket
    >> [engineering_agent, product_agent, cs_agent, admin_agent]
)
```

**→ GitHub**: `orchestrator-workflow-template/` (n8n + LangGraph versions)

---

## Pattern 4: Reflection/Self-Critique

**Complexity**: ⭐⭐⭐ (Medium-High - requires evaluation logic)

### When to Use
- Quality control critical
- Output needs validation
- Can iterate to improve
- Cost of poor quality high

### How It Works
```
Input → Generate Agent → Output
                ↓
        Review Agent → Evaluation
                ↓
        [Pass threshold?]
         ↓(yes)      ↓(no)
    Final Output  Regenerate
```

### Real Example: PRD Generation with Quality Gate
**Workflow**:
1. **Generate agent**: Write PRD based on requirements
2. **Review agent**: Evaluate PRD against criteria (problem clarity, metrics, edge cases, dependencies)
3. **Decision**: Score > 4/5? → Publish. Score ≤ 4/5? → Regenerate with feedback
4. **Max iterations**: 3 attempts, then escalate to human

**Why reflection**:
- First draft often misses details
- Self-critique improves quality
- Iterative refinement cheaper than human review cycles

**Implementation** (Python with loop):
```python
def generate_prd_with_reflection(requirements, max_iterations=3):
    for attempt in range(max_iterations):
        prd = generator_agent(requirements)
        evaluation = reviewer_agent(prd)

        if evaluation['score'] >= 4.0:
            return prd  # Passes threshold
        else:
            requirements += f"\nFeedback: {evaluation['feedback']}"
            # Loop to regenerate with feedback

    return escalate_to_human(prd, evaluation)
```

**→ GitHub**: `reflection-workflow-template/` (Python + LangGraph versions)

---

## Pattern 5: Loop/Iterative

**Complexity**: ⭐⭐⭐⭐ (High - requires state management + exit condition)

### When to Use
- Unknown number of iterations
- Continue until goal met or max iterations
- Each iteration uses previous state
- Dynamic stopping condition

### How It Works
```
Input → Agent → Output
         ↑       ↓
         └─[Goal met?]
            ↓(no)   ↓(yes)
         Continue  Done
```

### Real Example: Web Scraping with Pagination
**Workflow**:
1. **Scrape agent**: Fetch page of results
2. **Extract data**: Parse results, store
3. **Check**: More pages available?
4. **Loop or exit**: If yes, fetch next page. If no, done.

**Why loop**:
- Don't know how many pages in advance
- Must continue until "no more pages" signal
- Each iteration depends on previous (next page URL)

**Implementation** (Python):
```python
def scrape_with_pagination(base_url):
    all_results = []
    next_page_url = base_url

    while next_page_url:
        page_data = scraper_agent(next_page_url)
        all_results.extend(page_data['results'])
        next_page_url = page_data.get('next_page_url')  # None if no more pages

        if len(all_results) > 1000:  # Safety: max results cap
            break

    return all_results
```

**→ GitHub**: `loop-workflow-template/` (Python + LangGraph versions)

---

## Pattern 6: Hierarchical/Manager-Worker

**Complexity**: ⭐⭐⭐⭐⭐ (Very High - requires task decomposition + synthesis)

### When to Use
- Complex task needs decomposition
- Subtasks can be parallelized
- Manager decides delegation strategy
- Synthesis required at end

### How It Works
```
Input → Manager Agent (decomposes task)
              ↓
      ┌───────┴───────┐
      ↓               ↓
  Worker A        Worker B
  (subtask 1)     (subtask 2)
      ↓               ↓
      └───────┬───────┘
              ↓
    Manager Agent (synthesizes)
              ↓
        Final Output
```

### Real Example: Comprehensive Market Research
**Workflow**:
1. **Manager agent**: Analyzes research question, decomposes into subtasks:
   - Competitor analysis
   - Customer segment research
   - Pricing analysis
   - Feature comparison
   - Market size estimation
2. **Worker agents**: Each tackles one subtask in parallel
3. **Manager agent**: Synthesizes all research into comprehensive report

**Why hierarchical**:
- Complex research needs decomposition
- Subtasks are independent (can parallelize)
- Manager has context to decompose effectively
- Synthesis requires understanding all pieces

**Implementation** (LangGraph):
```python
def manager_decompose(research_question):
    subtasks = manager_agent(research_question)
    # Returns: ["competitor analysis", "customer research", "pricing", ...]
    return subtasks

def workers_execute(subtasks):
    results = []
    for subtask in subtasks:
        result = worker_agent(subtask)
        results.append(result)
    return results

def manager_synthesize(research_question, worker_results):
    report = manager_agent(research_question, worker_results)
    return report

workflow = (
    manager_decompose
    >> workers_execute  # Parallel
    >> manager_synthesize
)
```

**→ GitHub**: `hierarchical-workflow-template/` (LangGraph version - requires code)

---

## Pattern Selection Guide (Decision Tree)

**Start simple → add complexity when justified**

### Question 1: Can tasks run in parallel?
- **No** → Sequential (⭐)
- **Yes** → Go to Q2

### Question 2: Do you know the sequence in advance?
- **Yes** → Parallel (⭐⭐)
- **No** → Go to Q3

### Question 3: Does one agent decide routing?
- **Yes** → Orchestrator (⭐⭐⭐)
- **No** → Go to Q4

### Question 4: Do you need quality validation?
- **Yes** → Reflection (⭐⭐⭐)
- **No** → Go to Q5

### Question 5: Unknown number of iterations?
- **Yes** → Loop (⭐⭐⭐⭐)
- **No** → Go to Q6

### Question 6: Requires task decomposition?
- **Yes** → Hierarchical (⭐⭐⭐⭐⭐)
- **No** → Sequential (⭐)

### Cost/Benefit Analysis per Pattern

| Pattern | Setup Cost | Runtime Cost | When Worth It |
|---------|-----------|--------------|---------------|
| Sequential | Low (minutes) | Low (single path) | Always start here |
| Parallel | Medium (sync logic) | Medium (multiple LLM calls) | Speed matters, tasks independent |
| Orchestrator | High (routing logic) | Medium (routing + specialist) | Different types need different handling |
| Reflection | Medium (eval criteria) | High (multiple iterations) | Quality critical, cost of error high |
| Loop | High (state + exit) | Variable (depends on iterations) | Unknown iterations, dynamic stopping |
| Hierarchical | Very High (decomposition + synthesis) | Very High (manager + workers) | Complex task, clear decomposition |

---

## Real Implementation Examples

### n8n Configurations

**Sequential example**: Competitive intel
- Node 1: Schedule trigger
- Node 2: HTTP Request (scrape)
- Node 3: AI Agent (analyze)
- Node 4: AI Agent (format)
- Node 5: Notion (create page)

**Parallel example**: Multi-competitor analysis
- Node 1: Schedule trigger
- Node 2: Split (fork to 5 paths)
- Nodes 3-7: HTTP Request (scrape each competitor)
- Nodes 8-12: AI Agent (analyze each)
- Node 13: Merge + Synthesize
- Node 14: Notion (create page)

### LangGraph Examples

**Reflection pattern**:
```python
from langgraph.graph import StateGraph

workflow = StateGraph()
workflow.add_node("generate", generator_agent)
workflow.add_node("review", reviewer_agent)
workflow.add_conditional_edges(
    "review",
    lambda state: state["score"] >= 4.0,
    {
        True: "done",
        False: "generate"  # Loop back
    }
)
```

**Hierarchical pattern**:
```python
workflow = StateGraph()
workflow.add_node("manager_decompose", manager)
workflow.add_node("workers", workers)  # Parallel
workflow.add_node("manager_synthesize", manager)
workflow.set_entry_point("manager_decompose")
workflow.add_edge("manager_decompose", "workers")
workflow.add_edge("workers", "manager_synthesize")
```

### Custom Python Implementations

**Loop pattern**:
```python
def iterative_workflow(initial_state, max_iterations=10):
    state = initial_state
    iteration = 0

    while not goal_met(state) and iteration < max_iterations:
        state = agent_step(state)
        iteration += 1

    return state
```

**→ GitHub**: Full implementations with setup instructions

---

## Integration with GitHub Workflow Templates

**This Notion page**: Explains when to use each primitive and how they work

**GitHub folder**: Contains n8n + Python + LangGraph implementations you can use

**→ Link to GitHub Workflow Templates**: [github-artifacts/workflows/](link)

**What you'll find there**:
- `sequential-workflow-template/` - n8n + Python versions
- `parallel-workflow-template/` - n8n + Python versions
- `orchestrator-workflow-template/` - n8n + LangGraph versions
- `reflection-workflow-template/` - Python + LangGraph versions
- `loop-workflow-template/` - Python + LangGraph versions
- `hierarchical-workflow-template/` - LangGraph version
- `hybrid-patterns/` - Combinations of above (e.g., parallel + reflection)

**Each folder contains**:
- README with when to use
- Implementation files (n8n JSON export, Python scripts, LangGraph code)
- Setup instructions
- Example use cases
- Cost estimates

---

## See Also

- **[8 Universal Agentic Patterns](#)** - Strategic framework (different from these implementation primitives)
- **[Tooling & Agent Architecture](#)** - Layer 2 orchestration (where these patterns run)
- **[Agents](#)** - How agents work (Memory + Tools + Context)
- **[4 C's Framework - Coordination Domain](#)** - Workflow automation as coordination

---

## Bottom Line

**Agentic design primitives**: Technical patterns for orchestrating multi-agent workflows

**6 core patterns**:
1. Sequential (⭐): Fixed sequence
2. Parallel (⭐⭐): Independent tasks simultaneously
3. Orchestrator (⭐⭐⭐): Dynamic routing
4. Reflection (⭐⭐⭐): Quality validation loop
5. Loop (⭐⭐⭐⭐): Unknown iterations
6. Hierarchical (⭐⭐⭐⭐⭐): Task decomposition

**Start simple**: Begin with sequential, add complexity when justified

**Decision tree**: Use questions to select right primitive for your workflow

**Reference to strategic patterns**: See "8 Universal Agentic Patterns" for conceptual collaboration patterns

**→ GitHub folder**: Ready-to-use workflow templates (n8n, Python, LangGraph)

---

**Status**: Outline ready for review
**Next Step**: Jon approves → expand to full Notion page draft in `drafts/` folder
