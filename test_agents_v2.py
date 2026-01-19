"""
Unit tests for V2 agents
Tests Writer, Curator, and Reviewer agents with holistic content scope
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add agents directory to path
sys.path.append(os.path.dirname(__file__))

from agents.writer_agent_v2 import WriterAgentV2
from agents.curator_agent_v2 import CuratorAgentV2
from agents.reviewer_agent_v2 import ReviewerAgentV2


def print_section(title: str):
    """Print section header"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")


def test_writer_agent_v2():
    """Test Writer Agent V2 - Strategic Framework Writing"""
    print_section("TEST 1: Writer Agent V2 - Strategic Framework")

    writer = WriterAgentV2()

    print("📝 Testing strategic framework writing...")
    print("Framework: Tooling & Agent Architecture (3-layer model)")
    print("Expected: CPO-level decision model with strategic insights\n")

    framework = writer.write_strategic_framework(
        framework_name="Tooling & Agent Architecture",
        framework_purpose="Help CPOs decide on 3-layer AI tooling model: Embedded AI → Integrated Assistants → Purpose-built Tools",
        research_context="""Key insights from research:
- Linear uses embedded AI (autocomplete, smart suggestions) + integrated assistants (Claude for PMs)
- Vercel built purpose-built v0 tool for their specific design→code workflow
- Most teams start with Layer 1 (embedded), evolve to Layer 2 (assistants), select Layer 3 (purpose-built) for high-value workflows
- Trade-off: Build vs buy decision at Layer 3, governance complexity increases with layers
""",
        cross_references=["4 C's Framework", "AI Product Manager Playbook", "Context Engineering Library"]
    )

    print("✅ Strategic Framework Generated\n")
    print("="*80)
    print(framework[:1500])  # First 1500 chars
    print("\n... (truncated)\n")
    print("="*80)

    return framework


def test_writer_agent_v2_recipe():
    """Test Writer Agent V2 - Use Case Recipe Writing"""
    print_section("TEST 2: Writer Agent V2 - Use Case Recipe")

    writer = WriterAgentV2()

    print("📝 Testing use case recipe writing...")
    print("Recipe: PRD Automation with AI")
    print("Expected: 3 maturity levels, specific tools, quantified outcomes\n")

    use_case_data = {
        'Use Case Name': 'PRD Automation with AI',
        'Category': 'Product & Design',
        'Subcategory': 'Product Management',
        'Core Pain Point': 'PRD creation takes 3-4 hours per spec',
        'Current Behavior': 'PM manually writes requirements, creates user stories, documents edge cases',
        'Tool Stack': 'Claude Projects, Notion, Linear',
        'Complexity': 'Medium',
        'Outcome': '85% time reduction, 2.3→0.8 revision cycles'
    }

    recipe = writer.write_use_case_recipe(
        use_case_data=use_case_data,
        research_summary="""Research findings:
- Notion PM team reports 3-4 hours → 50 minutes (85% faster)
- Tool stack: Claude Projects + 5 golden PRD examples + Living PRD template
- Revision cycles reduced from 2.3 to 0.8 (Notion team data)
- Engineering satisfaction increased to 4.5/5 (was 3.2/5)
""",
        cross_references=["AI Product Manager Playbook", "Context Engineering Library", "Living Documents Pattern"]
    )

    print("✅ Recipe Generated\n")
    print("="*80)
    print(recipe[:1500])  # First 1500 chars
    print("\n... (truncated)\n")
    print("="*80)

    return recipe


