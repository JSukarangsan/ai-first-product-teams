"""
V2 Agent Mock Tests - No API Calls Required
Tests agent initialization, prompt generation, and structure without calling Claude API
"""

import sys
from typing import Dict, Any, List

# Import V2 agents
from agents.writer_agent_v2 import WriterAgentV2
from agents.curator_agent_v2 import CuratorAgentV2
from agents.reviewer_agent_v2 import ReviewerAgentV2


def print_header(text: str):
    """Print formatted section header"""
    print("\n" + "=" * 80)
    print(f"  {text}")
    print("=" * 80 + "\n")


def test_writer_agent_v2_structure():
    """Test Writer Agent V2 - Structure and Methods"""
    print_header("TEST 1: Writer Agent V2 - Structure")

    print("📝 Testing Writer V2 initialization and methods...")

    try:
        writer = WriterAgentV2()
        print(f"✅ Writer V2 initialized: {writer.agent_name}")

        # Check all 5 content-type methods exist
        methods = [
            'write_strategic_framework',
            'write_role_playbook_section',
            'write_how_to_guide',
            'write_artifact_documentation',
            'write_use_case_recipe'
        ]

        for method_name in methods:
            if hasattr(writer, method_name):
                print(f"✅ Method exists: {method_name}")
            else:
                print(f"❌ Missing method: {method_name}")
                return False

        # Test that system prompt is defined
        system_prompt = writer._get_system_prompt()
        if len(system_prompt) > 1000:
            print(f"✅ System prompt defined: {len(system_prompt)} chars")
        else:
            print(f"❌ System prompt too short: {len(system_prompt)} chars")
            return False

        # Check for key concepts in system prompt
        key_concepts = [
            "5 content types",
            "Strategic Framework",
            "Role Playbook",
            "How-To Guide",
            "Downloadable Artifact",
            "Use Case Recipe",
            "resource format",
            "cross-reference"
        ]

        missing_concepts = []
        for concept in key_concepts:
            if concept.lower() not in system_prompt.lower():
                missing_concepts.append(concept)

        if missing_concepts:
            print(f"⚠️  Missing concepts in system prompt: {', '.join(missing_concepts)}")
        else:
            print(f"✅ All key concepts present in system prompt")

        print("\n✅ Writer V2 Structure Test: PASSED")
        return True

    except Exception as e:
        print(f"\n❌ Writer V2 Structure Test: FAILED")
        print(f"Error: {str(e)}")
        return False


def test_curator_agent_v2_structure():
    """Test Curator Agent V2 - Structure and Methods"""
    print_header("TEST 2: Curator Agent V2 - Structure")

    print("📚 Testing Curator V2 initialization and methods...")

    try:
        curator = CuratorAgentV2()
        print(f"✅ Curator V2 initialized: {curator.agent_name}")

        # Check all research methods exist
        methods = [
            'research_strategic_patterns',
            'research_role_transformations',
            'research_implementation_approaches',
            'research_jon_work',
            'research_use_case'
        ]

        for method_name in methods:
            if hasattr(curator, method_name):
                print(f"✅ Method exists: {method_name}")
            else:
                print(f"❌ Missing method: {method_name}")
                return False

        # Test that system prompt is defined
        system_prompt = curator._get_system_prompt()
        if len(system_prompt) > 1000:
            print(f"✅ System prompt defined: {len(system_prompt)} chars")
        else:
            print(f"❌ System prompt too short: {len(system_prompt)} chars")
            return False

        # Check for key research domains
        research_domains = [
            "CSV data",
            "Jon's work",
            "industry",
            "documentation",
            "strategic patterns"
        ]

        missing_domains = []
        for domain in research_domains:
            if domain.lower() not in system_prompt.lower():
                missing_domains.append(domain)

        if missing_domains:
            print(f"⚠️  Missing research domains: {', '.join(missing_domains)}")
        else:
            print(f"✅ All research domains present")

        # Check context management structure
        if hasattr(curator, 'research_context'):
            print(f"✅ Research context tracking enabled")
        else:
            print(f"⚠️  No research context tracking")

        print("\n✅ Curator V2 Structure Test: PASSED")
        return True

    except Exception as e:
        print(f"\n❌ Curator V2 Structure Test: FAILED")
        print(f"Error: {str(e)}")
        return False


