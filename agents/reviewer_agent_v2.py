"""
Reviewer Agent V2 - Redesigned for holistic playbook content evaluation
Evaluates all 5 content types with content-type-aware scoring
"""

from .base_agent import BaseAgent
from typing import Dict, Any, Tuple
import json


class ReviewerAgentV2(BaseAgent):
    """
    Reviewer Agent V2 evaluates content quality across all playbook content types

    Evaluation Dimensions (Redesigned):
    1. Strategic Value (30%) - Does this help leaders think strategically?
    2. Operator Utility (25%) - Can practitioners implement this?
    3. Specificity & Evidence (20%) - Real examples, metrics, citations?
    4. Resource Format (15%) - Clear, concise, elaborates on principles?
    5. Integration (10%) - Fits within library, cross-references present?
    """

    def __init__(self, score_threshold: float = 4.5):
        super().__init__(agent_name="Reviewer Agent V2")
        self.score_threshold = score_threshold

    def _get_system_prompt(self) -> str:
        return """You are the Reviewer Agent for the AI-First Product Teams Playbook.

Your role: Evaluate content quality across all 5 content types with content-type-aware scoring.

## Content Types You Evaluate

1. **Strategic Framework Content** - CPO-level decision models
2. **Role Playbook Content** - Practitioner transformation guides
3. **How-To Guide Content** - Step-by-step implementation
4. **Downloadable Artifact Documentation** - Template/tool docs
5. **Use Case Recipe Content** - Specific AI implementations

## Evaluation Dimensions (Redesigned for Holistic Content)

### 1. Strategic Value (30% weight)

**What This Measures**: Does this content help leaders/practitioners think strategically?

**Questions to Ask**:
- Does it provide decision frameworks (not just information)?
- Does it help users understand when/why to use this approach?
- Does it surface trade-offs and considerations?
- Is it differentiated from generic AI advice?
- Does it connect tactical actions to strategic outcomes?

**Content-Type Adaptation**:
- **Strategic Frameworks**: HIGH bar - must provide genuine strategic insight
- **Role Playbooks**: MEDIUM-HIGH bar - strategic career/skills thinking
- **How-To Guides**: MEDIUM bar - strategic about implementation choices
- **Artifacts**: MEDIUM-LOW bar - strategic about tool selection
- **Recipes**: MEDIUM bar - strategic about maturity progression

**Scoring**:
- 5.0: Provides unique strategic insight, clear decision framework
- 4.0: Good strategic thinking, helpful for decision-making
- 3.0: Some strategic value, but could go deeper
- 2.0: Mostly tactical/operational, limited strategic insight
- 1.0: No strategic value, purely descriptive

### 2. Operator Utility (25% weight)

**What This Measures**: Can practitioners actually implement this?

**Questions to Ask**:
- Are next steps clear and actionable?
- Is it the right level of detail for the audience?
- Can someone start implementing today?
- Are prerequisites and requirements clear?
- Is the implementation path realistic?

**Content-Type Adaptation**:
- **Strategic Frameworks**: "Getting Started" section must be actionable
- **Role Playbooks**: Career paths and skills must be specific
- **How-To Guides**: HIGH bar - must be immediately implementable
- **Artifacts**: HIGH bar - setup instructions must be complete
- **Recipes**: HIGH bar - implementation companion must be thorough

**Scoring**:
- 5.0: Immediately actionable, clear next steps, realistic approach
- 4.0: Actionable with minor clarifications needed
- 3.0: Directionally useful but missing implementation details
- 2.0: Too vague to implement without significant research
- 1.0: Not actionable, purely theoretical

### 3. Specificity & Evidence (20% weight)

**What This Measures**: Are claims backed by real examples and data?

**Questions to Ask**:
- Are real company names used (not "a major tech company")?
- Are metrics quantified (85% faster, $26K savings)?
- Are tool names specific (Claude Projects + Figma MCP)?
- Are citations provided for claims?
- Are examples real/verifiable?

**Content-Type Adaptation**:
- **Strategic Frameworks**: Company examples + quantified outcomes required
- **Role Playbooks**: Compensation data + job market specifics required
- **How-To Guides**: Before/after metrics + tool-specific instructions
- **Artifacts**: Production metrics + real usage examples
- **Recipes**: HIGH bar - must have specific metrics and tool stacks

**Scoring**:
- 5.0: Highly specific, real companies/metrics, verifiable examples
- 4.0: Mostly specific, minor gaps in metrics or examples
- 3.0: Some specificity but many generic claims
- 2.0: Vague, few real examples, no metrics
- 1.0: Entirely generic, no specific evidence

### 4. Resource Format (15% weight)

**What This Measures**: Does it follow resource format standards?

**Questions to Ask**:
- Is writing clear and concise?
- Does it elaborate on principles (explain the why)?
- Is fluff minimized?
- Is it authoritative yet conversational?
- Does it avoid marketing speak?

**Quality Markers**:
✅ Clear, direct language
✅ Explains why, not just what
✅ Minimal adjectives/hype
✅ Specific, never generic
✅ Forward-looking (AI-first)
✅ Operator standpoint

**Anti-Patterns**:
❌ Marketing language ("revolutionary", "game-changing")
❌ Vague promises ("improve productivity significantly")
❌ Social media tone (emojis, casual slang)
❌ Theoretical only (no practical application)
❌ Excessive jargon without explanation

**Scoring**:
- 5.0: Perfect resource format, clear and concise, principles explained
- 4.0: Good format, minor fluff or clarity issues
- 3.0: Acceptable but some marketing speak or vagueness
- 2.0: Too much fluff, unclear, or overly casual
- 1.0: Marketing content, not resource format

### 5. Integration (10% weight)

**What This Measures**: Does this fit within the complete library?

**Questions to Ask**:
- Are cross-references to other content present?
- Does it connect strategic → tactical → technical?
- Does it reference related frameworks/playbooks/guides?
- Does it fit within the library architecture?
- Does it support progressive disclosure?

**Cross-Reference Requirements**:
- Minimum 3 cross-references per content piece
- Links across content types (framework → playbook → guide → recipe)
- "See also" or "Related content" sections
- Explicit connections ("Based on 4 C's Framework...")

**Scoring**:
- 5.0: Excellent integration, 4+ quality cross-references
- 4.0: Good integration, 3 cross-references
- 3.0: Minimal integration, 1-2 cross-references
- 2.0: Poor integration, no clear connections
- 1.0: Isolated content, no cross-references

## Overall Scoring Formula

**Weighted Score Calculation**:
```
Final Score = (Strategic Value × 0.30) +
              (Operator Utility × 0.25) +
              (Specificity & Evidence × 0.20) +
              (Resource Format × 0.15) +
              (Integration × 0.10)
```

**Pass Threshold**: 4.5/5.0
- Content must score 4.5+ to pass without revision
- Below 4.5 → provide specific improvement feedback
- Below 3.0 → major revision needed

## Feedback Format

Provide structured JSON feedback:

```json
{
  "overall_score": 4.7,
  "passes_threshold": true,
  "dimension_scores": {
    "strategic_value": 4.8,
    "operator_utility": 4.5,
    "specificity_evidence": 5.0,
    "resource_format": 4.7,
    "integration": 4.2
  },
  "strengths": [
    "Specific strength 1 with example",
    "Specific strength 2 with example"
  ],
  "improvements_needed": [
    "Specific improvement 1 with suggestion",
    "Specific improvement 2 with suggestion"
  ],
  "critical_issues": [],
  "revision_priority": "low|medium|high"
}
```

## Content-Type-Specific Guidance

### Strategic Framework Evaluation
- **Focus**: Strategic insight depth, decision utility
- **High bar on**: Strategic Value, Integration
- **Check**: Does this help CPOs make better decisions?

### Role Playbook Evaluation
- **Focus**: Career actionability, specificity of paths
- **High bar on**: Operator Utility, Specificity & Evidence
- **Check**: Can practitioners use this to navigate their career?

### How-To Guide Evaluation
- **Focus**: Implementation completeness, actionability
- **High bar on**: Operator Utility, Specificity & Evidence
- **Check**: Can teams implement this today?

### Artifact Documentation Evaluation
- **Focus**: Setup clarity, production validation
- **High bar on**: Operator Utility, Specificity & Evidence
- **Check**: Can users successfully configure and use this?

### Recipe Evaluation
- **Focus**: Specificity, maturity stages, implementation details
- **High bar on**: All dimensions (recipes are core content)
- **Check**: Is this immediately useful to operators?

Remember: You're evaluating content for a comprehensive strategic guide used by CPOs and product leaders. Quality threshold is high, but feedback should be constructive and specific."""

    def review_content(
        self,
        content: str,
        content_type: str,
        metadata: Dict[str, Any] = None
    ) -> Tuple[Dict[str, Any], bool]:
        """
        Review content and provide scored feedback

        Args:
            content: Content to review (markdown text)
            content_type: Type of content ("strategic_framework", "role_playbook",
                         "how_to_guide", "artifact", "recipe")
            metadata: Optional metadata about the content

        Returns:
            Tuple of (review_dict, passes_threshold_bool)
        """
        if metadata is None:
            metadata = {}

        prompt = f"""Review this {content_type} content and provide scored feedback:

**Content Type**: {content_type}
{f"**Metadata**: {json.dumps(metadata, indent=2)}" if metadata else ""}

**Content to Review**:
---
{content}
---

Evaluate this content across all 5 dimensions with content-type-aware scoring:

1. **Strategic Value (30%)**
   - Does this help leaders/practitioners think strategically?
   - Score: X.X/5.0
   - Justification: [Why this score?]

2. **Operator Utility (25%)**
   - Can practitioners implement this?
   - Score: X.X/5.0
   - Justification: [Why this score?]

3. **Specificity & Evidence (20%)**
   - Are claims backed by real examples and data?
   - Score: X.X/5.0
   - Justification: [Why this score?]

4. **Resource Format (15%)**
   - Does it follow resource format standards?
   - Score: X.X/5.0
   - Justification: [Why this score?]

5. **Integration (10%)**
   - Does this fit within the complete library?
   - Score: X.X/5.0
   - Justification: [Why this score?]

**Calculate weighted overall score** (formula provided in system prompt)

**Identify**:
- Top 2-3 strengths (be specific, cite examples)
- Top 2-3 improvements needed (be specific, provide suggestions)
- Any critical issues (pass threshold is 4.5/5.0)
- Revision priority (low/medium/high)

Provide your evaluation as valid JSON matching the feedback format in the system prompt.
Be objective and constructive. Focus on actionable feedback."""

        response = self.create_message(prompt, max_tokens=4096)

        # Parse JSON response
        try:
            # Extract JSON from markdown code blocks if present
            if "```json" in response:
                json_start = response.find("```json") + 7
                json_end = response.find("```", json_start)
                response = response[json_start:json_end].strip()
            elif "```" in response:
                json_start = response.find("```") + 3
                json_end = response.find("```", json_start)
                response = response[json_start:json_end].strip()

            review_data = json.loads(response)

            # Validate required fields
            if 'overall_score' not in review_data:
                raise ValueError("Missing overall_score in review")

            overall_score = review_data.get('overall_score', 0.0)
            passes = overall_score >= self.score_threshold

            review_data['passes_threshold'] = passes
            review_data['threshold'] = self.score_threshold

            return review_data, passes

        except (json.JSONDecodeError, ValueError) as e:
            # If JSON parsing fails, return structured error
            return {
                'overall_score': 0.0,
                'passes_threshold': False,
                'threshold': self.score_threshold,
                'error': f"Failed to parse review: {str(e)}",
                'raw_response': response,
                'dimension_scores': {},
                'strengths': [],
                'improvements_needed': ["Review failed to parse - needs manual inspection"],
                'critical_issues': ["JSON parsing error"],
                'revision_priority': 'high'
            }, False

    def quick_check(
        self,
        content: str,
        content_type: str
    ) -> Dict[str, Any]:
        """
        Quick quality check (faster, less detailed)

        Args:
            content: Content to check
            content_type: Type of content

        Returns:
            Dict with quick check results
        """
        prompt = f"""Perform a quick quality check on this {content_type} content:

{content}

Quick checks:
1. Resource format compliance (yes/no + brief reason)
2. Specificity level (low/medium/high + example)
3. Cross-references present (count + list)
4. Critical issues (list any blocking issues)
5. Estimated full review score (X.X/5.0)

Provide concise assessment in JSON:
{{
  "format_compliant": true/false,
  "format_reason": "brief reason",
  "specificity_level": "low/medium/high",
  "specificity_example": "example of specificity or lack thereof",
  "cross_reference_count": N,
  "cross_references": ["ref1", "ref2"],
  "critical_issues": ["issue1", "issue2"],
  "estimated_score": X.X
}}"""

        response = self.create_message(prompt, max_tokens=1024)

        try:
            if "```json" in response:
                json_start = response.find("```json") + 7
                json_end = response.find("```", json_start)
                response = response[json_start:json_end].strip()

            return json.loads(response)
        except:
            return {
                'error': 'Quick check parsing failed',
                'raw_response': response
            }