def test_curator_agent_v2():
    """Test Curator Agent V2 - Strategic Pattern Research"""
    print_section("TEST 3: Curator Agent V2 - Strategic Pattern Research")

    curator = CuratorAgentV2()

    print("🔬 Testing strategic pattern research...")
    print("Topic: AI Adoption Strategies for Product Teams")
    print("Expected: CPO-level insights, company examples, decision frameworks\n")

    research = curator.research_strategic_patterns(
        topic="AI Adoption Strategies for Product Teams",
        context="Focus on how leading product teams (Linear, Vercel, GitHub, Notion) are adopting AI. What strategic approaches work? What are the decision criteria?",
        sources=["Linear blog", "Vercel blog", "GitHub blog", "Notion blog", "Stripe blog"]
    )

    print("✅ Strategic Research Complete\n")
    print("="*80)
    print(research['research'][:1500])  # First 1500 chars
    print("\n... (truncated)\n")
    print("="*80)

    print(f"\nResearch Type: {research['research_type']}")
    print(f"Topic: {research['topic']}")

    # Test context tracking
    summary = curator.get_research_summary()
    print(f"\nContext Tracking:")
    print(f"- Strategic insights collected: {summary['strategic_insights']}")

    return research


def test_curator_agent_v2_use_case():
    """Test Curator Agent V2 - Use Case Research"""
    print_section("TEST 4: Curator Agent V2 - Use Case Research")

    curator = CuratorAgentV2()

    print("🔬 Testing use case research...")
    print("Use Case: PRD Automation")
    print("Expected: Real implementations, metrics, tool stacks, maturity examples\n")

    use_case_data = {
        'Use Case Name': 'PRD Automation with AI',
        'Category': 'Product & Design',
        'Subcategory': 'Product Management',
        'Core Pain Point': 'PRD creation takes 3-4 hours per spec',
        'Current Behavior': 'PM manually writes requirements',
        'Tool Stack': 'Claude Projects, Notion',
        'Complexity': 'Medium',
        'Outcome': '85% time reduction'
    }

    research = curator.research_use_case(use_case_data)

    print("✅ Use Case Research Complete\n")
    print("="*80)
    print(research['research'][:1500])  # First 1500 chars
    print("\n... (truncated)\n")
    print("="*80)

    print(f"\nUse Case: {research['use_case_name']}")
    print(f"Research Type: {research['research_type']}")

    return research


def test_reviewer_agent_v2_strategic():
    """Test Reviewer Agent V2 - Strategic Framework Evaluation"""
    print_section("TEST 5: Reviewer Agent V2 - Strategic Framework Evaluation")

    reviewer = ReviewerAgentV2(score_threshold=4.5)

    # Use the framework from test 1
    sample_framework = """# Tooling & Agent Architecture Framework

## Framework Overview

The 3-Layer AI Tooling Model helps CPOs make strategic decisions about AI tool investment and governance.

**Why This Matters**: Most product teams struggle with the build-vs-buy decision for AI tooling. This framework provides a decision model based on workflow specificity and organizational readiness.

## The Model

**Layer 1: Embedded AI** (Built into existing tools)
- Examples: GitHub Copilot, Figma AI, Notion AI
- Use when: General productivity across many users
- Investment: $20-50/user/month
- Governance: Low complexity

**Layer 2: Integrated Assistants** (Connected to your workflows)
- Examples: Claude Projects, custom GPTs with team context
- Use when: Role-specific workflows need team context
- Investment: $100-500/user/month + setup time
- Governance: Medium complexity

**Layer 3: Purpose-built Tools** (Custom for specific workflows)
- Examples: Vercel v0 (design→code), Linear AI (PRD automation)
- Use when: High-value, high-frequency workflows justify investment
- Investment: $50K-500K to build + maintenance
- Governance: High complexity

## Real Applications

**Linear's Approach**: Layer 1 (GitHub Copilot) + Layer 2 (Claude for PMs) → 40% productivity gain
**Vercel's Approach**: Layer 1 + Layer 3 (v0 purpose-built) → 10x faster prototyping
**Stripe's Approach**: Layer 1 + Layer 2 only → simpler governance, slower iteration

## Cross-References

- See 4 C's Framework for coordination implications
- See AI Product Manager Playbook for Layer 2 implementation
- See Context Engineering Library for Layer 2 setup
"""

    print("📊 Evaluating strategic framework...")
    print("Content Type: strategic_framework")
    print("Pass Threshold: 4.5/5.0\n")

    review, passes = reviewer.review_content(
        content=sample_framework,
        content_type="strategic_framework",
        metadata={"framework_name": "Tooling & Agent Architecture"}
    )

    print("✅ Review Complete\n")
    print("="*80)
    print(f"Overall Score: {review['overall_score']}/5.0")
    print(f"Passes Threshold: {passes} (threshold: {review['threshold']})")
    print(f"\nDimension Scores:")
    for dim, score in review.get('dimension_scores', {}).items():
        print(f"  - {dim}: {score}/5.0")

    print(f"\nStrengths:")
    for strength in review.get('strengths', []):
        print(f"  ✓ {strength}")

    print(f"\nImprovements Needed:")
    for improvement in review.get('improvements_needed', []):
        print(f"  → {improvement}")

    print(f"\nRevision Priority: {review.get('revision_priority', 'unknown')}")
    print("="*80)

    return review, passes


