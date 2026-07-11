#!/usr/bin/env python3
"""
Test Script for Agent System
Produces sample recipes to validate the evaluator loop
"""

import os
from dotenv import load_dotenv
from agents import AgentOrchestrator, CuratorAgent
from agents.quality_dashboard import ContentQualityDashboard

# Load environment variables
load_dotenv()


def test_single_recipe():
    """Test producing a single recipe"""
    print("\n" + "="*60)
    print("🧪 TEST: Single Recipe Production")
    print("="*60 + "\n")

    # Sample use case data
    use_case = {
        'Use Case Name': 'PRD Automation with AI',
        'Category': 'Product & Design',
        'Subcategory': 'Product Management',
        'Core Pain Point': 'Writing comprehensive PRDs takes 3-4 hours of PM time',
        'Current Behavior': 'PM manually writes requirements, user stories, acceptance criteria, edge cases',
        'Tool Stack': 'Claude Projects, Linear API, Notion API',
        'Complexity': 'Medium',
        'Outcome': '85% time reduction (3-4 hours → 50 minutes), 2.3→0.8 revision cycles',
        'Citation': 'Notion Product Team experience',
        'Short Description': 'Automated PRD generation using Claude with team-specific templates and golden examples'
    }

    # Create orchestrator
    orchestrator = AgentOrchestrator(score_threshold=4.5, max_revisions=3)

    # Produce recipe
    result = orchestrator.produce_recipe(
        use_case_data=use_case,
        golden_examples="",  # Would normally include examples here
        verbose=True
    )

    # Print result
    print("\n" + "="*60)
    print("📊 RESULT SUMMARY")
    print("="*60 + "\n")
    print(f"Recipe: {result['recipe_name']}")
    print(f"Final Score: {result['final_score']:.2f}/5.0")
    print(f"Revision Cycles: {result['revision_count']}")
    print(f"\n--- FINAL CONTENT ---\n")
    print(result['final_content'][:500] + "..." if len(result['final_content']) > 500 else result['final_content'])

    return result


def test_batch_production():
    """Test batch production with CSV data"""
    print("\n" + "="*60)
    print("🧪 TEST: Batch Production from CSV")
    print("="*60 + "\n")

    # Load CSV data
    csv_path = os.getenv('CSV_DATA_PATH', '/Users/jonsukarangsan/Downloads/AI Use Cases Merged (2).csv')

    curator = CuratorAgent()
    use_cases = curator.load_csv_data(
        csv_path=csv_path,
        filters={'Category': ['Product & Design']}
    )

    print(f"📚 Loaded {len(use_cases)} use cases from CSV\n")

    # Test with first 3 use cases
    sample_cases = use_cases[:3]

    orchestrator = AgentOrchestrator(score_threshold=4.5, max_revisions=3)

    results = orchestrator.batch_produce(
        use_cases=sample_cases,
        golden_examples="",  # Would normally include examples
        output_dir="./output/recipes",
        verbose=True
    )

    # Get metrics
    metrics = orchestrator.get_metrics()

    print("\n" + "="*60)
    print("📊 BATCH METRICS")
    print("="*60 + "\n")
    print(f"Total Recipes: {metrics['recipes_produced']}")
    print(f"Avg Score: {metrics['calculated_avg_score']:.2f}/5.0")
    print(f"Avg Revisions: {metrics['avg_revisions_per_recipe']:.2f}")

    return results, metrics


def test_quality_dashboard():
    """Test quality dashboard functionality"""
    print("\n" + "="*60)
    print("🧪 TEST: Quality Dashboard")
    print("="*60 + "\n")

    # Run batch production first
    results, _ = test_batch_production()

    # Create dashboard
    dashboard = ContentQualityDashboard()

    # Log results
    dashboard.log_production_run(
        results=results,
        run_metadata={'test_run': True, 'sample_size': 3}
    )

    # Generate report
    report = dashboard.generate_weekly_report()

    print("\n--- QUALITY REPORT ---\n")
    print(report)

    # Export dashboard
    dashboard_path = dashboard.export_dashboard()
    print(f"\n📊 Dashboard exported: {dashboard_path}")

    return dashboard


def test_ia_linter():
    """Test IA Linter functionality"""
    print("\n" + "="*60)
    print("🧪 TEST: IA Linter")
    print("="*60 + "\n")

    from agents.content_strategy_agent import ContentStrategyAgent

    # Sample markdown content
    sample_content = """# AI Use Case Recipe: PRD Automation

## Pain Point

Writing comprehensive PRDs takes 3-4 hours of PM time.

## AI-Powered Workflow

**Level 1: AI-Assisted Manual**
1. PM provides feature context
2. Claude generates first draft
3. PM refines with specifics

**Level 2: Semi-Automated**
1. Trigger /write-prd skill
2. Automated draft with team templates
3. PM review and approval

## Tool Stack

- Claude Projects
- Linear API
- Notion API

## Outcomes

85% time reduction (3-4 hours → 50 minutes)
"""

    agent = ContentStrategyAgent()

    lint_results = agent.lint_content(sample_content)

    print("IA Linter Results:\n")
    print(f"✅ Cognitive Load: {lint_results['cognitive_load']['passes']}")
    print(f"   H2 Count: {lint_results['cognitive_load']['h2_count']}")
    print(f"   Recommendation: {lint_results['cognitive_load']['recommendation']}\n")

    print(f"✅ Cross-References: {lint_results['cross_references']['passes']}")
    print(f"   Internal Links: {lint_results['cross_references']['internal_links']}")
    print(f"   Recommendation: {lint_results['cross_references']['recommendation']}\n")

    print(f"✅ Scannability: {lint_results['scannability']['passes']}")
    print(f"   Score: {lint_results['scannability']['scannable_score']}/4")
    print(f"   Recommendation: {lint_results['scannability']['recommendation']}\n")

    return lint_results


def main():
    """Run all tests"""
    print("\n" + "#"*60)
    print("#  AI-First Product Teams Playbook - Agent System Tests")
    print("#"*60 + "\n")

    # Check API key
    if not os.getenv('ANTHROPIC_API_KEY'):
        print("❌ ERROR: ANTHROPIC_API_KEY not found in environment")
        print("   Please create .env file with your API key\n")
        return

    print("✅ API key found\n")

    # Run tests
    try:
        # Test 1: Single recipe
        print("\n🔬 Running Test 1: Single Recipe Production")
        single_result = test_single_recipe()

        # Test 2: IA Linter (doesn't use API)
        print("\n🔬 Running Test 2: IA Linter")
        lint_results = test_ia_linter()

        # Test 3: Batch production (commented out by default to save API usage)
        # Uncomment to test:
        # print("\n🔬 Running Test 3: Batch Production")
        # batch_results, metrics = test_batch_production()

        # Test 4: Quality dashboard
        # print("\n🔬 Running Test 4: Quality Dashboard")
        # dashboard = test_quality_dashboard()

        print("\n" + "="*60)
        print("✅ ALL TESTS COMPLETE")
        print("="*60 + "\n")

    except Exception as e:
        print(f"\n❌ TEST FAILED: {str(e)}\n")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
