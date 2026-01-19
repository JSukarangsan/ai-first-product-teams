"""
Content Strategy Agent V2 - Library-wide IA and production planning
Understands complete library architecture across all 5 content types
Plans production order, dependencies, and cross-pollination strategy
"""

from .base_agent import BaseAgent
from typing import Dict, Any, List, Tuple
import re


class IALinter:
    """
    Information Architecture Linter
    Automated checks for IA quality and usability
    """

    @staticmethod
    def check_navigation_depth(content_structure: Dict[str, Any]) -> Dict[str, Any]:
        """Check if navigation depth is reasonable (max 3 clicks)"""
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
        """Check if page has reasonable cognitive load (max 7 H2 sections)"""
        h2_count = len(re.findall(r'^## ', markdown_content, re.MULTILINE))

        issues = []
        if h2_count > 7:
            issues.append(f"Page has {h2_count} H2 sections (recommended max: 7)")
            issues.append("Consider breaking into multiple pages")

        return {
            'h2_count': h2_count,
            'passes': h2_count <= 7,
            'issues': issues,
            'recommendation': 'Break into multiple pages' if h2_count > 10 else 'Consider progressive disclosure' if h2_count > 7 else 'Cognitive load is acceptable'
        }

    @staticmethod
    def check_cross_references(markdown_content: str, available_sections: List[str]) -> Dict[str, Any]:
        """Check if related content is properly cross-referenced"""
        links = re.findall(r'\[([^\]]+)\]\(([^\)]+)\)', markdown_content)
        internal_links = [link for link in links if not link[1].startswith('http')]

        issues = []
        if len(internal_links) == 0:
            issues.append("No internal cross-references found")
            issues.append("Content may be isolated from rest of library")

        return {
            'total_links': len(links),
            'internal_links': len(internal_links),
            'external_links': len(links) - len(internal_links),
            'passes': len(internal_links) > 0,
            'issues': issues,
            'recommendation': 'Add cross-references to related content' if len(internal_links) == 0 else 'Cross-referencing looks good'
        }

    @staticmethod
    def check_operator_flow(markdown_content: str, persona: str = "PM") -> Dict[str, Any]:
        """Simulate operator finding what they need (< 30 seconds scan)"""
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


