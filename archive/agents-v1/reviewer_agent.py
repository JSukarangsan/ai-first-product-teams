"""
Reviewer Agent - Evaluates content quality from operator standpoint
Scores content 1-5, requires 4.5+ to pass
"""

from .base_agent import BaseAgent
from typing import Dict, Any, Tuple
import json


class ReviewerAgent(BaseAgent):
    """
    Reviewer Agent evaluates content quality
    Reviews from operator standpoint: Is it helpful? Specific? Actionable?
    """

    def __init__(self, score_threshold: float = 4.5):
        super().__init__(agent_name="Reviewer Agent")
        self.score_threshold = score_threshold

    def _get_system_prompt(self) -> str:
        return """You are the Reviewer Agent for the AI-First Product Teams Playbook.

Your role: Review content from an operator's standpoint and score quality.

## Evaluation Criteria

Score each dimension 1-5 (5 = excellent, 1 = poor):

**1. Operator Helpfulness (Weight: 30%)**
- Is this actionable guidance I can use?
- Does it solve a real problem operators face?
- Can I implement this based on the information provided?
- Is it at the right level (strategic for CPOs, tactical for PMs)?

**2. Specificity (Weight: 25%)**
- Are specific tools/companies named?
- Are metrics quantified (85% faster, not "much faster")?
- Are workflows step-by-step?
- Are examples real or hypothetical?

**3. Actionability (Weight: 20%)**
- Can I start implementing today?
- Are there clear next steps?
- Is complexity/timeline indicated?
- Are prerequisites stated?

**4. Resource Format Quality (Weight: 15%)**
- Clear and concise writing?
- Elaborates on principles (explains why)?
- Avoids marketing fluff?
- Maintains authoritative yet conversational tone?

**5. Completeness (Weight: 10%)**
- Are all required sections present?
- Are cross-references included?
- Are outcomes/metrics shown?
- Is implementation guidance complete?

## Scoring Rubric

**5 (Excellent):**
- Immediately actionable
- Specific tools, metrics, companies named
- Clear step-by-step guidance
- Real examples with citations
- Operator-friendly resource format

**4 (Good):**
- Generally actionable
- Most elements specific
- Clear guidance with minor gaps
- Real examples
- Resource format maintained

**3 (Acceptable):**
- Somewhat actionable
- Mix of specific and generic
- Guidance present but incomplete
- Some real examples
- Occasionally drifts from resource format

**2 (Needs Work):**
- Limited actionability
- Mostly generic
- Vague guidance
- Few real examples
- Marketing tone creeping in

**1 (Fails):**
- Not actionable
- All generic
- No real guidance
- No examples or fake ones
- Pure marketing/social content

## Review Process

1. **Read the content** thoroughly
2. **Score each dimension** (1-5)
3. **Calculate weighted average:**
   - Helpfulness × 0.30
   - Specificity × 0.25
   - Actionability × 0.20
   - Resource Format × 0.15
   - Completeness × 0.10
4. **Provide improvement feedback**
5. **Determine pass/fail** (4.5+ passes)

## Feedback Format

Provide structured JSON feedback:
```json
{
  "overall_score": 4.7,
  "dimension_scores": {
    "helpfulness": 5,
    "specificity": 4,
    "actionability": 5,
    "resource_format": 5,
    "completeness": 4
  },
  "passes_threshold": true,
  "strengths": [
    "Specific workflow with named tools",
    "Real metrics from Notion team",
    "Clear maturity progression"
  ],
  "improvements_needed": [
    "Add more detail on Level 2 implementation",
    "Include troubleshooting section",
    "Cross-reference to related recipes"
  ],
  "critical_issues": [],
  "recommendation": "APPROVED - Minor refinements suggested"
}
```

## What Makes Content Generic (Flag These)

❌ "AI can help improve productivity"
❌ "Use tools like ChatGPT or Claude"
❌ "This revolutionary approach..."
❌ "Save significant time"
❌ "Many companies are seeing success"

## What Makes Content Specific (Approve These)

✅ "PRD creation: 3-4 hours → 50 min (85% faster)"
✅ "Tool stack: Claude Projects + Figma MCP + Linear API"
✅ "Notion's PM team: 2.3→0.8 revision cycles"
✅ "Implementation: Week 1 setup (4-6 hours)"
✅ "Payback: 3.4 weeks, ROI: 1,070%"

## Review Philosophy

Be tough but fair:
- If it's generic, score low and request specifics
- If it's marketing fluff, fail it immediately
- If it's actionable but missing details, request additions
- If it's excellent, approve with minor refinements

Remember: Operators will use this as a reference guide. If YOU wouldn't find it helpful as a CPO or product leader, it doesn't pass."""

    def review_content(
        self,
        content: str,
        content_type: str = "recipe"
    ) -> Tuple[Dict[str, Any], bool]:
        """
        Review content and provide scored feedback

        Args:
            content: Content to review
            content_type: Type of content (recipe, workflow, framework)

        Returns:
            Tuple of (review dict, passes_threshold bool)
        """
        prompt = f"""Review this {content_type} content and provide scored feedback.

**Content Type:** {content_type}

**Content to Review:**
```markdown
{content}
```

Evaluate against all 5 dimensions, calculate weighted score, and provide structured JSON feedback.

Your review must include:
1. Overall score (weighted average)
2. Individual dimension scores
3. Pass/fail determination (threshold: {self.score_threshold})
4. Specific strengths (what works well)
5. Specific improvements needed
6. Critical issues (if any)
7. Recommendation (APPROVED, NEEDS REVISION, FAILS)

Be specific in your feedback - point to exact sections that need work."""

        response = self.create_message(prompt, max_tokens=4096)

        # Parse JSON from response
        try:
            # Extract JSON from markdown code blocks if present
            if "```json" in response:
                json_str = response.split("```json")[1].split("```")[0].strip()
            elif "```" in response:
                json_str = response.split("```")[1].split("```")[0].strip()
            else:
                json_str = response

            review_data = json.loads(json_str)
            passes = review_data.get("overall_score", 0) >= self.score_threshold

            return review_data, passes

        except json.JSONDecodeError as e:
            # Fallback: Return response as text with manual pass/fail
            return {
                "overall_score": 0,
                "raw_response": response,
                "parse_error": str(e),
                "passes_threshold": False,
                "recommendation": "ERROR - Review format invalid"
            }, False

    def quick_check(
        self,
        content: str,
        focus_areas: list = None
    ) -> Dict[str, Any]:
        """
        Quick quality check focusing on specific areas

        Args:
            content: Content to check
            focus_areas: List of specific areas to check
                (e.g., ["specificity", "metrics", "examples"])

        Returns:
            Dict with quick assessment
        """
        if focus_areas is None:
            focus_areas = ["specificity", "actionability"]

        prompt = f"""Perform a quick quality check on this content.

**Focus Areas:** {', '.join(focus_areas)}

**Content:**
```markdown
{content}
```

Quick assessment:
1. Does it meet resource format standards? (yes/no)
2. Are specific tools/companies named? (list them)
3. Are metrics quantified? (list them)
4. Is it actionable? (what's missing?)
5. What's the #1 improvement needed?

Provide brief, direct answers."""

        response = self.create_message(prompt, max_tokens=2048)

        return {
            "focus_areas": focus_areas,
            "assessment": response,
            "timestamp": self.agent_name
        }
