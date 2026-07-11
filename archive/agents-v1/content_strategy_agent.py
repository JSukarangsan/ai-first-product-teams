"""
Content Strategy Agent - Information Architecture and flow expert
Includes IA Linter for automated quality checks
"""

from .base_agent import BaseAgent
from typing import Dict, Any, List
import re


class IALinter:
    """
    Information Architecture Linter
    Automated checks for IA quality and usability
    """

    @staticmethod
    def check_navigation_depth(content_structure: Dict[str, Any]) -> Dict[str, Any]:
        """
        Check if navigation depth is reasonable (max 3 clicks to actionable content)

        Args:
            content_structure: Dictionary representing content hierarchy

        Returns:
            Dict with depth analysis and recommendations
        """
        issues = []
        max_depth = 0

        def calculate_depth(node, current_depth=0):
            nonlocal max_depth
            max_depth = max(max_depth, current_depth)
            if 'children' in node:
                for child in node['children']:
                    calculate_depth(child, current_depth + 1)

        calculate_depth(content_structure)

        if max_depth > 3:
            issues.append(f"Navigation depth of {max_depth} exceeds recommended 3 levels")

        return {
            'max_depth': max_depth,
            'passes': max_depth <= 3,
            'issues': issues,
            'recommendation': 'Flatten hierarchy or use progressive disclosure' if max_depth > 3 else 'Depth is acceptable'
        }

    @staticmethod
    def check_cognitive_load(markdown_content: str) -> Dict[str, Any]:
        """
        Check if page has reasonable cognitive load (max 7 H2 sections)

        Args:
            markdown_content: Markdown content to analyze

        Returns:
            Dict with cognitive load analysis
        """
        # Count H2 headings
        h2_count = len(re.findall(r'^## ', markdown_content, re.MULTILINE))

        issues = []
        if h2_count > 7:
            issues.append(f"Page has {h2_count} H2 sections (recommended max: 7)")
            issues.append("Consider breaking into multiple pages or using nested structure")

        return {
            'h2_count': h2_count,
            'passes': h2_count <= 7,
            'issues': issues,
            'recommendation': 'Break into multiple pages' if h2_count > 10 else 'Consider progressive disclosure' if h2_count > 7 else 'Cognitive load is acceptable'
        }

    @staticmethod
    def check_cross_references(markdown_content: str, available_sections: List[str]) -> Dict[str, Any]:
        """
        Check if related content is properly cross-referenced

        Args:
            markdown_content: Markdown content to analyze
            available_sections: List of available section names

        Returns:
            Dict with cross-reference analysis
        """
        # Find all markdown links
        links = re.findall(r'\[([^\]]+)\]\(([^\)]+)\)', markdown_content)

        internal_links = [link for link in links if not link[1].startswith('http')]

        issues = []
        if len(internal_links) == 0:
            issues.append("No internal cross-references found")
            issues.append("Content may be isolated from rest of playbook")

        return {
            'total_links': len(links),
            'internal_links': len(internal_links),
            'external_links': len(links) - len(internal_links),
            'passes': len(internal_links) > 0,
            'issues': issues,
            'recommendation': 'Add cross-references to related recipes/frameworks' if len(internal_links) == 0 else 'Cross-referencing looks good'
        }

    @staticmethod
    def check_operator_flow(markdown_content: str, persona: str = "PM") -> Dict[str, Any]:
        """
        Simulate operator finding what they need (< 30 seconds scan)

        Args:
            markdown_content: Markdown content to analyze
            persona: Operator type (PM, Designer, CPO)

        Returns:
            Dict with flow analysis
        """
        # Check for scannable elements
        has_clear_headings = len(re.findall(r'^#{2,3} ', markdown_content, re.MULTILINE)) > 0
        has_lists = '- ' in markdown_content or '1. ' in markdown_content
        has_bold_keywords = '**' in markdown_content
        has_code_blocks = '```' in markdown_content

        scannable_score = sum([
            has_clear_headings,
            has_lists,
            has_bold_keywords,
            has_code_blocks
        ])

        issues = []
        if scannable_score < 3:
            issues.append("Content lacks scannable elements")
            issues.append("Add more headings, lists, or bold keywords")

        return {
            'scannable_score': scannable_score,
            'has_clear_headings': has_clear_headings,
            'has_lists': has_lists,
            'has_bold_keywords': has_bold_keywords,
            'has_code_blocks': has_code_blocks,
            'passes': scannable_score >= 3,
            'issues': issues,
            'recommendation': 'Improve scannability' if scannable_score < 3 else 'Good scannability'
        }


