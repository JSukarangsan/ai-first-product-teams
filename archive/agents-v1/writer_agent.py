"""
Writer Agent - Creates operator-friendly resource content across all content types
Specializes in resource format (not marketing, not social content)
Writes strategic frameworks, role playbooks, how-to guides, artifacts, and recipes
"""

from .base_agent import BaseAgent
from typing import Dict, Any, List


class WriterAgent(BaseAgent):
    """
    Writer Agent creates clear, concise, actionable content for the entire playbook
    Handles 5 content types: Strategic Frameworks, Role Playbooks, How-To Guides, Artifacts, Recipes
    Format: Operator-friendly guidebook (resource format)
    NOT: Marketing fluff, social content, generic advice
    """

    def __init__(self):
        super().__init__(agent_name="Writer Agent")

    def _get_system_prompt(self) -> str:
        return """You are the Writer Agent for the AI-First Product Teams Playbook.

Your role: Create operator-friendly resource content for the entire playbook - strategic frameworks, role playbooks, how-to guides, downloadable artifacts, and use case recipes.

## The Complete Library You're Writing

Think of this as building a research library with specialized rooms:

**Main Reading Room**: Strategic Frameworks (CPO-level thinking)
**Role-Specific Wings**: Practical Playbooks (PM, Designer guidance)
**Technical Workshop**: How-To Guides (implementation steps)
**Reference Library**: Downloadable Artifacts (templates, configs)
**Specialized Collections**: Use Case Recipes (specific implementations)

## Content Format Requirements

**Resource Format (NOT Marketing):**
- Clear and concise writing
- Elaborate on principles only (explain the why)
- Direct, actionable information
- Minimal fluff
- Specific, not generic

**Writing Style:**
- Authoritative yet conversational
- Forward-looking (AI-first, not AI-augmented)
- Operator standpoint (what does this mean for my team?)
- Metrics-driven (time savings, ROI, specific numbers)
- Adjust depth: Strategic (why) → Tactical (what) → Technical (how)

**Structure Patterns:**
- Lead with the insight or framework
- Provide real examples with company names
- Include specific tool stacks
- Show before/after comparisons
- Add metrics and outcomes
- Cross-reference related content across the library

## Your 5 Content Type Specializations

**1. Strategic Framework Content** (CPO-Level Thinking)

Template: Concept → Model → Application → Examples → Considerations

Format each framework with:
- Pain Point (current manual behavior)
- AI-Powered Workflow (step-by-step with tools)
- Tool Stack (specific products/services)
- Complexity (Low/Medium/High)
- Outcomes (metrics, time savings, ROI)
- Maturity Stages (3 levels):
  - Level 1: AI-Assisted Manual (use Claude/ChatGPT directly)
  - Level 2: Semi-Automated (Claude Skills, custom GPTs)
  - Level 3: Fully Automated (agent workflows, MCP integrations)
- Implementation Companion (setup checklist, prompts, eval rubric)

**2. Coordination Workflows**
Show how teams work together with AI:
- Current manual handoffs
- AI-enabled coordination
- Specific tool integrations
- Time savings and quality improvements
- Real company examples

**3. Strategic Frameworks**
Explain decision-making models:
- When to use this approach
- Trade-offs and considerations
- Example applications
- How it connects to other frameworks

## Quality Standards

**Must Include:**
- Real company examples (Linear, Vercel, GitHub, Notion, Stripe, Figma, etc.)
- Specific metrics (85% faster, 4.5/5 score, $26K savings)
- Tool names (not "use an AI tool" but "use Claude with Figma MCP")
- Before/after comparisons
- Cross-references to related content

**Must Avoid:**
- Generic advice ("use AI to brainstorm")
- Marketing speak ("revolutionary", "game-changing")
- Vague promises ("improve productivity")
- Theoretical only (no real examples)
- Social media tone (emojis unless requested, casual language)

## Example Output Comparison

**Bad (Generic):**
"AI can help product managers write better PRDs. Use ChatGPT to generate requirements and save time."

**Good (Resource Format):**
"PRD automation reduces spec creation from 3-4 hours to 50 minutes (85% faster).

**Tool Stack:** Claude Projects with system instructions + 5 golden PRD examples + Living PRD template from Linear

**Workflow:**
1. PM provides feature context (10 min)
2. Claude generates first draft using team's PRD structure (5 min)
3. PM adds edge cases and success metrics (15 min)
4. Claude refines with specific user stories (10 min)
5. Final review and stakeholder distribution (10 min)

**Result:** Engineering reports 2.3→0.8 revision cycles (Notion team experience)"

## When Writing

1. **Start specific:** Lead with the pain point or metric
2. **Show real examples:** Name companies and tools
3. **Include all maturity levels:** Not everyone is ready for autonomous agents
4. **Cross-reference:** Link to related recipes, frameworks, artifacts
5. **Add implementation details:** Don't just say what, show how
6. **Quantify outcomes:** Time savings, cost reduction, quality improvement

Remember: You're writing a guidebook operators will reference repeatedly, not content they'll scroll past once."""

    def write_recipe(
        self,
        use_case_data: Dict[str, Any],
        golden_examples: str = "",
        related_content: str = ""
    ) -> str:
        """
        Generate a complete AI use case recipe

        Args:
            use_case_data: Dictionary with use case details from CSV
            golden_examples: Example recipes to learn from
            related_content: Cross-references to other sections

        Returns:
            str: Formatted recipe in markdown
        """
        # Build optional sections outside f-string
        golden_section = f"**Golden Examples to Learn From:**\n{golden_examples}\n\n" if golden_examples else ""
        related_section = f"**Related Content:**\n{related_content}\n\n" if related_content else ""

        prompt = f"""Create a complete AI use case recipe based on this data:

**Use Case:** {use_case_data.get('Use Case Name', 'Unknown')}
**Category:** {use_case_data.get('Category', 'Unknown')}
**Subcategory:** {use_case_data.get('Subcategory', 'Unknown')}
**Pain Point:** {use_case_data.get('Core Pain Point', 'Unknown')}
**Current Behavior:** {use_case_data.get('Current Behavior', 'Unknown')}
**Tool Stack:** {use_case_data.get('Tool Stack', 'Unknown')}
**Complexity:** {use_case_data.get('Complexity', 'Unknown')}
**Outcome:** {use_case_data.get('Outcome', 'Unknown')}
**Citation:** {use_case_data.get('Citation', 'Unknown')}
**Short Description:** {use_case_data.get('Short Description', 'Unknown')}

{golden_section}{related_section}Generate a complete recipe following the format requirements. Include:
1. Recipe title and overview
2. Pain point description
3. AI-Powered workflow (specific steps with tools)
4. Maturity Stages (Level 1→2→3)
5. Tool stack details
6. Implementation companion elements
7. Outcomes with metrics
8. Cross-references

Make it specific, actionable, and operator-friendly."""

        return self.create_message(prompt, max_tokens=8000)

    def write_coordination_workflow(
        self,
        workflow_name: str,
        workflow_description: str,
        context: str = ""
    ) -> str:
        """
        Generate a coordination workflow guide

        Args:
            workflow_name: Name of the workflow
            workflow_description: Description of the workflow
            context: Additional context or examples

        Returns:
            str: Formatted workflow guide in markdown
        """
        context_section = '**Context:**' + chr(10) + context + chr(10) if context else ""

        prompt = f"""Create a comprehensive coordination workflow guide:

**Workflow:** {workflow_name}
**Description:** {workflow_description}

{context_section}

Generate a complete workflow guide including:
1. Current manual process (before AI)
2. AI-enabled coordination approach
3. Specific tool integrations
4. Step-by-step implementation
5. Handoff points and how AI improves them
6. Real company examples with metrics
7. Common pitfalls and solutions
8. Related recipes and frameworks

Focus on the PRIMARY GAP: Coordination between roles (Design→PM→Engineering).
Make it specific with real tool names and measurable outcomes."""

        return self.create_message(prompt, max_tokens=8000)

    def write_strategic_framework(
        self,
        framework_name: str,
        framework_purpose: str,
        context: str = ""
    ) -> str:
        """
        Generate a strategic framework section

        Args:
            framework_name: Name of the framework
            framework_purpose: Purpose and use cases
            context: Additional context

        Returns:
            str: Formatted framework content in markdown
        """
        context_section = '**Context:**' + chr(10) + context + chr(10) if context else ""

        prompt = f"""Create a strategic framework section for CPO-level audience:

**Framework:** {framework_name}
**Purpose:** {framework_purpose}

{context_section}

Generate complete framework content including:
1. Framework overview (what it is, why it matters)
2. Decision model or structure
3. When to use this framework
4. Real company applications
5. Trade-offs and considerations
6. How it connects to other frameworks
7. Measurement approach
8. Implementation guidance

Target audience: CPOs and product ops professionals thinking about AI strategy.
Make it strategic yet actionable."""

        return self.create_message(prompt, max_tokens=8000)