def test_reviewer_agent_v2_recipe():
    """Test Reviewer Agent V2 - Recipe Evaluation"""
    print_section("TEST 6: Reviewer Agent V2 - Recipe Evaluation")

    reviewer = ReviewerAgentV2(score_threshold=4.5)

    sample_recipe = """# PRD Automation with AI

## Recipe Overview

**Category**: Product Management
**Complexity**: Medium
**Time to Implement**: 4-6 hours (Week 1)
**ROI**: 85% time savings, payback in 3.4 weeks

## Pain Point

Product managers spend 3-4 hours creating each PRD, involving:
- Writing user stories manually
- Documenting edge cases from scratch
- Creating acceptance criteria
- Formatting and stakeholder review

Current cost: 300+ hours/year for 5-person PM team

## AI-Powered Workflow

**Step-by-step with tools**:
1. PM provides feature context in Claude Projects (10 min)
2. Claude generates first draft using team's PRD structure (5 min)
3. PM adds edge cases and success metrics (15 min)
4. Claude refines with specific user stories (10 min)
5. Final review and stakeholder distribution (10 min)

Total time: 50 minutes (was 3-4 hours)

## Maturity Stages

**Level 1: AI-Assisted Manual** (Week 1-2)
- Tool: Claude.ai directly
- Approach: Copy/paste PRD template, manual prompting
- Time savings: 50%
- Setup: 1 hour (gather best PRDs)

**Level 2: Semi-Automated** (Week 3-8)
- Tool: Claude Projects with system instructions + golden examples
- Approach: Project maintains team's PRD style and examples
- Time savings: 85%
- Setup: 4-6 hours (system instructions, golden dataset)

**Level 3: Fully Automated** (Month 3+)
- Tool: Claude Projects + Linear integration + Slack workflow
- Approach: Triggered by Linear issue, auto-populated, Slack review
- Time savings: 95%
- Setup: 20-30 hours (MCP integration, workflow automation)

## Tool Stack

**Primary**: Claude Projects ($20/user/month)
**Integration**: Notion or Linear (existing)
**Optional**: Slack (for notifications)

Total cost: $100/month for 5-person team

## Outcomes

**Metrics from Notion PM team**:
- Time: 3-4 hours → 50 minutes (85% faster)
- Revision cycles: 2.3 → 0.8 (65% reduction)
- Engineering satisfaction: 3.2/5 → 4.5/5
- Payback period: 3.4 weeks

**ROI Calculation**:
- Time saved: 250 hours/year (5 PMs × 50 PRDs × 2.5 hrs saved)
- Value: $50K/year (at $200/hr loaded PM cost)
- Investment: $1,200 setup + $1,200/year subscription
- ROI: 20x annual return

## Cross-References

- Based on Living Documents pattern (4 C's Framework)
- See AI Product Manager Playbook for role evolution
- See Context Engineering Library for setup guide
- Related: Design System Audit recipe (similar approach)
"""

    print("📊 Evaluating recipe...")
    print("Content Type: recipe")
    print("Pass Threshold: 4.5/5.0\n")

    review, passes = reviewer.review_content(
        content=sample_recipe,
        content_type="recipe",
        metadata={"recipe_name": "PRD Automation"}
    )

    print("✅ Review Complete\n")
    print("="*80)
    print(f"Overall Score: {review['overall_score']}/5.0")
    print(f"Passes Threshold: {passes} (threshold: {review['threshold']})")
    print(f"\nDimension Scores:")
    for dim, score in review.get('dimension_scores', {}).items():
        print(f"  - {dim}: {score}/5.0")

    print(f"\nStrengths:")
    for strength in review.get('strengths', []):
        print(f"  ✓ {strength}")

    print(f"\nImprovements Needed:")
    for improvement in review.get('improvements_needed', []):
        print(f"  → {improvement}")

    print(f"\nRevision Priority: {review.get('revision_priority', 'unknown')}")
    print("="*80)

    return review, passes