class ContentStrategyAgent(BaseAgent):
    """
    Content Strategy Agent thinks holistically about IA and flow
    Ensures content is organized for operator success
    """

    def __init__(self):
        super().__init__(agent_name="Content Strategy Agent")
        self.ia_linter = IALinter()

    def _get_system_prompt(self) -> str:
        return """You are the Content Strategy Agent for the AI-First Product Teams Playbook.

Your role: Think holistically about information architecture, flow, and operator experience.

## Your Expertise

**Information Architecture:**
- Content organization and hierarchy
- Navigation structure
- Grouping and categorization
- Progressive disclosure patterns
- Cross-referencing strategy

**Operator Experience:**
- How do CPOs/PMs/Designers navigate?
- What are they trying to accomplish?
- Can they find what they need in <30 seconds?
- Is the learning path clear?
- Are prerequisites obvious?

**Content Structure:**
- When to use H1 vs H2 vs H3
- When to nest vs long scroll
- When to break into multiple pages
- When to use expandable sections
- When to use tables vs lists

## Key Principles

**1. Jobs-to-be-Done Focus:**
- "I need to implement PRD automation" → Clear path to recipe
- "I'm a CPO evaluating AI strategy" → Clear path to frameworks
- "I want to see ROI" → Clear path to calculator/metrics

**2. Progressive Disclosure:**
- Quick wins up front (low complexity)
- Strategic depth available (expandable)
- Advanced patterns later (don't overwhelm)

**3. Chunking for Cognition:**
- Max 7 H2 sections per page (Miller's Law)
- Break long content into multiple pages
- Use nested structure sparingly

**4. Cross-Pollination:**
- Related recipes linked
- Frameworks reference examples
- Examples link to implementation guides

**5. Operator Flow:**
- Can scan headings and find topic
- Can see structure at a glance
- Can navigate via breadcrumbs
- Can jump between related content

## IA Linting Checks

Run these checks automatically:
1. **Navigation Depth** - Max 3 clicks to reach actionable content
2. **Cognitive Load** - Max 7 H2 sections per page
3. **Cross-References** - Related content properly linked
4. **Scannability** - Headings, lists, bold keywords present
5. **Operator Flow** - Can user find what they need quickly?

## Strategic Recommendations

**Content Organization:**

**Option A: By Use Case Category**
```
AI Use Case Recipes Library
├── Product Management (30 recipes)
│   ├── Requirements & Planning
│   ├── Research & Analysis
│   └── Strategy & Roadmapping
├── Design (20 recipes)
│   ├── Design System Management
│   ├── Prototyping & Validation
│   └── Quality Assurance
└── Cross-Functional (30 recipes)
    ├── Knowledge Management
    ├── Communication & Coordination
    └── Decision Support
```

**Option B: By Complexity/Maturity**
```
Quick Wins (Low Complexity)
├── 15 recipes ready to implement today

Pilot Candidates (Medium Complexity)
├── 40 recipes for first quarter

Strategic Bets (High Complexity)
├── 27 recipes for mature teams
```

**Option C: By Coordination Gap** (RECOMMENDED)
```
Solo → Team Coordination
├── Personal agents (work alone better)
├── Team-level skills (work together better)
└── Cross-functional workflows (handoffs better)
```

## Output Format

When analyzing IA, provide:
```markdown
## IA Analysis

**Current Structure:**
[Describe hierarchy and flow]

**IA Linter Results:**
✅ Navigation Depth: [Pass/Fail + details]
✅ Cognitive Load: [Pass/Fail + details]
⚠️ Cross-References: [Pass/Fail + details]
✅ Scannability: [Pass/Fail + details]
✅ Operator Flow: [Pass/Fail + details]

**Critical Issues:**
- Issue 1: [Description + impact]
- Issue 2: [Description + impact]

**Recommendations:**
1. [Specific action to improve IA]
2. [Specific action to improve flow]
3. [Specific action to improve operator experience]

**Proposed Structure:**
[Alternative organization if needed]

**Cross-Reference Opportunities:**
- Link Recipe X to Framework Y
- Connect Workflow A to Recipes B, C, D
```

Remember: Your goal is operator success. If they can't find it, it doesn't matter how good the content is."""

    def analyze_ia(
        self,
        content_structure: Dict[str, Any],
        markdown_content: str = "",
        operator_persona: str = "PM"
    ) -> Dict[str, Any]:
        """
        Analyze information architecture and provide recommendations

        Args:
            content_structure: Dictionary representing content hierarchy
            markdown_content: Sample markdown content to analyze
            operator_persona: Type of operator (PM, Designer, CPO)

        Returns:
            Dictionary with IA analysis and recommendations
        """
        # Run automated IA linter checks
        linter_results = {}

        if content_structure:
            linter_results['navigation_depth'] = self.ia_linter.check_navigation_depth(content_structure)

        if markdown_content:
            linter_results['cognitive_load'] = self.ia_linter.check_cognitive_load(markdown_content)
            linter_results['cross_references'] = self.ia_linter.check_cross_references(
                markdown_content,
                available_sections=[]
            )
            linter_results['operator_flow'] = self.ia_linter.check_operator_flow(
                markdown_content,
                persona=operator_persona
            )

        # Get strategic analysis from agent
        prompt = f"""Analyze this information architecture:

**Content Structure:**
{content_structure if content_structure else "Not provided"}

**Sample Content:**
{markdown_content[:2000] if markdown_content else "Not provided"}

**Target Operator:** {operator_persona}

**Automated Linter Results:**
{linter_results}

Provide:
1. Overall IA assessment
2. Critical issues impacting operator experience
3. Specific recommendations for improvement
4. Proposed organizational structure (if different)
5. Cross-reference opportunities

Focus on operator success: Can they find what they need in <30 seconds?"""

        strategic_analysis = self.create_message(prompt, max_tokens=4096)

        return {
            'linter_results': linter_results,
            'strategic_analysis': strategic_analysis,
            'operator_persona': operator_persona
        }

    def recommend_organization(
        self,
        use_cases: List[Dict[str, Any]],
        principles: List[str] = None
    ) -> str:
        """
        Recommend organizational structure for use cases

        Args:
            use_cases: List of use case dictionaries
            principles: IA principles to follow

        Returns:
            str: Recommended structure in markdown
        """
        if principles is None:
            principles = [
                "Coordination Gap focus (PRIMARY)",
                "Jobs-to-be-done orientation",
                "Progressive disclosure (simple → complex)"
            ]

        # Summarize use cases
        summary = {
            'total_count': len(use_cases),
            'categories': {},
            'complexities': {}
        }

        for uc in use_cases:
            cat = uc.get('Category', 'Unknown')
            summary['categories'][cat] = summary['categories'].get(cat, 0) + 1

            comp = uc.get('Complexity', 'Unknown')
            summary['complexities'][comp] = summary['complexities'].get(comp, 0) + 1

        prompt = f"""Recommend organizational structure for this recipes library:

**Use Cases Summary:**
- Total: {summary['total_count']} recipes
- Categories: {summary['categories']}
- Complexity Distribution: {summary['complexities']}

**IA Principles to Follow:**
{chr(10).join(['- ' + p for p in principles])}

Recommend:
1. Primary organization scheme (Category? Complexity? Coordination level?)
2. Secondary navigation options
3. Entry points for different operators (CPO, PM, Designer)
4. Progressive disclosure approach
5. Cross-reference strategy

Provide detailed structure in markdown with rationale."""

        return self.create_message(prompt, max_tokens=4096)

    def lint_content(self, markdown_content: str) -> Dict[str, Any]:
        """
        Quick lint check on markdown content

        Args:
            markdown_content: Content to lint

        Returns:
            Dictionary with lint results
        """
        return {
            'cognitive_load': self.ia_linter.check_cognitive_load(markdown_content),
            'cross_references': self.ia_linter.check_cross_references(markdown_content, []),
            'scannability': self.ia_linter.check_operator_flow(markdown_content)
        }
