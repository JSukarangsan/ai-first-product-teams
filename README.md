# AI-First Product Teams Playbook - Agent System

Autonomous multi-agent content production system for creating comprehensive AI implementation guides for CPOs and product leaders.

## Overview

This agent system produces high-quality, operator-friendly resource content using a 4-agent evaluator loop:

1. **Curator Agent** - Researches source materials and extracts actionable insights
2. **Writer Agent** - Creates resource-format content (not marketing, not social)
3. **Reviewer Agent** - Evaluates quality (4.5/5 threshold), provides improvement feedback
4. **Content Strategy Agent** - Ensures proper IA, structure, and operator experience

## Architecture

```
CSV Use Cases → Curator Research → Writer Draft → Reviewer Evaluate
                                      ↑                  ↓
                                      └─── Revise ←──────┘
                                               ↓
                                    Content Strategy Polish → Final Recipe
```

**Evaluator Loop**: Writer → Reviewer → (revise if score <4.5) → repeat up to 3 times

## Features

### Agent Capabilities

**Writer Agent:**
- Resource format enforcement (clear, concise, actionable)
- 3-level maturity stages (AI-Assisted → Semi-Automated → Fully Automated)
- Real company examples and specific metrics
- Cross-reference generation

**Reviewer Agent:**
- 5-dimension scoring (Helpfulness, Specificity, Actionability, Format, Completeness)
- Weighted scoring with 4.5/5 threshold
- Structured feedback with improvement suggestions
- Pass/fail determination

**Curator Agent:**
- CSV data loading and filtering
- Batch research with context management
- Pattern identification across use cases
- Gap analysis and cross-referencing

**Content Strategy Agent:**
- IA Linter with automated quality checks
- Navigation depth analysis (max 3 clicks)
- Cognitive load checking (max 7 H2 sections)
- Cross-reference validation
- Scannability assessment

### Quality Dashboard

**Tracks:**
- Production metrics (recipes produced, avg scores, revision cycles)
- Feedback themes (specificity, metrics, actionability)
- Content drift detection (quality variance alerts)
- Best performing recipes (golden example candidates)

**Outputs:**
- Weekly quality reports
- Prompt improvement suggestions
- Historical trends
- Performance dashboards

## Setup

### Prerequisites

- Python 3.9+
- Anthropic API key
- CSV data file with AI use cases

### Installation

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env
# Edit .env with your API key and CSV path

# 3. Test system
python test_agent_system.py
```

### Environment Variables

```bash
ANTHROPIC_API_KEY=your_api_key_here
REVIEWER_SCORE_THRESHOLD=4.5
MAX_REVISION_CYCLES=3
CSV_DATA_PATH=/path/to/use_cases.csv
OUTPUT_PATH=./output
```

## Usage

### Single Recipe Production

```python
from agents import AgentOrchestrator

orchestrator = AgentOrchestrator(score_threshold=4.5)

result = orchestrator.produce_recipe(
    use_case_data={
        'Use Case Name': 'PRD Automation',
        'Category': 'Product & Design',
        'Core Pain Point': 'Writing PRDs takes 3-4 hours',
        'Tool Stack': 'Claude Projects, Linear API',
        'Outcome': '85% time reduction',
        # ... more fields
    },
    golden_examples="...",
    verbose=True
)

print(f"Final Score: {result['final_score']}")
print(result['final_content'])
```

### Batch Production

```python
from agents import AgentOrchestrator, CuratorAgent

# Load use cases from CSV
curator = CuratorAgent()
use_cases = curator.load_csv_data(
    csv_path='./data/use_cases.csv',
    filters={'Category': ['Product & Design']}
)

# Produce all recipes
orchestrator = AgentOrchestrator()
results = orchestrator.batch_produce(
    use_cases=use_cases,
    output_dir='./output/recipes',
    verbose=True
)

# View metrics
metrics = orchestrator.get_metrics()
print(f"Avg Score: {metrics['calculated_avg_score']:.2f}")
```

### Quality Monitoring

```python
from agents.quality_dashboard import ContentQualityDashboard

dashboard = ContentQualityDashboard()

# Log production run
dashboard.log_production_run(results)

# Generate weekly report
report = dashboard.generate_weekly_report()
print(report)

# Export dashboard
dashboard.export_dashboard('./output/quality_dashboard.md')
```

## Content Format

### Recipe Structure

All recipes follow this format:

```markdown
# Recipe: [Name]

