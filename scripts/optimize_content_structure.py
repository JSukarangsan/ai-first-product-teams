#!/usr/bin/env python3
"""
Content Structure Optimization Script
Uses Content Strategy Agent V2 and Curator Agent V2 to analyze and optimize outlines
"""

import sys
import os
from pathlib import Path
import json

# Add parent directory to path for agent imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.orchestrator_v2 import AgentOrchestratorV2
from agents.content_strategy_agent_v2 import ContentStrategyAgentV2
from agents.curator_agent_v2 import CuratorAgentV2
from agents.reviewer_agent_v2 import ReviewerAgentV2


def load_existing_outlines(outlines_dir: str) -> list:
    """Load all existing outline files"""
    outlines_path = Path(outlines_dir)
    outlines = []

    for outline_file in outlines_path.glob("*.md"):
        with open(outline_file, 'r') as f:
            content = f.read()
            outlines.append({
                'filename': outline_file.name,
                'path': str(outline_file),
                'content': content,
                'title': outline_file.stem.replace('-', ' ').title()
            })

    return outlines


def main():
    print("=" * 80)
    print("🎯 AI-First Product Teams Playbook - Content Structure Optimization")
    print("=" * 80)
    print()

    # Initialize agents
    print("🔧 Initializing agents...")
    orchestrator = AgentOrchestratorV2(score_threshold=4.5, max_revisions=2)
    content_strategy = ContentStrategyAgentV2()
    curator = CuratorAgentV2()
    reviewer = ReviewerAgentV2()
    print("✅ Agents initialized\n")

    # Load existing outlines
    outlines_dir = "content-drafts/outlines"
    print(f"📁 Loading existing outlines from {outlines_dir}...")
    existing_outlines = load_existing_outlines(outlines_dir)
    print(f"✅ Loaded {len(existing_outlines)} outlines:\n")
    for outline in existing_outlines:
        print(f"   - {outline['title']}")
    print()

    # Phase 1: IA Analysis
    print("=" * 80)
    print("PHASE 1: Information Architecture Analysis")
    print("=" * 80)
    print()

    # Build existing content summary for IA analysis
    existing_content = []
    for outline in existing_outlines:
        existing_content.append({
            'type': 'outline',
            'title': outline['title'],
            'summary': f"Outline for {outline['title']}",
            'content': outline['content'][:500]  # First 500 chars
        })

    print("🔍 Content Strategy Agent analyzing library IA...")
    ia_analysis = content_strategy.analyze_library_ia(existing_content=existing_content)
    print(f"✅ IA Analysis complete\n")

    # Save IA analysis
    ia_report_path = "content-drafts/IA_ANALYSIS_REPORT.md"
    with open(ia_report_path, 'w') as f:
        f.write("# Information Architecture Analysis Report\n\n")
        f.write(ia_analysis['analysis'])
        f.write(f"\n\n**Existing Content Count**: {ia_analysis['existing_content_count']}\n")
        f.write(f"**Library Complete**: {ia_analysis['library_complete']}\n")
    print(f"📄 IA analysis saved to {ia_report_path}\n")

    # Phase 2: Gap Identification
    print("=" * 80)
    print("PHASE 2: Gap Identification")
    print("=" * 80)
    print()

    print("🔬 Curator Agent identifying content gaps...")

    # Define expected content structure
    expected_content = {
        'strategic_frameworks': [
            '4 C\'s Framework (Operating Model)',
            '8 Universal Agentic Patterns',
            'Tooling & Agent Architecture',
            'AI Strategy & Adoption Framework',
            'Navigator Framework'
        ],
        'role_playbooks': [
            'AI Product Manager Playbook',
            'AI Designer Playbook'
        ],
        'how_to_guides': [
            'Context Engineering Library',
            'Coordination Workflows (6 guides)'
        ],
        'artifacts': [
            'Claude Skills Companion',
            'System Instructions Companion',
            'Agents Companion',
            'Workflow Templates Companion',
            'Downloadable Templates'
        ],
        'landing_page': ['Landing Page']
    }

    gaps = curator.identify_gaps(content_structure=expected_content)
    print(f"✅ Identified {len(gaps)} gaps\n")

    # Save gap analysis
    gap_report_path = "content-drafts/GAP_ANALYSIS_REPORT.md"
    with open(gap_report_path, 'w') as f:
        f.write("# Content Gap Analysis Report\n\n")
        f.write("## Missing Critical Outlines\n\n")

        existing_titles = {outline['title'].lower() for outline in existing_outlines}

        for content_type, items in expected_content.items():
            f.write(f"\n### {content_type.replace('_', ' ').title()}\n\n")
            for item in items:
                status = "✅ EXISTS" if any(item.lower() in title for title in existing_titles) else "❌ MISSING"
                f.write(f"- {status}: {item}\n")

        f.write("\n## Detailed Gap Analysis\n\n")
        for gap in gaps:
            f.write(f"- {gap}\n")

    print(f"📄 Gap analysis saved to {gap_report_path}\n")

    # Phase 3: Outline Review & Optimization
    print("=" * 80)
    print("PHASE 3: Existing Outline Review & Optimization")
    print("=" * 80)
    print()

    review_results = []

    for i, outline in enumerate(existing_outlines, 1):
        print(f"\n📋 Reviewing outline {i}/{len(existing_outlines)}: {outline['title']}")
        print("-" * 60)

        # Review the outline
        review_result, passes = reviewer.review_content(
            content=outline['content'],
            content_type='outline'
        )

        score = review_result.get('overall_score', 0)
        print(f"   Score: {score:.2f}/5.0 - {'✅ PASS' if passes else '⚠️ NEEDS WORK'}")

        review_results.append({
            'outline': outline,
            'review': review_result,
            'passes': passes,
            'score': score
        })

        # If outline needs work, get improvement recommendations
        if not passes:
            print(f"   📝 Generating improvement recommendations...")
            feedback = review_result.get('feedback', '')
            dimension_scores = review_result.get('dimension_scores', {})

            print(f"\n   Feedback Summary:")
            for dimension, score_val in dimension_scores.items():
                print(f"      {dimension}: {score_val}/5.0")

    print("\n✅ All outlines reviewed\n")

    # Save review results
    review_report_path = "content-drafts/OUTLINE_REVIEW_REPORT.md"
    with open(review_report_path, 'w') as f:
        f.write("# Outline Review Report\n\n")
        f.write(f"**Total Outlines Reviewed**: {len(review_results)}\n")
        f.write(f"**Passing Score Threshold**: 4.5/5.0\n\n")

        passed = [r for r in review_results if r['passes']]
        needs_work = [r for r in review_results if not r['passes']]

        f.write(f"**✅ Passing**: {len(passed)}\n")
        f.write(f"**⚠️ Needs Work**: {len(needs_work)}\n\n")

        f.write("## Detailed Reviews\n\n")
        for result in sorted(review_results, key=lambda x: x['score'], reverse=True):
            outline = result['outline']
            review = result['review']
            status = "✅ PASS" if result['passes'] else "⚠️ NEEDS WORK"

            f.write(f"### {status}: {outline['title']} ({result['score']:.2f}/5.0)\n\n")
            f.write(f"**File**: `{outline['filename']}`\n\n")

            dimension_scores = review.get('dimension_scores', {})
            f.write("**Dimension Scores**:\n")
            for dimension, score_val in dimension_scores.items():
                f.write(f"- {dimension}: {score_val}/5.0\n")

            feedback = review.get('feedback', '')
            if feedback:
                f.write(f"\n**Feedback**:\n{feedback}\n")

            f.write("\n---\n\n")

    print(f"📄 Review report saved to {review_report_path}\n")

    # Phase 4: Production Plan
    print("=" * 80)
    print("PHASE 4: Production Plan Generation")
    print("=" * 80)
    print()

    print("📊 Content Strategy Agent generating production plan...")

    # Count what we have vs what we need
    inventory = {
        'strategic_frameworks': len([o for o in existing_outlines if 'framework' in o['title'].lower() or 'pattern' in o['title'].lower()]),
        'role_playbook_sections': 0,  # None yet
        'how_to_guides': len([o for o in existing_outlines if 'companion' in o['title'].lower()]),
        'artifacts': len([o for o in existing_outlines if 'template' in o['title'].lower()]),
        'recipes': 0  # Will come later
    }

    production_plan = content_strategy.plan_production(
        inventory=inventory,
        timeline_weeks=2  # Week 1 focus
    )

    print(f"✅ Production plan generated\n")

    # Save production plan
    plan_path = "content-drafts/PRODUCTION_PLAN.md"
    with open(plan_path, 'w') as f:
        f.write("# Content Production Plan\n\n")
        f.write(f"**Total Pieces**: {production_plan['total_pieces']}\n")
        f.write(f"**Timeline**: {production_plan['timeline_weeks']} weeks\n")
        f.write(f"**Production Order**: {production_plan['production_order']}\n\n")
        f.write("## Detailed Plan\n\n")
        f.write(production_plan['plan'])

    print(f"📄 Production plan saved to {plan_path}\n")

    # Final Summary
    print("=" * 80)
    print("🎊 OPTIMIZATION COMPLETE")
    print("=" * 80)
    print()
    print("📊 Summary:")
    print(f"   - Existing outlines: {len(existing_outlines)}")
    print(f"   - Outlines passing quality: {len(passed)}/{len(review_results)}")
    print(f"   - Content gaps identified: {len(gaps)}")
    print(f"   - Production plan timeline: {production_plan['timeline_weeks']} weeks")
    print()
    print("📄 Reports generated:")
    print(f"   - {ia_report_path}")
    print(f"   - {gap_report_path}")
    print(f"   - {review_report_path}")
    print(f"   - {plan_path}")
    print()
    print("🎯 Next Steps:")
    print("   1. Review gap analysis to identify missing critical outlines")
    print("   2. Review outline feedback for improvements needed")
    print("   3. Follow production plan for optimal creation order")
    print()


if __name__ == "__main__":
    main()
