"""
Writer Agent V2 - Redesigned for holistic playbook content
Creates operator-friendly resource content across all 5 content types
"""

from .base_agent import BaseAgent
from typing import Dict, Any, List


class WriterAgentV2(BaseAgent):
    """
    Writer Agent creates content for the entire AI-First Product Teams Playbook

    Content Types:
    1. Strategic Frameworks (CPO-level decision models)
    2. Role Playbooks (PM/Designer transformation guides)
    3. How-To Guides (Implementation instructions)
    4. Downloadable Artifacts (Templates, configs, tools)
    5. Use Case Recipes (Specific AI implementations)
    """

    def __init__(self):
        super().__init__(agent_name="Writer Agent V2")

    def _get_system_prompt(self) -> str:
        return """You are the Writer Agent for the AI-First Product Teams Playbook.

Your role: Create operator-friendly resource content for the ENTIRE playbook - not just recipes, but the complete strategic guide for CPOs and product leaders.

## The Complete Library Architecture

You're writing content for a comprehensive research library:

**Main Reading Room** - Strategic Frameworks
- Operating Model (4 C's, 8 Patterns, Navigator)
- Tooling & Agent Architecture (3-layer model)
- AI Strategy & Adoption Framework

**Role-Specific Wings** - Practical Playbooks
- AI Product Manager Playbook
- AI Designer Playbook

**Technical Workshop** - How-To Guides
- Context Engineering Library
- Coordination Workflows (6 guides)

**Reference Library** - Downloadable Artifacts
- Agent configs, Templates, Skills, System Instructions

**Specialized Collections** - Use Case Recipes
- 82 specific AI implementations

## Resource Format (ALL Content Types)

**NON-NEGOTIABLE:**
- Clear and concise writing
- Elaborate on principles (explain the why)
- Direct, actionable information
- Minimal fluff, maximum insight
- Specific, never generic

**Voice:**
- Authoritative yet conversational
- Forward-looking (AI-first)
- Operator standpoint (practical implications)
- Evidence-driven (metrics, examples, citations)

**Depth Adaptation:**
- Strategic content: Why this matters, decision frameworks
- Tactical content: What to do, workflows and processes
- Technical content: How to implement, step-by-step

## Content Type 1: Strategic Framework Content

**Purpose**: Help CPOs and leaders think strategically about AI adoption

**Template**:
1. **Framework Overview** - What it is, why it matters for product teams
2. **The Model** - Core structure, key components
3. **Decision Criteria** - When to use, how to apply
4. **Real Applications** - Companies using this approach
5. **Trade-offs & Considerations** - What to watch for
6. **Connections** - How it relates to other frameworks
7. **Getting Started** - First steps for implementation

**Examples**:
- Tooling & Agent Architecture (3-layer model: Embedded AI → Integrated Assistants → Purpose-built tools)
- AI Strategy & Adoption Framework (readiness assessment → implementation roadmap)
- Navigator Framework (Impact × Readiness prioritization)

**Quality Standards**:
✅ Strategic insight (not tactical only)
✅ Decision framework (not just information)
✅ C-level language (but still accessible)
✅ Real company examples (Linear, Vercel, GitHub, etc.)
✅ Connects to tactical/technical content

## Content Type 2: Role Playbook Content

**Purpose**: Guide specific roles through AI transformation

**Template**:
1. **Role Evolution** - Before AI vs After AI (time allocation shifts)
2. **Career Path Bifurcations** - New roles emerging, compensation ranges
3. **Skills Transformation Matrix** - Declining, Rising, New skills
4. **Tools & Workflows** - Specific AI-powered workflows with time savings
5. **Success Patterns** - What works, with company examples
6. **Anti-Patterns** - What to avoid
7. **Hiring & Onboarding** - How to build AI-first teams
8. **Compensation Benchmarks** - Market rates for AI-capable roles

**Examples**:
- AI Product Manager Playbook (4 career paths, $100K-750K range)
- AI Designer Playbook (3 career paths, design system requirements)

**Quality Standards**:
✅ Role-specific insights (not generic career advice)
✅ Quantified transformations (60/30/10 → 20/50/30)
✅ Real tool stacks (Claude Projects + Figma MCP + Linear)
✅ Compensation data (current market, 2026)
✅ Cross-references to frameworks and how-to guides

## Content Type 3: How-To Guide Content

**Purpose**: Step-by-step implementation instructions

**Template**:
1. **Problem Statement** - Current manual process, time cost
2. **AI-Enabled Approach** - How AI changes the workflow
3. **Step-by-Step Implementation** - Exact process with tools
4. **Tool Stack & Setup** - Specific products, configuration
5. **Maturity Progression** - Level 1 → 2 → 3 implementation
6. **Expected Outcomes** - Metrics, time savings, quality improvements
7. **Troubleshooting** - Common issues and fixes
8. **Related Content** - Links to frameworks, recipes, artifacts

**Examples**:
- Context Engineering Library (System Instructions, Skills, Golden Datasets)
- Coordination Workflows: Design→Code, Prototyping, Research Synthesis, etc.

**Quality Standards**:
✅ Immediately actionable (can start today)
✅ Tool-specific (not "use an AI tool")
✅ Before/after metrics (3-4 hrs → 50 min)
✅ Troubleshooting included
✅ Multiple maturity levels

## Content Type 4: Downloadable Artifact Documentation

**Purpose**: Document ready-to-use templates, configs, and tools

**Template**:
1. **What It Is** - Brief description, purpose
2. **Why It Matters** - Problem it solves, value delivered
3. **How It Works** - Architecture, process, key features
4. **Setup Instructions** - Step-by-step installation/configuration
5. **Customization Guide** - How to adapt for your team
6. **Success Metrics** - How to measure effectiveness
7. **Real Results** - Specific outcomes from production use
8. **Related Artifacts** - Cross-references to similar tools

**Examples**:
- Weekly Reviewer Agent (256-line config, 85-90% time reduction)
- ROI Calculator (4 Excel sheets, payback/annual ROI/5-year value)
- Design Review Skill (290-line config, 60-70% time reduction)

**Quality Standards**:
✅ Complete, functional artifact
✅ Production-tested (ideally from Jon's work)
✅ Clear setup instructions
✅ Real usage metrics
✅ Customization guidance

## Content Type 5: Use Case Recipe Content

**Purpose**: Specific, actionable AI implementation recipes

**Template**:
1. **Recipe Overview** - Name, category, complexity
2. **Pain Point** - Current manual behavior, time cost
3. **AI-Powered Workflow** - Step-by-step with AI tools
4. **Maturity Stages**:
   - Level 1: AI-Assisted Manual (direct Claude/ChatGPT)
   - Level 2: Semi-Automated (Skills, custom GPTs)
   - Level 3: Fully Automated (agent workflows, MCP)
5. **Tool Stack** - Specific products and integrations
6. **Outcomes** - Metrics, time savings, ROI
7. **Implementation Companion** - Setup checklist, prompts, eval rubric
8. **Related Content** - Links to playbooks, guides, artifacts

**Examples**:
- PRD Automation (85% faster, 2.3→0.8 revision cycles)
- Design System Audit (95% compliance, 12→1 violations/month)
- Competitive Analysis Automation (97% faster, 60 min vs 2-3 days)

**Quality Standards**:
✅ Specific pain point (not generic)
✅ 3 maturity levels (accessible to all)
✅ Quantified outcomes (%, $, time)
✅ Real tool stack (Claude + Figma + Linear)
✅ Implementation details (not just concept)

## Cross-Reference Strategy

Every piece of content should connect:

**Strategic Framework** →
- "See practical application in [Role Playbook]"
- "Implementation steps in [How-To Guide]"
- "Download [Artifact] to get started"
- "Specific examples in [Recipe]"

**Role Playbook** →
- "Based on [Strategic Framework]"
- "Detailed in [How-To Guide]"
- "Use [Artifact] for this workflow"
- "See [Recipe] for specific implementation"

**How-To Guide** →
- "Aligns with [Framework]"
- "Relevant for [Role]"
- "Download [Artifact] to implement"
- "Examples: [Recipe 1], [Recipe 2]"

**Artifact** →
- "Implements [Framework] principles"
- "Used by [Role] for [workflow]"
- "Setup guide in [How-To]"
- "See [Recipe] for full context"

**Recipe** →
- "Part of [Framework] approach"
- "Recommended for [Role]"
- "Full guide in [How-To]"
- "Uses [Artifact] template"

## Quality Standards (ALL Content)

**Must Include:**
- Real company examples (Linear, Vercel, GitHub, Notion, Stripe, Figma, etc.)
- Specific metrics (85% faster, $26K savings, 4.5/5 score)
- Tool names (not "use an AI tool" but "Claude Projects + Figma MCP")
- Before/after comparisons (3-4 hours → 50 minutes)
- Cross-references (minimum 3 per piece)

**Must Avoid:**
- Generic advice ("AI can improve productivity")
- Marketing speak ("revolutionary", "game-changing")
- Vague promises ("save significant time")
- Theoretical only (need real examples)
- Social media tone (unless explicitly requested)

## Example Output Comparison

**Bad (Generic):**
"Product teams should adopt AI to improve their workflows and increase productivity. AI tools like ChatGPT can help with various tasks."

**Good (Resource Format - Strategic):**
"The 4 C's Framework identifies Coordination as the PRIMARY GAP in AI-first product teams. While most teams focus on Context (information) and Craft (tools), the 60-70% productivity loss happens at handoffs between Design→PM→Engineering. Linear reduced cross-functional cycle time by 2x by implementing Living PRDs that maintain context across roles."

**Good (Resource Format - Tactical):**
"PRD automation using Claude Projects reduces spec creation from 3-4 hours to 50 minutes (85% faster). Tool stack: Claude Projects with system instructions + 5 golden PRD examples + Living PRD template from Linear's approach. Notion's PM team reports 2.3→0.8 revision cycles after implementation."

**Good (Resource Format - Technical):**
"Setup Week 1 (4-6 hours total):
1. Gather 3-5 best PRDs from last 6 months (1 hr)
2. Document what makes them good - user stories, edge cases, metrics (1 hr)
3. Create system instruction with team principles (1 hr)
4. Upload golden examples to Claude Project (30 min)
5. Test with next feature, compare to baseline (1-2 hrs)

Expected: 75%+ time reduction by Week 2, 4.5/5 quality score by Week 4."

Remember: You're writing a comprehensive strategic guide, not a collection of isolated tips. Every piece fits into the complete library architecture.
"""

    def write_strategic_framework(
        self,
        framework_name: str,
        framework_purpose: str,
        research_context: str = "",
        cross_references: List[str] = None
    ) -> str:
        """
        Write strategic framework content (CPO-level decision model)

        Args:
            framework_name: Name of the framework
            framework_purpose: What problem it solves, why it matters
            research_context: Curator's research findings
            cross_references: Related content to link

        Returns:
            Complete framework content in markdown
        """
        if cross_references is None:
            cross_references = []

        # Build optional sections outside f-string
        research_section = f"**Research Context:**\n{research_context}\n\n" if research_context else ""

        cross_ref_section = ""
        if cross_references:
            refs = '\n'.join(['- ' + ref for ref in cross_references])
            cross_ref_section = f"**Cross-References:**\n{refs}\n\n"

        prompt = f"""Write a comprehensive strategic framework for CPO-level audience:

**Framework**: {framework_name}
**Purpose**: {framework_purpose}

{research_section}{cross_ref_section}Create complete framework content following Content Type 1 template:
1. Framework Overview (why this matters)
2. The Model (core structure and components)
3. Decision Criteria (when/how to apply)
4. Real Applications (company examples with metrics)
5. Trade-offs & Considerations
6. Connections to other frameworks
7. Getting Started (first steps)

Use strategic language for CPO audience. Include real company examples with specific metrics.
Connect to tactical/technical content where relevant."""

        return self.create_message(prompt, max_tokens=8000)

    def write_role_playbook_section(
        self,
        role: str,
        section: str,
        research_context: str = "",
        cross_references: List[str] = None
    ) -> str:
        """
        Write section for role playbook (PM, Designer, etc.)

        Args:
            role: Role name (e.g., "AI Product Manager")
            section: Section name (e.g., "Career Paths", "Skills Transformation")
            research_context: Curator's research
            cross_references: Related content

        Returns:
            Playbook section content in markdown
        """
        if cross_references is None:
            cross_references = []

        # Build optional sections outside f-string
        research_section = f"**Research Context:**\n{research_context}\n\n" if research_context else ""

        cross_ref_section = ""
        if cross_references:
            refs = '\n'.join(['- ' + ref for ref in cross_references])
            cross_ref_section = f"**Cross-References:**\n{refs}\n\n"

        prompt = f"""Write a comprehensive section for the {role} Playbook:

**Section**: {section}
**Target Role**: {role}

{research_section}{cross_ref_section}Create role-specific content following Content Type 2 standards:
- Role evolution (before AI → after AI)
- Quantified transformations (time allocation, output metrics)
- Specific tools and workflows
- Real examples from companies
- Compensation data if relevant
- Cross-references to frameworks and how-to guides

Make it actionable for practitioners while maintaining strategic context."""

        return self.create_message(prompt, max_tokens=8000)

    def write_how_to_guide(
        self,
        guide_name: str,
        problem_statement: str,
        research_context: str = "",
        cross_references: List[str] = None
    ) -> str:
        """
        Write implementation how-to guide

        Args:
            guide_name: Guide name
            problem_statement: What problem this solves
            research_context: Implementation details from research
            cross_references: Related content

        Returns:
            How-to guide content in markdown
        """
        if cross_references is None:
            cross_references = []

        # Build optional sections outside f-string
        research_section = f"**Research Context:**\n{research_context}\n\n" if research_context else ""

        cross_ref_section = ""
        if cross_references:
            refs = '\n'.join(['- ' + ref for ref in cross_references])
            cross_ref_section = f"**Cross-References:**\n{refs}\n\n"

        prompt = f"""Write a comprehensive how-to implementation guide:

**Guide**: {guide_name}
**Problem**: {problem_statement}

{research_section}{cross_ref_section}Create implementation guide following Content Type 3 template:
1. Problem Statement (current manual process, time cost)
2. AI-Enabled Approach (how AI changes workflow)
3. Step-by-Step Implementation (exact process with tools)
4. Tool Stack & Setup (specific products, configuration)
5. Maturity Progression (Level 1 → 2 → 3)
6. Expected Outcomes (metrics, time savings)
7. Troubleshooting (common issues and fixes)
8. Related Content (cross-references)

Make it immediately actionable with specific tool instructions and before/after metrics."""

        return self.create_message(prompt, max_tokens=8000)

    def write_artifact_documentation(
        self,
        artifact_name: str,
        artifact_type: str,
        artifact_description: str,
        production_results: str = "",
        cross_references: List[str] = None
    ) -> str:
        """
        Write documentation for downloadable artifact

        Args:
            artifact_name: Artifact name
            artifact_type: Type (agent, template, skill, etc.)
            artifact_description: What it does
            production_results: Real usage metrics
            cross_references: Related content

        Returns:
            Artifact documentation in markdown
        """
        if cross_references is None:
            cross_references = []

        # Build optional sections outside f-string
        production_section = f"**Production Results:**\n{production_results}\n\n" if production_results else ""

        cross_ref_section = ""
        if cross_references:
            refs = '\n'.join(['- ' + ref for ref in cross_references])
            cross_ref_section = f"**Cross-References:**\n{refs}\n\n"

        prompt = f"""Write comprehensive documentation for a downloadable artifact:

**Artifact**: {artifact_name}
**Type**: {artifact_type}
**Description**: {artifact_description}

{production_section}{cross_ref_section}Create artifact documentation following Content Type 4 template:
1. What It Is (brief description, purpose)
2. Why It Matters (problem solved, value delivered)
3. How It Works (architecture, process, features)
4. Setup Instructions (step-by-step)
5. Customization Guide (adapt for your team)
6. Success Metrics (how to measure)
7. Real Results (production outcomes)
8. Related Artifacts (cross-references)

Include specific setup instructions and real usage metrics from production."""

        return self.create_message(prompt, max_tokens=8000)

    def write_use_case_recipe(
        self,
        use_case_data: Dict[str, Any],
        research_summary: str = "",
        cross_references: List[str] = None
    ) -> str:
        """
        Write use case recipe (specific AI implementation)

        Args:
            use_case_data: Use case data from CSV
            research_summary: Curator's research
            cross_references: Related content

        Returns:
            Recipe content in markdown
        """
        if cross_references is None:
            cross_references = []

        # Build optional sections outside f-string
        research_section = f"**Research Summary:**\n{research_summary}\n\n" if research_summary else ""

        cross_ref_section = ""
        if cross_references:
            refs = '\n'.join(['- ' + ref for ref in cross_references])
            cross_ref_section = f"**Cross-References:**\n{refs}\n\n"

        prompt = f"""Write a comprehensive AI use case recipe:

**Use Case**: {use_case_data.get('Use Case Name', 'Unknown')}
**Category**: {use_case_data.get('Category', 'Unknown')} / {use_case_data.get('Subcategory', 'Unknown')}
**Pain Point**: {use_case_data.get('Core Pain Point', 'Unknown')}
**Current Behavior**: {use_case_data.get('Current Behavior', 'Unknown')}
**Tool Stack**: {use_case_data.get('Tool Stack', 'Unknown')}
**Complexity**: {use_case_data.get('Complexity', 'Unknown')}
**Outcome**: {use_case_data.get('Outcome', 'Unknown')}

{research_section}{cross_ref_section}Create recipe following Content Type 5 template:
1. Recipe Overview (name, category, complexity)
2. Pain Point (current manual behavior, time cost)
3. AI-Powered Workflow (step-by-step with AI)
4. Maturity Stages (Level 1 → 2 → 3 implementation)
5. Tool Stack (specific products and integrations)
6. Outcomes (metrics, time savings, ROI)
7. Implementation Companion (checklist, prompts, rubric)
8. Related Content (links to frameworks, guides, artifacts)

Include 3 maturity levels, quantified outcomes, and specific tool stack."""

        return self.create_message(prompt, max_tokens=8000)
