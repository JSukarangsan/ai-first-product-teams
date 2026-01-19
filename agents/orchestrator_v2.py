"""
Agent Orchestrator V2 - Multi-content-type production workflow
Coordinates production across all 5 content types with dependencies and cross-pollination
Uses V2 agents: WriterV2, CuratorV2, ReviewerV2, ContentStrategyV2
"""

from .curator_agent_v2 import CuratorAgentV2
from .writer_agent_v2 import WriterAgentV2
from .reviewer_agent_v2 import ReviewerAgentV2
from .content_strategy_agent_v2 import ContentStrategyAgentV2
from typing import Dict, Any, List, Tuple
import json
import os
from datetime import datetime


class AgentOrchestratorV2:
    """
    Orchestrates multi-content-type production workflow

    Handles 5 content types:
    1. Strategic Frameworks (CPO-level)
    2. Role Playbook Sections (Practitioner transformation)
    3. How-To Guides (Implementation steps)
    4. Downloadable Artifacts (Templates/tools)
    5. Use Case Recipes (Specific implementations)

    Implements evaluator loop with quality gating
    """

    def __init__(self, score_threshold: float = 4.5, max_revisions: int = 3):
        self.curator = CuratorAgentV2()
        self.writer = WriterAgentV2()
        self.reviewer = ReviewerAgentV2()
        self.content_strategy = ContentStrategyAgentV2()

        self.score_threshold = score_threshold
        self.max_revisions = max_revisions

        # Track metrics by content type
        self.production_metrics = {
            'content_produced': {
                'strategic_framework': 0,
                'role_playbook': 0,
                'how_to_guide': 0,
                'artifact': 0,
                'recipe': 0
            },
            'total_revision_cycles': 0,
            'scores_by_type': {
                'strategic_framework': [],
                'role_playbook': [],
                'how_to_guide': [],
                'artifact': [],
                'recipe': []
            },
            'production_timeline': []
        }

        # Library index for cross-references
        self.library_index = []

    def produce_strategic_framework(
        self,
        framework_name: str,
        framework_purpose: str,
        research_topics: List[str] = None,
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Produce a strategic framework (CPO-level)

        Args:
            framework_name: Name of the framework
            framework_purpose: Purpose and use cases
            research_topics: Topics to research for context
            verbose: Print progress

        Returns:
            Dict with final content and metadata
        """
        if verbose:
            print(f"\n{'='*70}")
            print(f"🎯 Producing Strategic Framework: {framework_name}")
            print(f"{'='*70}\n")

        # Step 1: Research strategic patterns
        if verbose:
            print("📚 Step 1: Curator researching strategic patterns...")

        research_context = ""
        if research_topics:
            for topic in research_topics:
                research_result = self.curator.research_strategic_patterns(
                    topic=topic,
                    context=framework_purpose
                )
                research_context += f"\n\n{research_result.get('analysis', '')}"

        if verbose:
            print(f"✅ Research complete ({len(research_context)} chars)\n")

        # Step 2: Writer creates framework
        if verbose:
            print("✍️  Step 2: Writer creating strategic framework...")

        # Get cross-references from library
        cross_refs = self._get_cross_references('strategic_framework', framework_name)

        draft = self.writer.write_strategic_framework(
            framework_name=framework_name,
            framework_purpose=framework_purpose,
            research_context=research_context,
            cross_references=cross_refs
        )

        if verbose:
            print(f"✅ Draft created ({len(draft)} chars)\n")

        # Step 3: Evaluator loop
        final_content, final_score, revision_count, review_history = self._evaluator_loop(
            content=draft,
            content_type='strategic_framework',
            verbose=verbose
        )

        # Step 4: Add to library index
        self._add_to_library_index({
            'type': 'strategic_framework',
            'title': framework_name,
            'summary': framework_purpose,
            'content': final_content
        })

        # Update metrics
        self._update_metrics('strategic_framework', final_score, revision_count)

        if verbose:
            print(f"\n✨ Strategic Framework complete!")
            print(f"   Score: {final_score:.2f}/5.0")
            print(f"   Revisions: {revision_count}\n")

        return {
            'content_type': 'strategic_framework',
            'title': framework_name,
            'final_content': final_content,
            'final_score': final_score,
            'revision_count': revision_count,
            'review_history': review_history,
            'research_context': research_context,
            'timestamp': datetime.now().isoformat()
        }

    def produce_role_playbook_section(
        self,
        role: str,
        section: str,
        research_topics: List[str] = None,
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Produce a role playbook section (Practitioner transformation)

        Args:
            role: Role (PM, Designer, etc.)
            section: Section name
            research_topics: Topics to research
            verbose: Print progress

        Returns:
            Dict with final content and metadata
        """
        if verbose:
            print(f"\n{'='*70}")
            print(f"🎯 Producing Role Playbook Section: {role} - {section}")
            print(f"{'='*70}\n")

        # Step 1: Research role transformations
        if verbose:
            print(f"📚 Step 1: Curator researching {role} transformations...")

        research_result = self.curator.research_role_transformations(
            role=role,
            focus_areas=research_topics or []
        )
        research_context = research_result.get('analysis', '')

        if verbose:
            print(f"✅ Research complete\n")

        # Step 2: Writer creates playbook section
        if verbose:
            print("✍️  Step 2: Writer creating playbook section...")

        cross_refs = self._get_cross_references('role_playbook', f"{role}: {section}")

        draft = self.writer.write_role_playbook_section(
            role=role,
            section=section,
            research_context=research_context,
            cross_references=cross_refs
        )

        if verbose:
            print(f"✅ Draft created ({len(draft)} chars)\n")

        # Step 3: Evaluator loop
        final_content, final_score, revision_count, review_history = self._evaluator_loop(
            content=draft,
            content_type='role_playbook',
            verbose=verbose
        )

        # Step 4: Add to library
        self._add_to_library_index({
            'type': 'role_playbook',
            'title': f"{role}: {section}",
            'summary': f"{section} section for {role} transformation",
            'content': final_content
        })

        self._update_metrics('role_playbook', final_score, revision_count)

        if verbose:
            print(f"\n✨ Role Playbook Section complete!")
            print(f"   Score: {final_score:.2f}/5.0\n")

        return {
            'content_type': 'role_playbook',
            'role': role,
            'section': section,
            'title': f"{role}: {section}",
            'final_content': final_content,
            'final_score': final_score,
            'revision_count': revision_count,
            'review_history': review_history,
            'timestamp': datetime.now().isoformat()
        }

    def produce_how_to_guide(
        self,
        guide_name: str,
        problem_statement: str,
        research_context: str = "",
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Produce a how-to guide (Implementation steps)

        Args:
            guide_name: Name of guide
            problem_statement: Problem this solves
            research_context: Additional context
            verbose: Print progress

        Returns:
            Dict with final content and metadata
        """
        if verbose:
            print(f"\n{'='*70}")
            print(f"🎯 Producing How-To Guide: {guide_name}")
            print(f"{'='*70}\n")

        # Step 1: Research implementation approaches
        if verbose:
            print("📚 Step 1: Curator researching implementation approaches...")

        research_result = self.curator.research_implementation_approaches(
            workflow_name=guide_name,
            problem_statement=problem_statement,
            context=research_context
        )
        research_summary = research_result.get('analysis', '')

        if verbose:
            print(f"✅ Research complete\n")

        # Step 2: Writer creates guide
        if verbose:
            print("✍️  Step 2: Writer creating how-to guide...")

        cross_refs = self._get_cross_references('how_to_guide', guide_name)

        draft = self.writer.write_how_to_guide(
            guide_name=guide_name,
            problem_statement=problem_statement,
            research_context=research_summary,
            cross_references=cross_refs
        )

        if verbose:
            print(f"✅ Draft created ({len(draft)} chars)\n")

        # Step 3: Evaluator loop
        final_content, final_score, revision_count, review_history = self._evaluator_loop(
            content=draft,
            content_type='how_to_guide',
            verbose=verbose
        )

        # Step 4: Add to library
        self._add_to_library_index({
            'type': 'how_to_guide',
            'title': guide_name,
            'summary': problem_statement,
            'content': final_content
        })

        self._update_metrics('how_to_guide', final_score, revision_count)

        if verbose:
            print(f"\n✨ How-To Guide complete!")
            print(f"   Score: {final_score:.2f}/5.0\n")

        return {
            'content_type': 'how_to_guide',
            'title': guide_name,
            'final_content': final_content,
            'final_score': final_score,
            'revision_count': revision_count,
            'review_history': review_history,
            'timestamp': datetime.now().isoformat()
        }

    def produce_use_case_recipe(
        self,
        use_case_data: Dict[str, Any],
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Produce a use case recipe (Specific implementation)

        Args:
            use_case_data: Use case data dictionary
            verbose: Print progress

        Returns:
            Dict with final content and metadata
        """
        recipe_name = use_case_data.get('Use Case Name', 'Untitled')

        if verbose:
            print(f"\n{'='*70}")
            print(f"🎯 Producing Use Case Recipe: {recipe_name}")
            print(f"{'='*70}\n")

        # Step 1: Research use case
        if verbose:
            print("📚 Step 1: Curator researching use case...")

        research_result = self.curator.research_use_case(use_case_data)
        research_summary = research_result.get('research_summary', '')

        if verbose:
            print(f"✅ Research complete\n")

        # Step 2: Writer creates recipe
        if verbose:
            print("✍️  Step 2: Writer creating recipe...")

        cross_refs = self._get_cross_references('recipe', recipe_name)

        draft = self.writer.write_use_case_recipe(
            use_case_data=use_case_data,
            research_summary=research_summary,
            cross_references=cross_refs
        )

        if verbose:
            print(f"✅ Draft created ({len(draft)} chars)\n")

        # Step 3: Evaluator loop
        final_content, final_score, revision_count, review_history = self._evaluator_loop(
            content=draft,
            content_type='recipe',
            verbose=verbose
        )

        # Step 4: Add to library
        self._add_to_library_index({
            'type': 'recipe',
            'title': recipe_name,
            'summary': use_case_data.get('Short Description', ''),
            'content': final_content
        })

        self._update_metrics('recipe', final_score, revision_count)

        if verbose:
            print(f"\n✨ Use Case Recipe complete!")
            print(f"   Score: {final_score:.2f}/5.0\n")

        return {
            'content_type': 'recipe',
            'title': recipe_name,
            'final_content': final_content,
            'final_score': final_score,
            'revision_count': revision_count,
            'review_history': review_history,
            'timestamp': datetime.now().isoformat()
        }

    def _evaluator_loop(
        self,
        content: str,
        content_type: str,
        verbose: bool = True
    ) -> Tuple[str, float, int, List[Dict]]:
        """
        Run evaluator loop: Review → Revise (if needed) → Repeat

        Args:
            content: Initial content
            content_type: Type of content
            verbose: Print progress

        Returns:
            Tuple of (final_content, final_score, revision_count, review_history)
        """
        revision_count = 0
        current_content = content
        review_history = []

        while revision_count < self.max_revisions:
            if verbose:
                print(f"🔍 Review {revision_count + 1}: Evaluating (threshold: {self.score_threshold})...")

            review_result, passes = self.reviewer.review_content(
                content=current_content,
                content_type=content_type
            )

            review_history.append(review_result)

            if verbose:
                score = review_result.get('overall_score', 0)
                print(f"   Score: {score:.2f}/5.0 - {'✅ PASS' if passes else '⚠️  NEEDS REVISION'}\n")

            if passes:
                if verbose:
                    print(f"✅ Content approved after {revision_count + 1} review(s)\n")
                break

            # Need revision
            revision_count += 1

            if revision_count >= self.max_revisions:
                if verbose:
                    print(f"⚠️  Max revisions reached. Using current version.\n")
                break

            # Generate revision
            if verbose:
                print(f"🔄 Revision {revision_count}: Improving based on feedback...")

            feedback = review_result.get('feedback', '')
            dimension_scores = review_result.get('dimension_scores', {})

            revision_prompt = f"""Revise this {content_type} based on reviewer feedback:

**Current Content:**
{current_content}

**Review Score:** {review_result.get('overall_score', 0)}/5.0

**Dimension Scores:**
{json.dumps(dimension_scores, indent=2)}

**Feedback:**
{feedback}

Revise to address all feedback while maintaining appropriate voice for {content_type}."""

            current_content = self.writer.create_message(revision_prompt, max_tokens=8000)

            if verbose:
                print(f"✅ Revision complete\n")

        final_score = review_history[-1].get('overall_score', 0)

        return current_content, final_score, revision_count, review_history

    def _get_cross_references(
        self,
        content_type: str,
        title: str,
        max_refs: int = 5
    ) -> List[str]:
        """Get relevant cross-references from library index"""
        if not self.library_index:
            return []

        # Simple approach: return recent additions (in production, use semantic similarity)
        refs = []
        for item in reversed(self.library_index[-10:]):  # Look at last 10 items
            if item['type'] != content_type and len(refs) < max_refs:
                refs.append(f"{item['title']} ({item['type']})")

        return refs

    def _add_to_library_index(self, content_item: Dict[str, Any]):
        """Add content to library index for cross-referencing"""
        self.library_index.append(content_item)

    def _update_metrics(
        self,
        content_type: str,
        score: float,
        revision_count: int
    ):
        """Update production metrics"""
        self.production_metrics['content_produced'][content_type] += 1
        self.production_metrics['scores_by_type'][content_type].append(score)
        self.production_metrics['total_revision_cycles'] += revision_count
        self.production_metrics['production_timeline'].append({
            'type': content_type,
            'score': score,
            'revisions': revision_count,
            'timestamp': datetime.now().isoformat()
        })

    def batch_produce_library(
        self,
        production_plan: Dict[str, List[Dict]],
        output_dir: str = "./output",
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Batch produce complete library according to production plan

        Args:
            production_plan: Dict with content lists by type
            output_dir: Output directory
            verbose: Print progress

        Returns:
            Production summary
        """
        os.makedirs(output_dir, exist_ok=True)

        results = {
            'strategic_frameworks': [],
            'role_playbooks': [],
            'how_to_guides': [],
            'recipes': []
        }

        # Phase 1: Strategic Frameworks
        if 'strategic_frameworks' in production_plan:
            for framework in production_plan['strategic_frameworks']:
                result = self.produce_strategic_framework(**framework, verbose=verbose)
                results['strategic_frameworks'].append(result)
                self._save_content(result, output_dir)

        # Phase 2: Role Playbooks
        if 'role_playbooks' in production_plan:
            for playbook in production_plan['role_playbooks']:
                result = self.produce_role_playbook_section(**playbook, verbose=verbose)
                results['role_playbooks'].append(result)
                self._save_content(result, output_dir)

        # Phase 3: How-To Guides
        if 'how_to_guides' in production_plan:
            for guide in production_plan['how_to_guides']:
                result = self.produce_how_to_guide(**guide, verbose=verbose)
                results['how_to_guides'].append(result)
                self._save_content(result, output_dir)

        # Phase 4: Recipes
        if 'recipes' in production_plan:
            for recipe_data in production_plan['recipes']:
                result = self.produce_use_case_recipe(use_case_data=recipe_data, verbose=verbose)
                results['recipes'].append(result)
                self._save_content(result, output_dir)

        # Save summary
        summary = self.get_metrics()
        summary_path = os.path.join(output_dir, '_production_summary.json')
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)

        if verbose:
            print(f"\n{'='*70}")
            print(f"🎊 Complete Library Production Done!")
            print(f"   Strategic Frameworks: {len(results['strategic_frameworks'])}")
            print(f"   Role Playbook Sections: {len(results['role_playbooks'])}")
            print(f"   How-To Guides: {len(results['how_to_guides'])}")
            print(f"   Recipes: {len(results['recipes'])}")
            print(f"   Total Pieces: {sum(len(v) for v in results.values())}")
            print(f"{'='*70}\n")

        return results

    def _save_content(self, result: Dict[str, Any], output_dir: str):
        """Save individual content piece to file"""
        content_type = result['content_type']
        title = result['title'].replace(' ', '_').replace('/', '_')

        type_dir = os.path.join(output_dir, content_type)
        os.makedirs(type_dir, exist_ok=True)

        filepath = os.path.join(type_dir, f"{title}.md")
        with open(filepath, 'w') as f:
            f.write(result['final_content'])

    def get_metrics(self) -> Dict[str, Any]:
        """Get production metrics"""
        total_produced = sum(self.production_metrics['content_produced'].values())

        avg_scores = {}
        for content_type, scores in self.production_metrics['scores_by_type'].items():
            if scores:
                avg_scores[content_type] = sum(scores) / len(scores)

        return {
            **self.production_metrics,
            'total_content_produced': total_produced,
            'average_scores_by_type': avg_scores,
            'library_index_size': len(self.library_index)
        }

    def reset_metrics(self):
        """Reset metrics"""
        self.production_metrics = {
            'content_produced': {
                'strategic_framework': 0,
                'role_playbook': 0,
                'how_to_guide': 0,
                'artifact': 0,
                'recipe': 0
            },
            'total_revision_cycles': 0,
            'scores_by_type': {
                'strategic_framework': [],
                'role_playbook': [],
                'how_to_guide': [],
                'artifact': [],
                'recipe': []
            },
            'production_timeline': []
        }
        self.library_index = []