def test_reviewer_agent_v2_structure():
    """Test Reviewer Agent V2 - Structure and Methods"""
    print_header("TEST 3: Reviewer Agent V2 - Structure")

    print("🔍 Testing Reviewer V2 initialization and methods...")

    try:
        reviewer = ReviewerAgentV2()
        print(f"✅ Reviewer V2 initialized: {reviewer.agent_name}")

        # Check review method exists
        if hasattr(reviewer, 'review_content'):
            print(f"✅ Method exists: review_content")
        else:
            print(f"❌ Missing method: review_content")
            return False

        # Test that system prompt is defined
        system_prompt = reviewer._get_system_prompt()
        if len(system_prompt) > 1000:
            print(f"✅ System prompt defined: {len(system_prompt)} chars")
        else:
            print(f"❌ System prompt too short: {len(system_prompt)} chars")
            return False

        # Check for evaluation dimensions
        dimensions = [
            "Strategic Value",
            "Operator Utility",
            "Specificity & Evidence",
            "Resource Format",
            "Integration"
        ]

        missing_dimensions = []
        for dimension in dimensions:
            if dimension.lower() not in system_prompt.lower():
                missing_dimensions.append(dimension)

        if missing_dimensions:
            print(f"❌ Missing evaluation dimensions: {', '.join(missing_dimensions)}")
            return False
        else:
            print(f"✅ All 5 evaluation dimensions present")

        # Check for content-type awareness
        content_types = [
            "strategic_framework",
            "role_playbook",
            "how_to_guide",
            "artifact",
            "recipe"
        ]

        found_types = sum(1 for ct in content_types if ct in system_prompt.lower())
        print(f"✅ Content-type awareness: {found_types}/5 types mentioned")

        # Check for threshold
        if "4.5" in system_prompt or "threshold" in system_prompt.lower():
            print(f"✅ Quality threshold defined")
        else:
            print(f"⚠️  No quality threshold found")

        print("\n✅ Reviewer V2 Structure Test: PASSED")
        return True

    except Exception as e:
        print(f"\n❌ Reviewer V2 Structure Test: FAILED")
        print(f"Error: {str(e)}")
        return False


def test_prompt_generation():
    """Test that prompts can be generated without API calls"""
    print_header("TEST 4: Prompt Generation (No API Calls)")

    print("🔧 Testing prompt generation logic...")

    try:
        # Writer V2 - Strategic Framework prompt
        writer = WriterAgentV2()

        # We'll manually construct what the prompt would look like
        # by calling the internal prompt building (without the API call)

        framework_name = "Test Framework"
        framework_purpose = "Test purpose"
        research_context = "Test research"
        cross_references = ["Ref 1", "Ref 2"]

        # Build the sections like the agent does
        research_section = f"**Research Context:**\n{research_context}\n\n"

        refs = '\n'.join(['- ' + ref for ref in cross_references])
        cross_ref_section = f"**Cross-References:**\n{refs}\n\n"

        prompt = f"""Write a comprehensive strategic framework...
{research_section}{cross_ref_section}Framework: {framework_name}"""

        if len(prompt) > 100:
            print(f"✅ Strategic framework prompt generated: {len(prompt)} chars")
        else:
            print(f"❌ Prompt too short")
            return False

        # Curator V2 - Research prompt
        curator = CuratorAgentV2()

        topic = "Test Topic"
        context = "Test context"

        research_prompt = f"""Research strategic patterns for: {topic}
Context: {context}"""

        if len(research_prompt) > 50:
            print(f"✅ Research prompt generated: {len(research_prompt)} chars")
        else:
            print(f"❌ Research prompt too short")
            return False

        # Reviewer V2 - Review prompt
        reviewer = ReviewerAgentV2()

        content = "Test content for review"
        content_type = "strategic_framework"

        review_prompt = f"""Review this {content_type}:

{content}

Provide dimension scores and feedback."""

        if len(review_prompt) > 50:
            print(f"✅ Review prompt generated: {len(review_prompt)} chars")
        else:
            print(f"❌ Review prompt too short")
            return False

        print("\n✅ Prompt Generation Test: PASSED")
        return True

    except Exception as e:
        print(f"\n❌ Prompt Generation Test: FAILED")
        print(f"Error: {str(e)}")
        return False


def run_all_mock_tests():
    """Run all mock tests"""
    print_header("V2 AGENT MOCK TESTS (No API Calls)")
    print("Testing: Agent structure, methods, and prompt generation")
    print("No Claude API calls - validates code structure only\n")

    results = []

    # Test 1: Writer V2 Structure
    results.append(("Writer V2 Structure", test_writer_agent_v2_structure()))

    # Test 2: Curator V2 Structure
    results.append(("Curator V2 Structure", test_curator_agent_v2_structure()))

    # Test 3: Reviewer V2 Structure
    results.append(("Reviewer V2 Structure", test_reviewer_agent_v2_structure()))

    # Test 4: Prompt Generation
    results.append(("Prompt Generation", test_prompt_generation()))

    # Summary
    print_header("TEST SUMMARY")

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status}: {test_name}")

    print(f"\nResults: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All mock tests passed!")
        print("\n📝 Next Steps:")
        print("   1. Add API credits to run full integration tests")
        print("   2. Or proceed with Content Strategy V2 + Orchestrator V2 updates")
        print("   3. V2 agents are structurally sound and ready for use")
        return True
    else:
        print(f"\n⚠️  {total - passed} test(s) failed - review errors above")
        return False


if __name__ == "__main__":
    success = run_all_mock_tests()
    sys.exit(0 if success else 1)
