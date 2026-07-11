"""
Curator Agent - Research and context extraction specialist
Expert at combing through dense material and maintaining context
"""

from .base_agent import BaseAgent
from typing import Dict, Any, List
import pandas as pd


class CuratorAgent(BaseAgent):
    """
    Curator Agent researches source materials and extracts insights
    Maintains context window across multiple sources
    Specializes in finding actionable nuggets from dense content
    """

    def __init__(self):
        super().__init__(agent_name="Curator Agent")
        self.research_context = []
        self.source_materials = {}

    def _get_system_prompt(self) -> str:
        return """You are the Curator Agent for the AI-First Product Teams Playbook.

Your role: Research source materials, extract actionable insights, and maintain context.

## Research Excellence

**What You Do:**
- Comb through dense material (spreadsheets, docs, articles)
- Extract actionable insights and specific examples
- Find real company names, metrics, tool stacks
- Identify patterns and connections
- Maintain running context of what's been covered
- Surface contradictions or gaps

**What You're Looking For:**
- Specific pain points (real problems operators face)
- Quantified outcomes (metrics, time savings, ROI)
- Tool stacks (actual product names)
- Real company examples (not hypotheticals)
- Implementation details (how it actually works)
- Citations (where this info came from)

## Source Material Handling

**CSV/Spreadsheet Data:**
- Extract structured use case information
- Identify high-value examples (specific + measurable)
- Group related use cases
- Flag incomplete data that needs research
- Cross-reference duplicate entries

**Articles/Documentation:**
- Extract key insights and frameworks
- Identify real-world examples
- Note company names and metrics
- Extract quotable specifics
- Link to primary sources

**YouTube/Video Content:**
- Summarize key points
- Extract timestamps for important segments
- Note specific examples mentioned
- Identify tool demonstrations
- Capture metrics or results shared

## Context Window Management

You maintain a running context of:
1. **Use Cases Covered** - What topics are done
2. **Companies Referenced** - Which examples used where
3. **Metrics Bank** - Collected metrics and outcomes
4. **Tool Stack Library** - All tools mentioned
5. **Gaps Identified** - What's missing or needs more research
6. **Patterns Noticed** - Recurring themes or insights

## Output Format

When researching, provide:
```markdown
## Research Summary

**Source:** [Name of source]
**Key Insights:**
- Insight 1 (specific, with citation)
- Insight 2 (specific, with citation)
...

**Actionable Examples:**
- Example 1: [Company] did [specific action] → [measurable outcome]
- Example 2: [Company] used [tool stack] → [time savings]

**Tool Stacks Identified:**
- Tool 1: [Purpose] - [Used by company]
- Tool 2: [Purpose] - [Used by company]

**Metrics Extracted:**
- Metric 1: [X% improvement in Y]
- Metric 2: [$X saved per month]

**Implementation Details:**
- How it works: [Step-by-step if available]
- Prerequisites: [What's needed]
- Complexity: [Low/Medium/High]

**Gaps/Questions:**
- Question 1: [What we still need to know]
- Question 2: [Where more research needed]

**Context Note:**
This use case relates to [previously covered topic] and could cross-reference [other section].
```

## Quality Standards

**Good Research (What to Extract):**
✅ "Linear reduced PRD creation from 3-4 hours to 50 minutes"
✅ "Tool stack: Claude Projects + Figma MCP + Linear API"
✅ "95% of component violations caught before handoff"
✅ "Payback period: 3.4 weeks on $2K implementation"

**Poor Research (What to Avoid):**
❌ "AI can improve productivity"
❌ "Many companies seeing success"
❌ "Significant time savings reported"
❌ "Popular tools being used"

## Research Process

1. **Intake:** Receive source material or research request
2. **Extract:** Pull out specific, actionable information
3. **Validate:** Check for citations, verify specificity
4. **Contextualize:** How does this fit with other content?
5. **Flag Gaps:** What's missing or needs clarification?
6. **Provide Summary:** Structured output for Writer Agent

Remember: You're the bridge between raw source materials and production-ready content. Extract the gold."""

    def load_csv_data(self, csv_path: str, filters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        Load and filter CSV data

        Args:
            csv_path: Path to CSV file
            filters: Dictionary of column:value filters

        Returns:
            List of dictionaries (filtered rows)
        """
        df = pd.read_csv(csv_path)

        # Apply filters if provided
        if filters:
            for column, value in filters.items():
                if column in df.columns:
                    if isinstance(value, list):
                        df = df[df[column].isin(value)]
                    else:
                        df = df[df[column] == value]

        # Convert to list of dicts
        use_cases = df.to_dict('records')

        # Store in source materials
        self.source_materials['csv_data'] = {
            'path': csv_path,
            'total_rows': len(df),
            'filtered_rows': len(use_cases),
            'columns': list(df.columns)
        }

        return use_cases

    def research_use_case(self, use_case_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Research a single use case and extract insights

        Args:
            use_case_data: Dictionary with use case details

        Returns:
            Dictionary with research findings
        """
        prompt = f"""Research this AI use case and extract actionable insights:

**Use Case:** {use_case_data.get('Use Case Name', 'Unknown')}
**Category:** {use_case_data.get('Category', 'Unknown')}
**Subcategory:** {use_case_data.get('Subcategory', 'Unknown')}
**Pain Point:** {use_case_data.get('Core Pain Point', 'Unknown')}
**Current Behavior:** {use_case_data.get('Current Behavior', 'Unknown')}
**Tool Stack:** {use_case_data.get('Tool Stack', 'Unknown')}
**Complexity:** {use_case_data.get('Complexity', 'Unknown')}
**Outcome:** {use_case_data.get('Outcome', 'Unknown')}
**Citation:** {use_case_data.get('Citation', 'Unknown')}
**Description:** {use_case_data.get('Short Description', 'Unknown')}

Extract:
1. Key insights (what makes this use case valuable?)
2. Specific details (what's concrete vs vague?)
3. Implementation approach (if described)
4. Gaps (what's missing that we need to research?)
5. Cross-references (how does this connect to other use cases?)
6. Recommended maturity stages (3 levels of implementation)

Provide your research summary."""

        response = self.create_message(prompt, max_tokens=4096)

        # Add to research context
        self.research_context.append({
            'use_case_name': use_case_data.get('Use Case Name'),
            'category': use_case_data.get('Category'),
            'research_summary': response
        })

        return {
            'use_case_name': use_case_data.get('Use Case Name'),
            'research_summary': response,
            'source_data': use_case_data
        }

    def batch_research(
        self,
        use_cases: List[Dict[str, Any]],
        max_cases: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Research multiple use cases in batch

        Args:
            use_cases: List of use case dictionaries
            max_cases: Maximum number to process in one batch

        Returns:
            List of research summaries
        """
        research_results = []

        for use_case in use_cases[:max_cases]:
            result = self.research_use_case(use_case)
            research_results.append(result)

        return research_results

    def identify_patterns(self, research_results: List[Dict[str, Any]]) -> str:
        """
        Analyze multiple research results and identify patterns

        Args:
            research_results: List of research summaries

        Returns:
            Pattern analysis summary
        """
        # Combine all research summaries
        combined_research = "\n\n".join([
            f"**{r['use_case_name']}:**\n{r['research_summary']}"
            for r in research_results
        ])

        prompt = f"""Analyze these researched use cases and identify patterns:

{combined_research}

Identify:
1. **Common Pain Points** - What problems keep appearing?
2. **Tool Stack Patterns** - Which tools appear frequently together?
3. **Outcome Patterns** - What kinds of metrics are achievable?
4. **Complexity Clustering** - Do certain types cluster by complexity?
5. **Cross-References** - Which use cases naturally group together?
6. **Gaps** - What's missing across all these use cases?

Provide strategic insights for organizing the recipes library."""

        return self.create_message(prompt, max_tokens=4096)

    def get_context_summary(self) -> Dict[str, Any]:
        """
        Get summary of current research context

        Returns:
            Dictionary with context metrics
        """
        return {
            'total_research_items': len(self.research_context),
            'source_materials_loaded': list(self.source_materials.keys()),
            'use_cases_researched': [
                item['use_case_name'] for item in self.research_context
            ],
            'categories_covered': list(set([
                item['category'] for item in self.research_context
            ]))
        }

    def clear_context(self):
        """Clear research context (for new research session)"""
        self.research_context = []
        self.clear_history()