## Pain Point
[Current manual behavior and time cost]

## AI-Powered Workflow

**Level 1: AI-Assisted Manual**
[Direct Claude/ChatGPT usage, 2-3 hour → 45 min]

**Level 2: Semi-Automated**
[Claude Skills, custom GPTs, 45 min → 15 min]

**Level 3: Fully Automated**
[Agent workflows, MCP integrations, 15 min → 5 min review]

## Tool Stack
- [Specific tool 1]
- [Specific tool 2]
- [Specific tool 3]

## Outcomes
- Time savings: [X hours → Y minutes (Z% faster)]
- Quality improvement: [Metric]
- ROI: [Calculation]

## Implementation Companion
- Setup Checklist (15 steps)
- Prompt Library (copy-paste prompts)
- Evaluation Rubric (Week 1, Month 1, Month 3)
- Troubleshooting Guide (10 common issues)

## Related Content
- [Link to related recipe]
- [Link to framework]
- [Link to technical artifact]
```

### Quality Standards

**Must Include:**
- Real company examples (Linear, Vercel, GitHub, etc.)
- Specific metrics (85% faster, $26K savings)
- Tool names (not "use an AI tool")
- Before/after comparisons
- Cross-references

**Must Avoid:**
- Generic advice
- Marketing speak
- Vague promises
- Theoretical only
- Social media tone

## Testing

```bash
# Run full test suite
python test_agent_system.py

# Test individual components
python -c "from agents import WriterAgent; agent = WriterAgent(); print('✅ Writer Agent loaded')"
python -c "from agents import ReviewerAgent; agent = ReviewerAgent(); print('✅ Reviewer Agent loaded')"
python -c "from agents import CuratorAgent; agent = CuratorAgent(); print('✅ Curator Agent loaded')"
python -c "from agents import ContentStrategyAgent; agent = ContentStrategyAgent(); print('✅ Content Strategy Agent loaded')"
```

## Project Structure

```
.
├── agents/
│   ├── __init__.py
│   ├── base_agent.py           # Base agent class
│   ├── writer_agent.py         # Resource content writer
│   ├── reviewer_agent.py       # Quality evaluator
│   ├── curator_agent.py        # Research specialist
│   ├── content_strategy_agent.py  # IA expert with linter
│   ├── orchestrator.py         # Evaluator loop coordinator
│   └── quality_dashboard.py    # Quality monitoring
├── output/
│   ├── recipes/                # Generated recipes
│   ├── quality_metrics.json    # Quality tracking
│   └── quality_dashboard.md    # Dashboard export
├── test_agent_system.py        # Test script
├── requirements.txt            # Python dependencies
├── .env.example                # Environment template
└── README.md                   # This file
```

## Cost Projections

**Per Recipe:**
- Curator research: ~2K tokens
- Writer initial draft: ~4K tokens
- Reviewer evaluation: ~2K tokens
- Revisions (avg 1.5): ~6K tokens
- **Total: ~14K tokens ≈ $0.04 per recipe**

**Batch Production (82 recipes):**
- Total tokens: ~1.1M tokens
- Estimated cost: ~$3.28
- Time savings vs manual: 300+ hours

## Success Metrics

**Quality Targets:**
- Avg review score: 4.5+/5.0
- Pass rate (first try): 60%+
- Avg revision cycles: <2.0
- Format compliance: 95%+

**Production Targets:**
- Recipes per hour: 10-15 (with agent system)
- Manual time savings: 95%+ (300 hrs → 15 hrs)
- Quality consistency: Low variance (<0.3)

## Enhancement Roadmap

**Implemented (Phase 1A):**
- ✅ Base agent infrastructure
- ✅ 4-agent evaluator loop
- ✅ Quality dashboard
- ✅ IA Linter
- ✅ Maturity stages format
- ✅ Test suite

**Planned (Phase 2A):**
- [ ] Decision Framework Navigator
- [ ] Implementation Companion templates
- [ ] ROI Projection Calculator integration
- [ ] Cross-Pollination auto-linking
- [ ] "Proven By" validation system

**Planned (Phase 3A):**
- [ ] Jon's work integration (Evissa, NYT examples)
- [ ] Weekly Recipe distribution prep
- [ ] Community contribution model

## License

MIT - Use freely, adapt for your team

---

**Built with Claude Agent SDK for autonomous content production at scale**