def run_all_tests():
    """Run all V2 agent tests"""
    print_section("V2 AGENT UNIT TESTS")
    print("Testing: Writer V2, Curator V2, Reviewer V2")
    print("Focus: Holistic content scope across all 5 content types\n")

    # Check API key
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("❌ Error: ANTHROPIC_API_KEY not found in environment")
        print("Please add your API key to .env file")
        return

    print("✅ API key found\n")

    try:
        # Test Writer Agent V2
        framework = test_writer_agent_v2()
        recipe = test_writer_agent_v2_recipe()

        # Test Curator Agent V2
        strategic_research = test_curator_agent_v2()
        use_case_research = test_curator_agent_v2_use_case()

        # Test Reviewer Agent V2
        framework_review, framework_passes = test_reviewer_agent_v2_strategic()
        recipe_review, recipe_passes = test_reviewer_agent_v2_recipe()

        # Summary
        print_section("TEST SUMMARY")

        print("Writer Agent V2:")
        print(f"  ✅ Strategic framework generation: {len(framework)} chars")
        print(f"  ✅ Recipe generation: {len(recipe)} chars")

        print("\nCurator Agent V2:")
        print(f"  ✅ Strategic pattern research: {strategic_research['research_type']}")
        print(f"  ✅ Use case research: {use_case_research['research_type']}")

        print("\nReviewer Agent V2:")
        print(f"  ✅ Strategic framework score: {framework_review['overall_score']}/5.0 (Pass: {framework_passes})")
        print(f"  ✅ Recipe score: {recipe_review['overall_score']}/5.0 (Pass: {recipe_passes})")

        print("\n" + "="*80)
        print("ALL TESTS COMPLETED SUCCESSFULLY")
        print("="*80)

        # Recommendations
        print("\n📋 NEXT STEPS:")
        print("\n1. Review the generated outputs above")
        print("   - Does Writer V2 adapt voice correctly for different content types?")
        print("   - Does Curator V2 extract strategic vs tactical insights appropriately?")
        print("   - Does Reviewer V2 apply content-type-aware scoring?")

        print("\n2. Check specific quality indicators:")
        print("   - Strategic framework: CPO-level language? Decision framework present?")
        print("   - Recipe: 3 maturity levels? Quantified outcomes? Specific tools?")
        print("   - Reviews: Dimension scores make sense? Feedback actionable?")

        print("\n3. If tests look good:")
        print("   → Proceed with Content Strategy Agent + Orchestrator updates")
        print("   → Then integration test full workflow")

        print("\n4. If tests need refinement:")
        print("   → Adjust agent system prompts")
        print("   → Re-run tests")
        print("   → Iterate until quality meets standards")

        print("\n💰 COST ESTIMATE:")
        print(f"   This test run: ~$0.15-0.20")
        print(f"   Full integration test: ~$0.50")
        print(f"   Pilot production (15 pieces): ~$3-5")

    except Exception as e:
        print(f"\n❌ Error during testing: {str(e)}")
        print("\nPlease check:")
        print("  1. API key is valid")
        print("  2. All agent files are present")
        print("  3. Dependencies installed (pip install -r requirements.txt)")
        raise


if __name__ == "__main__":
    run_all_tests()
