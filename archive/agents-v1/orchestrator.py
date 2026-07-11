"""
Agent Orchestrator - Manages evaluator loop workflow
Coordinates Curator → Writer → Reviewer → Content Strategy flow
"""

from .curator_agent import CuratorAgent
from .writer_agent import WriterAgent
from .reviewer_agent import ReviewerAgent
from .content_strategy_agent import ContentStrategyAgent
from typing import Dict, Any, List
import json
import os
from datetime import datetime


class AgentOrchestrator:
    """
    Orchestrates multi-agent content production workflow
    Implements evaluator loop: Writer → Reviewer → (loop if needed) → Final
    """

    def __init__(self, score_threshold: float = 4.5, max_revisions: int = 3):
        self.curator = CuratorAgent()
        self.writer = WriterAgent()
        self.reviewer = ReviewerAgent(score_threshold=score_threshold)
        self.content_strategy = ContentStrategyAgent()

        self.score_threshold = score_threshold
        self.max_revisions = max_revisions

        # Track metrics for quality dashboard
        self.production_metrics = {
            'recipes_produced': 0,
            'total_revision_cycles': 0,
            'avg_review_score': [],
            'pass_rate': 0,
            'agent_conversation_lengths': {
                'curator': [],
                'writer': [],
                'reviewer': [],
                'content_strategy': []
            }
        }

    def produce_recipe(
        self,
        use_case_data: Dict[str, Any],
        golden_examples: str = "",
        verbose: bool = True
    ) -> Dict[str, Any]:
        """
        Full evaluator loop: Curator → Writer → Reviewer → (revise) → Final

        Args:
            use_case_data: Use case data from CSV
            golden_examples: Example recipes to learn from
            verbose: Print progress messages

        Returns:
            Dict with final recipe and production metadata
        """
        if verbose:
            print(f"\n{'='*60}")
            print(f"🎯 Starting production: {use_case_data.get('Use Case Name')}")
            print(f"{'='*60}\n")

        # Step 1: Curator researches and extracts insights
        if verbose:
            print("📚 Step 1: Curator researching use case...")

        curator_result = self.curator.research_use_case(use_case_data)
        research_summary = curator_result['research_summary']

        if verbose:
            print(f"✅ Research complete\n")

        # Step 2: Writer creates initial draft
        if verbose:
            print("✍️  Step 2: Writer creating initial draft...")

        # Combine research with use case data for writer
        enhanced_context = f"""
**Research Insights:**
{research_summary}

**Use Case Data:**
{json.dumps(use_case_data, indent=2)}
"""

        draft = self.writer.write_recipe(
            use_case_data=use_case_data,
            golden_examples=f"{golden_examples}\n\n{enhanced_context}"
        )

        if verbose:
            print(f"✅ Draft created ({len(draft)} chars)\n")

        # Step 3: Evaluator loop - Review and revise if needed
        revision_count = 0
        current_draft = draft
        review_history = []

        while revision_count < self.max_revisions:
            if verbose:
                print(f"🔍 Step 3.{revision_count + 1}: Reviewer evaluating (threshold: {self.score_threshold})...")

            review_result, passes = self.reviewer.review_content(
                content=current_draft,
                content_type="recipe"
            )

            review_history.append(review_result)

            if verbose:
                score = review_result.get('overall_score', 0)
                print(f"   Score: {score:.2f}/5.0")
                print(f"   Status: {'✅ PASS' if passes else '⚠️  NEEDS REVISION'}\n")

            if passes:
                if verbose:
                    print(f"🎉 Recipe approved after {revision_count + 1} review(s)\n")
                break

            # Need revision
            revision_count += 1

            if revision_count >= self.max_revisions:
                if verbose:
                    print(f"⚠️  Max revisions ({self.max_revisions}) reached. Using best version.\n")
                break

            # Generate revision based on feedback
            if verbose:
                print(f"🔄 Revision {revision_count}: Writer improving based on feedback...")

            improvements = review_result.get('improvements_needed', [])
            critical_issues = review_result.get('critical_issues', [])

            revision_prompt = f"""Revise this recipe based on reviewer feedback:

**Current Draft:**
{current_draft}

**Reviewer Feedback:**
Score: {review_result.get('overall_score', 0)}/5.0

Critical Issues:
{chr(10).join(['- ' + issue for issue in critical_issues]) if critical_issues else 'None'}

Improvements Needed:
{chr(10).join(['- ' + improvement for improvement in improvements])}

Revise to address all feedback while maintaining resource format."""

            current_draft = self.writer.create_message(revision_prompt, max_tokens=8000)

            if verbose:
                print(f"✅ Revision complete\n")

        # Step 4: Content Strategy check (final polish)
        if verbose:
            print("📐 Step 4: Content Strategy final polish...")

        lint_results = self.content_strategy.lint_content(current_draft)

        if verbose:
            cognitive_pass = lint_results['cognitive_load']['passes']
            cross_ref_pass = lint_results['cross_references']['passes']
            scan_pass = lint_results['scannability']['passes']

            print(f"   Cognitive Load: {'✅' if cognitive_pass else '⚠️'}")
            print(f"   Cross-References: {'✅' if cross_ref_pass else '⚠️'}")
            print(f"   Scannability: {'✅' if scan_pass else '⚠️'}\n")

        # Update metrics
        self.production_metrics['recipes_produced'] += 1
        self.production_metrics['total_revision_cycles'] += revision_count
        final_score = review_history[-1].get('overall_score', 0)
        self.production_metrics['avg_review_score'].append(final_score)

        if verbose:
            print(f"{'='*60}")
            print(f"✨ Production complete!")
            print(f"   Final Score: {final_score:.2f}/5.0")
            print(f"   Revision Cycles: {revision_count}")
            print(f"{'='*60}\n")

        return {
            'recipe_name': use_case_data.get('Use Case Name'),
            'final_content': current_draft,
            'final_score': final_score,
            'revision_count': revision_count,
            'review_history': review_history,
            'lint_results': lint_results,
            'research_summary': research_summary,
            'timestamp': datetime.now().isoformat()
        }

    def batch_produce(
        self,
        use_cases: List[Dict[str, Any]],
        golden_examples: str = "",
        output_dir: str = "./output/recipes",
        verbose: bool = True
    ) -> List[Dict[str, Any]]:
        """
        Produce multiple recipes in batch

        Args:
            use_cases: List of use case data dictionaries
            golden_examples: Example recipes to learn from
            output_dir: Directory to save outputs
            verbose: Print progress

        Returns:
            List of production results
        """
        os.makedirs(output_dir, exist_ok=True)

        results = []

        for i, use_case in enumerate(use_cases):
            if verbose:
                print(f"\n{'#'*60}")
                print(f"📦 Batch Progress: {i + 1}/{len(use_cases)}")
                print(f"{'#'*60}")

            result = self.produce_recipe(
                use_case_data=use_case,
                golden_examples=golden_examples,
                verbose=verbose
            )

            results.append(result)

            # Save individual recipe
            recipe_filename = f"{result['recipe_name'].replace(' ', '_').replace('/', '_')}.md"
            recipe_path = os.path.join(output_dir, recipe_filename)

            with open(recipe_path, 'w') as f:
                f.write(result['final_content'])

            if verbose:
                print(f"💾 Saved: {recipe_path}")

        # Save batch summary
        summary_path = os.path.join(output_dir, '_batch_summary.json')
        with open(summary_path, 'w') as f:
            json.dump({
                'total_recipes': len(results),
                'avg_score': sum(r['final_score'] for r in results) / len(results) if results else 0,
                'avg_revisions': sum(r['revision_count'] for r in results) / len(results) if results else 0,
                'production_metrics': self.production_metrics,
                'timestamp': datetime.now().isoformat()
            }, f, indent=2)

        if verbose:
            print(f"\n{'='*60}")
            print(f"🎊 Batch production complete!")
            print(f"   Total Recipes: {len(results)}")
            print(f"   Avg Score: {sum(r['final_score'] for r in results) / len(results):.2f}/5.0")
            print(f"   Avg Revisions: {sum(r['revision_count'] for r in results) / len(results):.2f}")
            print(f"   Summary saved: {summary_path}")
            print(f"{'='*60}\n")

        return results

    def get_metrics(self) -> Dict[str, Any]:
        """Get current production metrics"""
        avg_score = sum(self.production_metrics['avg_review_score']) / len(self.production_metrics['avg_review_score']) if self.production_metrics['avg_review_score'] else 0

        return {
            **self.production_metrics,
            'calculated_avg_score': avg_score,
            'avg_revisions_per_recipe': self.production_metrics['total_revision_cycles'] / max(1, self.production_metrics['recipes_produced'])
        }

    def reset_metrics(self):
        """Reset production metrics"""
        self.production_metrics = {
            'recipes_produced': 0,
            'total_revision_cycles': 0,
            'avg_review_score': [],
            'pass_rate': 0,
            'agent_conversation_lengths': {
                'curator': [],
                'writer': [],
                'reviewer': [],
                'content_strategy': []
            }
        }
