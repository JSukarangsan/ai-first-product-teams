#!/usr/bin/env python3
"""
Produce 4 C's Framework draft using Orchestrator V2
"""
import sys
import os

# Add current directory to path so agents can be imported as package
sys.path.insert(0, os.path.dirname(__file__))

from agents.orchestrator_v2 import AgentOrchestratorV2

def main():
    print("Initializing Orchestrator V2...")
    orchestrator = AgentOrchestratorV2(
        score_threshold=4.5,  # High quality bar
        max_revisions=3       # Allow up to 3 revision cycles
    )

    print("\nProducing 4 C's Framework draft...\n")

    result = orchestrator.produce_strategic_framework(
        framework_name="The 4 C's Framework: An Operating Model for AI-First Product Teams",
        framework_purpose="""
        Strategic framework for CPOs and Product Leaders evaluating AI transformation.
        Defines the 4 interrelated domains (Context, Craft, Coordination, Capability)
        that elite AI-first teams master to achieve 10x productivity improvements.
        Includes maturity assessment, implementation strategies, and cross-references
        to tactical playbooks.
        """,
        research_topics=[
            "AI-first product team transformations",
            "Context engineering and knowledge management",
            "Craft codification and standards",
            "Agentic coordination patterns",
            "Role evolution and capability development"
        ],
        verbose=True
    )

    # Save the result
    output_dir = "content-drafts/drafts"
    os.makedirs(output_dir, exist_ok=True)

    output_file = os.path.join(output_dir, "4cs-framework-draft.md")

    with open(output_file, 'w') as f:
        f.write(result['final_content'])

    print(f"\n{'='*70}")
    print(f"✨ Draft saved to: {output_file}")
    print(f"   Final Score: {result['final_score']:.2f}/5.0")
    print(f"   Revisions: {result['revision_count']}")
    print(f"{'='*70}\n")

    # Print summary
    print("\n📊 Production Summary:")
    print(f"   Content Type: {result['content_type']}")
    print(f"   Title: {result['title']}")
    print(f"   Length: {len(result['final_content'])} characters")
    print(f"   Timestamp: {result['timestamp']}")

    return result

if __name__ == "__main__":
    main()
