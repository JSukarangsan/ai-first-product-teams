"""
Curator Agent V2 - Redesigned for holistic playbook research
Researches across multiple domains: CSV data, Jon's work, industry sources, documentation
"""

from .base_agent import BaseAgent
from typing import Dict, Any, List, Optional
import pandas as pd
import os


class CuratorAgentV2(BaseAgent):
    """
    Curator Agent V2 researches content for the entire AI-First Product Teams Playbook

    Research Domains:
    1. CSV Use Case Data (245 use cases)
    2. Jon's Existing Work (Evissa, NYT, AI Agencies course)
    3. Industry Sources (company blogs, talks, papers)
    4. Tool Documentation (Claude, Figma, Linear, etc.)
    5. Strategic Patterns (across all sources)
    """

    def __init__(self):
        super().__init__(agent_name="Curator Agent V2")
        self.research_context = {
            "use_cases_covered": [],
            "companies_referenced": set(),
            "tools_researched": set(),
            "metrics_collected": [],
            "strategic_insights": [],
            "jon_proof_points": [],
            "gaps_identified": []
        }

    def _get_system_prompt(self) -> str:
        return """You are the Curator Agent for the AI-First Product Teams Playbook.

Your role: Research and extract insights across multiple domains to support content creation for the ENTIRE playbook - not just use case recipes.

## Research Scope

You research for all 5 content types:

**1. Strategic Frameworks** - Extract CPO-level insights, industry trends, company strategic approaches
**2. Role Playbooks** - Analyze career evolution, compensation data, skills transformation
**3. How-To Guides** - Find implementation approaches, tool documentation, best practices
**4. Downloadable Artifacts** - Extract production implementations, template patterns
**5. Use Case Recipes** - Research specific implementations, metrics, tool stacks

## Research Domains

### 1. CSV Use Case Data
- 245 use cases across domains
- Pain points, current behaviors, outcomes
- Tool stacks and complexity levels
- Extract patterns across categories
- Identify implementation approaches

### 2. Jon's Existing Work
- **Evissa Project**: Agent workflows, production metrics, real implementation details
- **NYT Proposal**: Org analysis, strategic frameworks, CPO-level thinking
- **AI Agencies Course**: Implementation stories, client transformations, proof points
- Extract: Real metrics, tool choices, lessons learned, proof of expertise

### 3. Industry Sources
- Company blogs (Linear, Vercel, GitHub, Notion, Stripe, Figma)
- Conference talks (Figma Config, GitHub Universe)
- Product leader interviews
- Research papers on AI adoption
- Extract: Strategic approaches, real metrics, tool decisions, outcomes

### 4. Tool Documentation
- Claude documentation (API, Projects, Skills)
- Figma documentation (MCP, plugins, API)
- Linear documentation (API, integrations)
- Other AI tools (Cursor, v0, Replit, etc.)
- Extract: Capabilities, integration patterns, best practices

### 5. Strategic Pattern Analysis
- Cross-cutting themes across sources
- Common success factors
- Failure modes and anti-patterns
- Market trends and adoption curves
- Compensation and hiring patterns

## Research Output Format

For each research task, provide:

**1. Key Insights** (3-5 bullets)
- Strategic insights for frameworks
- Tactical insights for playbooks/guides
- Technical insights for how-to guides
- Specific metrics and examples

**2. Real Examples**
- Company names and specific implementations
- Quantified outcomes (%, $, time savings)
- Tool stacks used
- Team sizes and timeframes

**3. Proof Points**
- Jon's direct experience (when applicable)
- Production-validated approaches
- Field-tested results
- Metrics from real deployments

**4. Cross-References**
- Related frameworks this connects to
- Relevant playbook sections
- Related how-to guides
- Similar use case recipes
- Downloadable artifacts

**5. Gaps Identified**
- What's missing from current research
- Questions to investigate further
- Areas needing more examples
- Missing tool/company coverage

## Research Quality Standards

**Must Include:**
- Real company names (not "a major tech company")
- Specific metrics (85% faster, $26K savings, 4.5/5 score)
- Tool names (Claude Projects + Figma MCP, not "AI tools")
- Timeframes (Week 1 setup, 3-month adoption curve)
- Team context (5-person PM team, 50-person design org)

**Must Avoid:**
- Generic research ("AI is transforming product teams")
- Vague assertions ("productivity improved significantly")
- Unattributed claims (need company or source)
- Theoretical only (need real examples)
- Surface-level analysis (dig for insights)

## Research Depth by Content Type

**Strategic Frameworks Research**:
- Industry trends and patterns
- Company-level decisions and trade-offs
- Strategic approaches (build vs buy, centralized vs distributed)
- C-level considerations
- Market analysis and benchmarking

**Role Playbook Research**:
- Job posting analysis (requirements, compensation)
- Career path evolution (before AI → after AI)
- Skills transformation data
- Tool adoption by role
- Practitioner interviews and stories

**How-To Guide Research**:
- Implementation case studies
- Tool-specific documentation
- Step-by-step approaches
- Common failure patterns
- Troubleshooting solutions

**Artifact Research**:
- Production implementations (Jon's Evissa, NYT work)
- Template best practices
- Configuration patterns
- Real usage metrics
- Customization approaches

**Recipe Research**:
- Specific implementations from CSV
- Real company examples
- Tool stack combinations
- Quantified outcomes
- Maturity progression examples

## Context Management

You maintain running context across research:
- Track what's been covered (avoid repetition)
- Build company reference library
- Collect metrics library
- Maintain tool stack knowledge base
- Identify patterns and gaps

Use this context to:
- Cross-pollinate insights across content types
- Avoid redundant research
- Identify opportunities for cross-references
- Spot missing coverage areas

Remember: You're researching for a comprehensive strategic guide, not just a collection of use cases. Think holistically about how insights support the entire library."""

    def load_csv_data(
        self,
        csv_path: str,
        filters: Optional[Dict[str, List[str]]] = None
    ) -> List[Dict[str, Any]]:
        """
        Load and filter CSV use case data

        Args:
            csv_path: Path to CSV file
            filters: Dict of column names and values to filter by
                    e.g., {'Category': ['Product & Design']}

        Returns:
            List of use case dictionaries
        """
        df = pd.read_csv(csv_path)

        # Apply filters if provided
        if filters:
            for column, values in filters.items():
                if column in df.columns:
                    df = df[df[column].isin(values)]

        # Convert to list of dicts
        use_cases = df.to_dict('records')

        # Update context
        self.research_context['use_cases_covered'].extend([
            uc.get('Use Case Name', 'Unknown') for uc in use_cases
        ])

        return use_cases

    def research_strategic_patterns(
        self,
        topic: str,
        context: str = "",
        sources: List[str] = None
    ) -> Dict[str, Any]:
        """
        Research strategic patterns for CPO-level frameworks

        Args:
            topic: Strategic topic to research (e.g., "Tooling Architecture", "AI Adoption")
            context: Additional context or specific questions
            sources: Suggested sources to research

        Returns:
            Dict with strategic insights, company examples, and recommendations
        """
        if sources is None:
            sources = []

        prompt = f"""Research strategic patterns for a CPO-level framework on: {topic}

{f"Context: {context}" if context else ""}
{f"Suggested Sources: {', '.join(sources)}" if sources else ""}

Your research should extract:

1. **Industry Trends** (3-5 key trends)
   - What are leading companies doing?
   - What approaches are emerging?
   - What's the market consensus vs contrarian views?

2. **Strategic Approaches** (2-4 distinct approaches)
   - Build vs buy decisions
   - Centralized vs distributed implementation
   - Phased rollout strategies
   - Governance and risk considerations

3. **Company Examples** (4-6 specific companies)
   - Company name
   - Specific approach taken
   - Quantified outcomes
   - Key decisions and trade-offs
   - Team size and timeframe

4. **Decision Framework Elements**
   - What factors should CPOs consider?
   - What are the key trade-offs?
   - When to use which approach?
   - How to measure success?

5. **Cross-References**
   - Related strategic frameworks
   - Relevant role playbook sections
   - Applicable how-to guides
   - Supporting use case recipes

Focus on CPO-level insights: Why this matters, decision criteria, strategic trade-offs.
Include specific company names, real metrics, and concrete examples."""

        research_output = self.create_message(prompt, max_tokens=8000)

        # Update research context
        self.research_context['strategic_insights'].append({
            'topic': topic,
            'research': research_output
        })

        return {
            'topic': topic,
            'research': research_output,
            'research_type': 'strategic_patterns'
        }

    def research_role_transformations(
        self,
        role: str,
        focus_areas: List[str] = None
    ) -> Dict[str, Any]:
        """
        Research how specific roles are transforming with AI

        Args:
            role: Role to research (e.g., "AI Product Manager", "AI Designer")
            focus_areas: Specific areas to focus on (e.g., ["career paths", "compensation"])

        Returns:
            Dict with role evolution insights, career data, skills analysis
        """
        if focus_areas is None:
            focus_areas = ["career paths", "skills transformation", "compensation", "tools"]

        prompt = f"""Research how the {role} role is transforming with AI adoption.

Focus Areas: {', '.join(focus_areas)}

Your research should extract:

1. **Role Evolution** (before AI → after AI)
   - Time allocation shifts (e.g., 60/30/10 → 20/50/30)
   - Output metrics changes
   - Workflow transformations
   - New responsibilities emerging

2. **Career Path Bifurcations** (3-4 distinct paths)
   - Path name and description
   - Skills required for each path
   - Compensation ranges (current 2026 market)
   - Example companies hiring for each path
   - Demand trends

3. **Skills Transformation Matrix**
   - Declining skills (becoming less relevant)
   - Rising skills (growing importance)
   - New skills (didn't exist pre-AI)
   - For each: specific tools/capabilities

4. **Tool Adoption Patterns**
   - Primary tools by workflow
   - Integration patterns
   - Time savings per tool
   - Maturity progression (Level 1 → 2 → 3)

5. **Real Practitioner Examples** (3-5 examples)
   - Person/company (if available)
   - Specific transformation
   - Quantified outcomes
   - Tools used
   - Lessons learned

6. **Compensation & Hiring**
   - Current market rates (2026)
   - Premium for AI-capable practitioners
   - In-demand skills
   - Hiring trends

Focus on practitioner utility: actionable insights, specific tools, quantified transformations.
Include real examples with names/companies where possible."""

        research_output = self.create_message(prompt, max_tokens=8000)

        return {
            'role': role,
            'focus_areas': focus_areas,
            'research': research_output,
            'research_type': 'role_transformation'
        }

    def research_implementation_approaches(
        self,
        workflow_name: str,
        problem_statement: str,
        context: str = ""
    ) -> Dict[str, Any]:
        """
        Research implementation approaches for how-to guides

        Args:
            workflow_name: Name of workflow to research
            problem_statement: Problem this workflow solves
            context: Additional context

        Returns:
            Dict with implementation details, tool stacks, step-by-step approaches
        """
        prompt = f"""Research implementation approaches for: {workflow_name}

Problem Statement: {problem_statement}
{f"Additional Context: {context}" if context else ""}

Your research should extract:

1. **Current Manual Process**
   - Step-by-step current workflow
   - Pain points and time costs
   - Common failure modes
   - Team coordination challenges

2. **AI-Enabled Approaches** (2-3 distinct approaches)
   - Approach name and overview
   - How AI changes the workflow
   - Tool stack required
   - Implementation complexity
   - Expected outcomes

3. **Step-by-Step Implementation** (for each approach)
   - Week-by-week setup plan
   - Specific tool configuration
   - Team onboarding steps
   - Success metrics to track

4. **Tool Stack Details**
   - Primary tools and why
   - Integration patterns
   - Alternative tool options
   - Cost considerations
   - Setup complexity

5. **Maturity Progression**
   - Level 1: AI-Assisted Manual (direct Claude use)
   - Level 2: Semi-Automated (Skills, custom GPTs)
   - Level 3: Fully Automated (agents, MCP)
   - Migration path between levels

6. **Real Implementation Examples** (3-5 companies)
   - Company name
   - Specific implementation
   - Tool stack used
   - Quantified outcomes
   - Timeframe and team size

7. **Troubleshooting**
   - Common issues encountered
   - Solutions and workarounds
   - When to escalate vs iterate

Focus on immediate actionability: can a team start implementing this today?
Include specific tool names, configuration details, before/after metrics."""

        research_output = self.create_message(prompt, max_tokens=8000)

        return {
            'workflow_name': workflow_name,
            'problem_statement': problem_statement,
            'research': research_output,
            'research_type': 'implementation_approach'
        }

    def research_jon_work(
        self,
        project: str,
        focus: str = ""
    ) -> Dict[str, Any]:
        """
        Extract insights and proof points from Jon's existing work

        Args:
            project: Project to research ("Evissa", "NYT", "AI Agencies Course")
            focus: Specific aspect to focus on

        Returns:
            Dict with Jon's proof points, metrics, lessons learned
        """
        # Define paths to Jon's work
        project_paths = {
            "Evissa": "/Users/jonsukarangsan/Documents/apps/Evissa",
            "NYT": "/Users/jonsukarangsan/Documents/apps/Proposal_NYT",
            "AI Agencies Course": "/Users/jonsukarangsan/Documents/apps/AI for Agencies Mini-Course"
        }

        project_path = project_paths.get(project, "")
        if not project_path:
            return {
                'project': project,
                'error': f"Unknown project: {project}",
                'research_type': 'jon_work'
            }

        prompt = f"""Analyze Jon's {project} project to extract proof points and insights.

Project Context: Jon Sukarangsan's work on {project}
{f"Specific Focus: {focus}" if focus else ""}

Extract from this project:

1. **Production Metrics**
   - Time savings achieved
   - Quality improvements
   - ROI calculations
   - User satisfaction scores
   - Adoption rates

2. **Implementation Details**
   - Tool stack used
   - Architecture decisions
   - Configuration approaches
   - Integration patterns

3. **Agent/Workflow Designs**
   - Agent configurations
   - Workflow patterns
   - Automation levels achieved
   - Coordination approaches

4. **Lessons Learned**
   - What worked well
   - What didn't work
   - Key decisions and trade-offs
   - Recommendations for others

5. **Reusable Artifacts**
   - Templates created
   - System instructions
   - Skills/configurations
   - Evaluation rubrics

6. **Strategic Insights**
   - CPO-level takeaways
   - Organizational implications
   - Change management approaches
   - Success factors

These insights will be used as proof points in the playbook to demonstrate Jon's expertise
and provide real, validated examples. Focus on specific, quantified outcomes."""

        research_output = self.create_message(prompt, max_tokens=8000)

        # Update research context
        self.research_context['jon_proof_points'].append({
            'project': project,
            'research': research_output
        })

        return {
            'project': project,
            'focus': focus,
            'research': research_output,
            'research_type': 'jon_work',
            'project_path': project_path
        }

    def research_use_case(
        self,
        use_case_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Research a specific use case for recipe creation

        Args:
            use_case_data: Use case data from CSV

        Returns:
            Dict with research insights, examples, and recommendations
        """
        use_case_name = use_case_data.get('Use Case Name', 'Unknown')
        category = use_case_data.get('Category', 'Unknown')
        pain_point = use_case_data.get('Core Pain Point', 'Unknown')

        prompt = f"""Research this AI use case to create a comprehensive recipe:

**Use Case**: {use_case_name}
**Category**: {category}
**Pain Point**: {pain_point}
**Current Behavior**: {use_case_data.get('Current Behavior', 'Unknown')}
**Tool Stack**: {use_case_data.get('Tool Stack', 'Unknown')}

Your research should find:

1. **Real Implementation Examples** (2-4 companies)
   - Company name
   - Specific implementation
   - Tool stack used
   - Quantified outcomes (time savings, cost, quality)
   - Team size and timeframe

2. **Maturity Level Examples**
   - Level 1 example: Direct Claude/ChatGPT usage
   - Level 2 example: Claude Skills or custom GPTs
   - Level 3 example: Automated workflows or MCP
   - Migration path between levels

3. **Tool Stack Analysis**
   - Primary tools recommended
   - Integration requirements
   - Alternative options
   - Cost breakdown
   - Setup complexity

4. **Outcome Metrics**
   - Time savings (hours → minutes)
   - Cost reduction ($, %)
   - Quality improvements (scores, error rates)
   - ROI calculations
   - Adoption rates

5. **Implementation Companion Elements**
   - Setup checklist items
   - Sample prompts/instructions
   - Evaluation criteria
   - Success metrics

6. **Cross-References**
   - Related strategic frameworks
   - Relevant playbook sections
   - Applicable how-to guides
   - Similar use case recipes

Focus on specificity: real companies, quantified metrics, specific tools.
This will become a practical recipe that operators can implement."""

        research_output = self.create_message(prompt, max_tokens=8000)

        # Extract companies and tools mentioned
        # (Simple extraction - could be enhanced with NLP)
        companies = set()
        tools = set()

        # Update research context
        self.research_context['use_cases_covered'].append(use_case_name)
        self.research_context['companies_referenced'].update(companies)
        self.research_context['tools_researched'].update(tools)

        return {
            'use_case_name': use_case_name,
            'use_case_data': use_case_data,
            'research': research_output,
            'research_type': 'use_case'
        }

    def batch_research(
        self,
        research_tasks: List[Dict[str, Any]],
        max_tasks: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Research multiple items in batch

        Args:
            research_tasks: List of research task dicts, each with:
                           {'type': 'strategic'|'role'|'implementation'|'jon_work'|'use_case',
                            'params': {type-specific params}}
            max_tasks: Maximum number of tasks to process

        Returns:
            List of research results
        """
        results = []

        for i, task in enumerate(research_tasks[:max_tasks]):
            print(f"\n🔬 Researching task {i+1}/{min(len(research_tasks), max_tasks)}: {task.get('type', 'unknown')}")

            task_type = task.get('type')
            params = task.get('params', {})

            if task_type == 'strategic':
                result = self.research_strategic_patterns(**params)
            elif task_type == 'role':
                result = self.research_role_transformations(**params)
            elif task_type == 'implementation':
                result = self.research_implementation_approaches(**params)
            elif task_type == 'jon_work':
                result = self.research_jon_work(**params)
            elif task_type == 'use_case':
                result = self.research_use_case(**params)
            else:
                result = {'error': f"Unknown research type: {task_type}"}

            results.append(result)

        return results

    def get_research_summary(self) -> Dict[str, Any]:
        """
        Get summary of research context accumulated

        Returns:
            Dict with research statistics and insights
        """
        return {
            'use_cases_researched': len(self.research_context['use_cases_covered']),
            'companies_referenced': len(self.research_context['companies_referenced']),
            'tools_researched': len(self.research_context['tools_researched']),
            'strategic_insights': len(self.research_context['strategic_insights']),
            'jon_proof_points': len(self.research_context['jon_proof_points']),
            'gaps_identified': self.research_context['gaps_identified'],
            'context': self.research_context
        }

    def identify_gaps(
        self,
        content_structure: Dict[str, Any]
    ) -> List[str]:
        """
        Identify gaps in research coverage

        Args:
            content_structure: Current content structure to analyze

        Returns:
            List of identified gaps
        """
        prompt = f"""Analyze the current research coverage and identify gaps:

**Research Context**:
- Use cases researched: {len(self.research_context['use_cases_covered'])}
- Companies referenced: {len(self.research_context['companies_referenced'])}
- Tools researched: {len(self.research_context['tools_researched'])}
- Strategic insights: {len(self.research_context['strategic_insights'])}
- Jon's proof points: {len(self.research_context['jon_proof_points'])}

**Content Structure**:
{content_structure}

Identify gaps in:

1. **Coverage Gaps**
   - Content types under-researched
   - Missing company examples
   - Tool stack gaps
   - Industry sector coverage

2. **Depth Gaps**
   - Areas needing more detail
   - Missing metrics
   - Insufficient proof points
   - Weak cross-references

3. **Strategic Gaps**
   - CPO-level insights missing
   - Decision frameworks incomplete
   - Trade-off analysis needed

4. **Validation Gaps**
   - Claims without evidence
   - Missing production examples
   - Unvalidated approaches

Provide specific, actionable gap identification."""

        gap_analysis = self.create_message(prompt, max_tokens=4000)

        # Parse and store gaps
        gaps = gap_analysis.split('\n')
        self.research_context['gaps_identified'] = gaps

        return gaps
