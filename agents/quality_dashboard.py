"""
Content Quality Dashboard
Tracks agent output quality over time and suggests improvements
"""

import json
import os
from datetime import datetime
from typing import Dict, Any, List
from collections import Counter
import statistics


class ContentQualityDashboard:
    """
    Monitors content quality across agent system
    Identifies patterns and suggests improvements
    """

    def __init__(self, metrics_file: str = "./output/quality_metrics.json"):
        self.metrics_file = metrics_file
        self.metrics = self._load_metrics()

    def _load_metrics(self) -> Dict[str, Any]:
        """Load existing metrics or create new"""
        if os.path.exists(self.metrics_file):
            with open(self.metrics_file, 'r') as f:
                return json.load(f)
        return {
            'production_runs': [],
            'review_scores': [],
            'revision_cycles': [],
            'feedback_themes': {},
            'best_performing_prompts': [],
            'content_drift_alerts': []
        }

    def _save_metrics(self):
        """Save metrics to file"""
        os.makedirs(os.path.dirname(self.metrics_file), exist_ok=True)
        with open(self.metrics_file, 'w') as f:
            json.dump(self.metrics, f, indent=2)

    def log_production_run(
        self,
        results: List[Dict[str, Any]],
        run_metadata: Dict[str, Any] = None
    ):
        """
        Log a batch production run

        Args:
            results: List of recipe production results
            run_metadata: Additional metadata about the run
        """
        run_data = {
            'timestamp': datetime.now().isoformat(),
            'total_recipes': len(results),
            'scores': [r['final_score'] for r in results],
            'avg_score': sum(r['final_score'] for r in results) / len(results) if results else 0,
            'revision_counts': [r['revision_count'] for r in results],
            'avg_revisions': sum(r['revision_count'] for r in results) / len(results) if results else 0,
            'metadata': run_metadata or {}
        }

        self.metrics['production_runs'].append(run_data)

        # Update aggregate metrics
        for result in results:
            self.metrics['review_scores'].append(result['final_score'])
            self.metrics['revision_cycles'].append(result['revision_count'])

            # Extract feedback themes
            for review in result.get('review_history', []):
                for improvement in review.get('improvements_needed', []):
                    theme = self._categorize_feedback(improvement)
                    self.metrics['feedback_themes'][theme] = self.metrics['feedback_themes'].get(theme, 0) + 1

        self._save_metrics()

    def _categorize_feedback(self, feedback: str) -> str:
        """Categorize feedback into themes"""
        feedback_lower = feedback.lower()

        if any(word in feedback_lower for word in ['specific', 'generic', 'vague']):
            return 'specificity'
        elif any(word in feedback_lower for word in ['metric', 'number', 'quantif']):
            return 'metrics'
        elif any(word in feedback_lower for word in ['example', 'company', 'tool']):
            return 'examples'
        elif any(word in feedback_lower for word in ['actionable', 'implement', 'step']):
            return 'actionability'
        elif any(word in feedback_lower for word in ['tone', 'voice', 'format']):
            return 'format'
        elif any(word in feedback_lower for word in ['cross-reference', 'link', 'relate']):
            return 'cross_references'
        else:
            return 'other'

    def generate_weekly_report(self) -> str:
        """Generate weekly quality report"""
        recent_runs = self.metrics['production_runs'][-7:] if len(self.metrics['production_runs']) > 0 else []

        if not recent_runs:
            return "No production runs in the last week."

        # Calculate metrics
        all_scores = []
        all_revisions = []
        for run in recent_runs:
            all_scores.extend(run['scores'])
            all_revisions.extend(run['revision_counts'])

        avg_score = statistics.mean(all_scores) if all_scores else 0
        score_trend = "improving" if len(recent_runs) >= 2 and recent_runs[-1]['avg_score'] > recent_runs[0]['avg_score'] else "declining" if len(recent_runs) >= 2 else "stable"

        avg_revisions = statistics.mean(all_revisions) if all_revisions else 0

        # Top feedback themes
        theme_counts = Counter(self.metrics['feedback_themes'])
        top_themes = theme_counts.most_common(5)

        # Content drift detection
        drift_alerts = self._detect_drift(all_scores)

        report = f"""# Weekly Content Quality Report
**Period:** Last 7 runs
**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

---

## Overview

**Production Volume:**
- Recipes produced: {sum(run['total_recipes'] for run in recent_runs)}
- Production runs: {len(recent_runs)}
- Avg recipes per run: {sum(run['total_recipes'] for run in recent_runs) / len(recent_runs):.1f}

**Quality Metrics:**
- Average review score: {avg_score:.2f}/5.0
- Score trend: {score_trend.upper()}
- Average revision cycles: {avg_revisions:.2f}
- Pass rate (first try): {(sum(1 for r in all_revisions if r == 0) / len(all_revisions) * 100):.1f}%

---

## Quality Analysis

**Consistent High Performers (4.5+ score):**
{len([s for s in all_scores if s >= 4.5])} recipes ({len([s for s in all_scores if s >= 4.5]) / len(all_scores) * 100:.1f}%)

**Needs Attention (<4.0 score):**
{len([s for s in all_scores if s < 4.0])} recipes ({len([s for s in all_scores if s < 4.0]) / len(all_scores) * 100:.1f}%)

---

## Common Feedback Themes

Top areas for improvement:
{chr(10).join([f'{i+1}. **{theme.title()}**: {count} instances' for i, (theme, count) in enumerate(top_themes)])}

---

## Content Drift Alerts

{chr(10).join(drift_alerts) if drift_alerts else '✅ No drift detected - maintaining resource format'}

---

## Recommendations

"""

        # Add specific recommendations based on metrics
        recommendations = []

        if avg_score < 4.5:
            recommendations.append("**Improve Overall Quality:**\n- Current avg score ({avg_score:.2f}) below threshold (4.5)\n- Focus on top feedback themes above\n- Review Writer Agent prompts for specificity")

        if avg_revisions > 1.5:
            recommendations.append(f"**Reduce Revision Cycles:**\n- Current avg ({avg_revisions:.2f}) indicates quality issues\n- Add more golden examples to Writer Agent\n- Refine Curator research depth")

        if top_themes and top_themes[0][0] == 'specificity':
            recommendations.append("**Specificity Issues:**\n- Most common feedback theme\n- Update Writer Agent system prompt\n- Add requirement: Name specific tools/companies in every recipe")

        if drift_alerts:
            recommendations.append("**Content Drift:**\n- Quality variance detected\n- Review recent Writer Agent outputs\n- Verify system prompts haven't changed\n- Check for resource format compliance")

        report += chr(10).join(recommendations) if recommendations else "✅ Quality metrics healthy - continue current approach"

        return report

    def _detect_drift(self, scores: List[float]) -> List[str]:
        """Detect if content quality is drifting"""
        alerts = []

        if len(scores) < 10:
            return alerts

        # Check for declining trend
        recent_10 = scores[-10:]
        first_5_avg = statistics.mean(recent_10[:5])
        last_5_avg = statistics.mean(recent_10[5:])

        if first_5_avg - last_5_avg > 0.3:
            alerts.append(f"⚠️  Quality declining: {first_5_avg:.2f} → {last_5_avg:.2f} in last 10 recipes")

        # Check for high variance
        variance = statistics.variance(recent_10)
        if variance > 0.5:
            alerts.append(f"⚠️  High variance detected: {variance:.2f} (inconsistent quality)")

        return alerts

    def get_best_performing_recipes(self, top_n: int = 5) -> List[Dict[str, Any]]:
        """
        Identify best performing recipes for use as golden examples

        Args:
            top_n: Number of top recipes to return

        Returns:
            List of top performing recipe metadata
        """
        all_recipes = []

        for run in self.metrics['production_runs']:
            for i, score in enumerate(run['scores']):
                all_recipes.append({
                    'score': score,
                    'revision_count': run['revision_counts'][i],
                    'timestamp': run['timestamp']
                })

        # Sort by score, then by revision count (fewer is better)
        sorted_recipes = sorted(
            all_recipes,
            key=lambda x: (x['score'], -x['revision_count']),
            reverse=True
        )

        return sorted_recipes[:top_n]

    def suggest_prompt_improvements(self) -> Dict[str, str]:
        """
        Suggest Writer Agent prompt improvements based on feedback patterns

        Returns:
            Dict with suggested prompt additions
        """
        suggestions = {}

        theme_counts = Counter(self.metrics['feedback_themes'])

        if theme_counts.get('specificity', 0) > 10:
            suggestions['specificity'] = """Add to Writer Agent system prompt:

**Specificity Requirements:**
- ALWAYS name specific tools (not "use an AI tool")
- ALWAYS include company examples (Linear, Vercel, etc.)
- ALWAYS quantify metrics (85% faster, not "much faster")
- NEVER use generic placeholders"""

        if theme_counts.get('metrics', 0) > 10:
            suggestions['metrics'] = """Add to Writer Agent system prompt:

**Metrics Requirements:**
- Every recipe MUST include quantified outcomes
- Format: "X hours → Y minutes (Z% faster)"
- Include ROI calculations where applicable
- Cite source for all metrics"""

        if theme_counts.get('actionability', 0) > 10:
            suggestions['actionability'] = """Add to Writer Agent system prompt:

**Actionability Requirements:**
- Include step-by-step implementation workflow
- List all prerequisites explicitly
- Add "Week 1 Setup" section to every recipe
- Provide troubleshooting guidance"""

        return suggestions

    def export_dashboard(self, output_path: str = "./output/quality_dashboard.md"):
        """Export dashboard as markdown file"""
        dashboard = f"""# Content Quality Dashboard
**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

{self.generate_weekly_report()}

---

## Historical Trends

**Total Production:**
- All-time recipes: {len(self.metrics['review_scores'])}
- All-time avg score: {statistics.mean(self.metrics['review_scores']):.2f}/5.0
- All-time avg revisions: {statistics.mean(self.metrics['revision_cycles']):.2f}

**Improvement Over Time:**
- First 10 recipes avg: {statistics.mean(self.metrics['review_scores'][:10]):.2f} if len(self.metrics['review_scores']) >= 10 else 'N/A'
- Last 10 recipes avg: {statistics.mean(self.metrics['review_scores'][-10:]):.2f} if len(self.metrics['review_scores']) >= 10 else 'N/A'

---

## Suggested Prompt Improvements

{chr(10).join([f'### {area.title()}\n{suggestion}\n' for area, suggestion in self.suggest_prompt_improvements().items()])}

---

## Best Performing Recipes (Golden Example Candidates)

{chr(10).join([f'{i+1}. Score: {recipe["score"]:.2f}, Revisions: {recipe["revision_count"]}, Date: {recipe["timestamp"][:10]}' for i, recipe in enumerate(self.get_best_performing_recipes())])}
"""

        with open(output_path, 'w') as f:
            f.write(dashboard)

        return output_path