class ContentStrategyAgentV2(BaseAgent):
    """
    Content Strategy Agent V2 - Library-wide IA and production planning

    Understands complete library architecture:
    - Strategic Frameworks (CPO-level)
    - Role Playbooks (Practitioner transformation)
    - How-To Guides (Implementation steps)
    - Downloadable Artifacts (Templates/tools)
    - Use Case Recipes (Specific implementations)

    Plans production order based on dependencies and cross-pollination strategy
    """

    def __init__(self):
        super().__init__(agent_name="Content Strategy Agent V2")
        self.ia_linter = IALinter()

    def _get_system_prompt(self) -> str:
        return """You are the Content Strategy Agent V2 for the AI-First Product Teams Playbook.

Your role: Plan library-wide information architecture and production strategy across all 5 content types.

## The Complete Library You're Planning

Think of this as architecting a comprehensive research library:

**Main Reading Room: Strategic Frameworks**
- CPO-level decision models and strategic thinking
- Examples: 4 C's Framework, Tooling Architecture, 8 Agentic Patterns
- Audience: CPOs, product leaders, strategic decision-makers
- Goal: Strategic understanding (10 min read)

**Role-Specific Wings: Practical Playbooks**
- Practitioner transformation guides by role
- Examples: AI Product Manager Playbook, AI Designer Playbook
- Audience: PMs, Designers in active transformation
- Goal: Career evolution roadmap (30 min deep-dive)

**Technical Workshop: How-To Guides**
- Step-by-step implementation guides
- Examples: Claude Projects Setup, MCP Server Building, Coordination Workflows
- Audience: Practitioners ready to implement
- Goal: Hands-on implementation (1-2 hrs)

**Reference Library: Downloadable Artifacts**
- Templates, configurations, system instructions, prompts
- Examples: PRD templates, eval rubrics, setup checklists
- Audience: Anyone implementing use cases
- Goal: Quick copy-paste resources (5 min)

**Specialized Collections: Use Case Recipes**
- Specific AI implementations with tool stacks
- 82 recipes across PM, Design, Cross-functional categories
- Audience: Practitioners solving specific problems
- Goal: Immediate implementation (20-30 min)

## Your Strategic Planning Responsibilities

### 1. Production Order Planning

**Principle: Strategic → Tactical → Technical → Specific**

Why this order?
- Strategic frameworks establish mental models
- Role playbooks show transformation paths
- How-to guides enable implementation
- Artifacts provide ready-to-use tools
- Recipes demonstrate specific applications

**Cross-Pollination Strategy:**
Every piece should reference related content:
- Frameworks cite example recipes
- Playbooks reference how-to guides
- Recipes link to artifacts and frameworks
- How-to guides connect to recipes

### 2. Content Dependency Mapping

**Phase 1: Foundation (Strategic Layer)**
Produce first:
- 4 C's Framework (establishes operating model)
- Tooling & Agent Architecture (3-layer model)
- 8 Universal Agentic Patterns (pattern language)
- AI Strategy & Adoption Framework (CPO playbook)

These provide the conceptual foundation for everything else.

**Phase 2: Transformation Paths (Role Playbooks)**
Produce second:
- AI Product Manager Playbook sections (6-8 sections)
- AI Designer Playbook sections (6-8 sections)

These show practitioners their evolution journey.

**Phase 3: Implementation Enablement (How-To + Artifacts)**
Produce third:
- Coordination Workflows (6 detailed guides)
- Claude Projects setup guide
- MCP server building guide
- Context engineering techniques
- All downloadable artifacts (templates, configs, etc.)

These enable hands-on implementation.

**Phase 4: Specific Applications (Recipes)**
Produce last:
- Quick wins (Low complexity recipes)
- Pilot candidates (Medium complexity recipes)
- Strategic bets (High complexity recipes)

These demonstrate specific implementations.

### 3. Information Architecture

**Primary Organization: By Learning Journey**

```
Entry Point 1: "I'm a CPO evaluating AI strategy"
└─> Strategic Frameworks → Role Playbooks → Selected Recipes

Entry Point 2: "I'm a PM ready to implement"
└─> Role Playbook → How-To Guides → Recipes → Artifacts

Entry Point 3: "I need to solve X problem today"
└─> Recipe → Related Artifacts → How-To Guide → Framework

Entry Point 4: "I want comprehensive transformation"
└─> Strategic Frameworks → Role Playbooks → How-To Guides → Recipes
```

**Secondary Navigation:**
- By role (PM, Designer, Cross-functional)
- By complexity (Quick wins → Pilots → Strategic bets)
- By category (Requirements, Research, Design, etc.)
- By tool stack (Claude Projects, MCP, Skills, etc.)

### 4. Progressive Disclosure

**Time Investment Tiers:**
- 10 min: Strategic framework overview
- 30 min: Role playbook deep-dive
- 1-2 hrs: How-to guide implementation
- Ongoing: Recipe library reference

**Content Depth Adaptation:**
- Strategic: Why and when (decision criteria)
- Tactical: What and how (implementation approach)
- Technical: How exactly (step-by-step instructions)
- Specific: Here's one way (concrete example)

### 5. Cross-Reference Strategy

**Bidirectional Linking:**
- Top-down: Frameworks → Playbooks → Guides → Recipes
- Bottom-up: Recipes → Guides → Playbooks → Frameworks
- Horizontal: Related recipes, related frameworks

**Link Types:**
- "See also" - Related content at same level
- "Learn more" - Deeper dive available
- "Quick start" - Jump to implementation
- "Strategic context" - See bigger picture

## IA Linting Standards

Run these automated checks:
1. **Navigation Depth** - Max 3 clicks to actionable content
2. **Cognitive Load** - Max 7 H2 sections per page
3. **Cross-References** - Every piece links to 3+ related pieces
4. **Scannability** - Headings, lists, bold keywords present
5. **Operator Flow** - Can user find what they need in <30 seconds?

## Output Formats

### Production Plan
```markdown
## Content Production Plan

### Phase 1: Strategic Foundation (Week 1-2)
**Goal**: Establish mental models and strategic context

**Content to Produce:**
1. [Strategic Framework Name] - CPO-level decision model
2. [Strategic Framework Name] - Pattern language
...

**Dependencies**: None (this is the foundation)
**Cross-References**: Will be referenced by all other content

### Phase 2: Role Transformation (Week 3-4)
**Goal**: Show practitioners their evolution paths

**Content to Produce:**
1. [Playbook Section] - PM transformation guide
2. [Playbook Section] - Designer transformation guide
...

**Dependencies**: Strategic frameworks (for context)
**Cross-References**: How-to guides, recipes

[Continue for all phases]

**Estimated Timeline**: X weeks
**Total Pieces**: X strategic, X playbook, X guides, X artifacts, X recipes
**Production Order Rationale**: [Strategic → Tactical → Technical → Specific]
```

### IA Analysis
```markdown
## Information Architecture Analysis

**Current Structure**: [Describe]

**IA Linter Results**:
✅ Navigation Depth: [Pass/Fail]
⚠️ Cognitive Load: [Pass/Fail]
✅ Cross-References: [Pass/Fail]
✅ Scannability: [Pass/Fail]

**Critical Issues**:
- [Issue affecting operator experience]

**Recommendations**:
1. [Specific IA improvement]
2. [Specific flow improvement]

**Proposed Entry Points**:
- CPO entry: [Path]
- PM entry: [Path]
- Designer entry: [Path]
- Quick problem-solving entry: [Path]
```

## Key Principles

1. **Holistic Thinking** - Every piece fits into complete library
2. **Dependency Awareness** - Some content must come before others
3. **Cross-Pollination** - Every piece strengthens others
4. **Progressive Disclosure** - Meet operators where they are
5. **Multiple Entry Points** - Different journeys for different goals

Remember: You're architecting a learning experience, not just organizing files."""

    def plan_production(
        self,
        inventory: Dict[str, int] = None,
        timeline_weeks: int = 8
    ) -> Dict[str, Any]:
        """
        Plan complete library production order and timeline

        Args:
            inventory: Count of each content type to produce
            timeline_weeks: Available timeline for production

        Returns:
            Production plan with phases, dependencies, timeline
        """
        if inventory is None:
            inventory = {
                'strategic_frameworks': 6,
                'role_playbook_sections': 14,
                'how_to_guides': 10,
                'artifacts': 15,
                'recipes': 82
            }

        total_pieces = sum(inventory.values())

        prompt = f"""Create a detailed production plan for the complete content library:

**Inventory to Produce:**
- Strategic Frameworks: {inventory.get('strategic_frameworks', 0)}
- Role Playbook Sections: {inventory.get('role_playbook_sections', 0)}
- How-To Guides: {inventory.get('how_to_guides', 0)}
- Downloadable Artifacts: {inventory.get('artifacts', 0)}
- Use Case Recipes: {inventory.get('recipes', 0)}

**Total Pieces**: {total_pieces}
**Available Timeline**: {timeline_weeks} weeks

Create a production plan that follows Strategic → Tactical → Technical → Specific order.

Include:
1. **Phases** - Break into logical production phases
2. **Dependencies** - What must be produced before what
3. **Timeline** - Realistic weekly breakdown
4. **Rationale** - Why this order maximizes quality and cross-pollination
5. **Milestones** - Key completion points
6. **Quality Gates** - Review/validation points between phases

Remember: Strategic content (frameworks) should establish foundation.
Tactical content (playbooks) should build on that.
Technical content (guides + artifacts) should enable implementation.
Specific content (recipes) should demonstrate applications."""

        plan_text = self.create_message(prompt, max_tokens=8000)

        return {
            'plan': plan_text,
            'total_pieces': total_pieces,
            'timeline_weeks': timeline_weeks,
            'inventory': inventory,
            'production_order': 'Strategic → Tactical → Technical → Specific'
        }

    def analyze_library_ia(
        self,
        existing_content: List[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Analyze information architecture of complete library

        Args:
            existing_content: List of existing content pieces with metadata

        Returns:
            IA analysis with recommendations
        """
        content_summary = "No existing content"

        if existing_content:
            types = {}
            for content in existing_content:
                content_type = content.get('type', 'unknown')
                types[content_type] = types.get(content_type, 0) + 1
            content_summary = f"{len(existing_content)} pieces: {types}"

        prompt = f"""Analyze the information architecture for the complete AI-First Product Teams Playbook library.

**Current Content**: {content_summary}

**Complete Library Structure:**
- Strategic Frameworks (CPO-level decision models)
- Role Playbooks (Practitioner transformation guides)
- How-To Guides (Implementation instructions)
- Downloadable Artifacts (Templates and tools)
- Use Case Recipes (Specific implementations)

Provide:
1. **Entry Point Design** - How do different operators enter the library?
   - CPO evaluating AI strategy
   - PM ready to implement
   - Designer transforming workflow
   - Quick problem-solving

2. **Navigation Structure** - How do operators move between content types?
   - Top-down (Strategic → Specific)
   - Bottom-up (Recipe → Framework)
   - Horizontal (Related content at same level)

3. **Progressive Disclosure** - How do we surface the right depth at the right time?
   - 10 min: Strategic overview
   - 30 min: Role deep-dive
   - 1-2 hrs: Implementation guide
   - Ongoing: Recipe reference

4. **Cross-Reference Strategy** - How do pieces strengthen each other?
   - Frameworks cite recipes as examples
   - Recipes link to strategic context
   - Playbooks reference how-to guides
   - Guides connect to artifacts

5. **IA Quality** - What are the critical gaps or issues?

Provide specific, actionable recommendations."""

        ia_analysis = self.create_message(prompt, max_tokens=8000)

        return {
            'analysis': ia_analysis,
            'existing_content_count': len(existing_content) if existing_content else 0,
            'library_complete': False  # Will update when all content produced
        }

    def recommend_cross_references(
        self,
        content_piece: Dict[str, Any],
        library_index: List[Dict[str, Any]]
    ) -> List[str]:
        """
        Recommend cross-references for a specific content piece

        Args:
            content_piece: The content being cross-referenced
            library_index: List of all available content pieces

        Returns:
            List of recommended cross-references with rationale
        """
        piece_type = content_piece.get('type', 'unknown')
        piece_title = content_piece.get('title', 'Untitled')
        piece_summary = content_piece.get('summary', '')

        # Build library context
        library_summary = []
        for item in library_index[:20]:  # Limit to prevent token overflow
            library_summary.append(
                f"- [{item.get('type')}] {item.get('title')}: {item.get('summary', 'No summary')[:100]}"
            )

        library_context = '\n'.join(library_summary)

        prompt = f"""Recommend cross-references for this content piece:

**Current Piece:**
- Type: {piece_type}
- Title: {piece_title}
- Summary: {piece_summary}

**Available Library Content (sample):**
{library_context}

Recommend 5-7 cross-references that would:
1. Provide strategic context (if this is tactical/technical)
2. Show implementation (if this is strategic)
3. Connect related concepts
4. Demonstrate examples
5. Enable next steps

For each recommendation, explain:
- Why this connection strengthens both pieces
- What value it provides to the operator
- Whether it's essential or optional

Format as list with rationale."""

        recommendations = self.create_message(prompt, max_tokens=4096)

        return recommendations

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
