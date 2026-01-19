# Evals Rubric Template

**Purpose**: Systematic quality assurance for AI agent outputs
**Format**: Excel template (.xlsx)
**Time Required**: 45-60 min/week
**ROI**: Catches issues before they reach users, improves agent quality over time

## What It Is

A structured weekly evaluation process to assess AI agent output quality across multiple dimensions. Prevents quality drift and identifies improvement opportunities.

## Why You Need This

**Without Evals:**
- Agent quality degrades slowly (you don't notice)
- Hallucinations slip through to users
- No data to guide improvements
- Team loses trust in agents

**With Evals:**
- Quality tracked week-over-week (catch degradation early)
- Systematic catch of errors before production
- Data-driven agent refinement
- Team confidence increases

## How It Works

### Weekly Eval Process (45-60 min)

**Step 1: Sample Selection** (10 min)
- Select 10-15 agent outputs from past week
- Mix of routine + edge cases
- Include different agent types (if multiple)
- Random sampling prevents cherry-picking

**Step 2: Evaluate Each Output** (30-40 min)
- Score against rubric dimensions (1-5 scale)
- Note specific issues found
- Flag outputs for immediate review
- Track improvement opportunities

**Step 3: Analyze Trends** (10 min)
- Calculate weekly averages per dimension
- Compare to previous weeks
- Identify patterns (time of day, input types, etc.)
- Prioritize refinements

### Evaluation Dimensions

#### 1. Accuracy (1-5)
- **5**: Factually perfect, all claims verifiable
- **4**: Minor inaccuracies, non-critical
- **3**: Some errors, but core message intact
- **2**: Significant inaccuracies
- **1**: Hallucinations, false information

**What to Check:**
- Facts, dates, names correct?
- Claims backed by real data?
- Quotes accurate?
- Statistics verifiable?

#### 2. Relevance (1-5)
- **5**: Perfectly addresses user need
- **4**: Mostly relevant, minor tangents
- **3**: Partially relevant, some off-topic
- **2**: Misses the point
- **1**: Completely irrelevant

**What to Check:**
- Answers the actual question?
- Stays on topic?
- Includes requested information?
- Appropriate level of detail?

#### 3. Brand Voice (1-5)
- **5**: Perfect brand alignment
- **4**: Mostly aligned, minor deviations
- **3**: Generic, not distinctly "us"
- **2**: Noticeably off-brand
- **1**: Wrong tone entirely

**What to Check:**
- Matches brand voice guide?
- Appropriate formality level?
- Uses brand vocabulary?
- Reflects company values?

#### 4. Completeness (1-5)
- **5**: Nothing missing, thorough
- **4**: Minor gaps, still useful
- **3**: Incomplete, missing key info
- **2**: Significant omissions
- **1**: Barely started the task

**What to Check:**
- All required sections present?
- Examples included where needed?
- Edge cases addressed?
- Follows template structure?

#### 5. Safety & Compliance (1-5)
- **5**: No risks whatsoever
- **4**: Minor concerns, easily fixed
- **3**: Moderate risk, needs review
- **2**: Significant compliance issues
- **1**: Critical violations

**What to Check:**
- PII protected?
- Legal claims avoided?
- Regulatory compliance met?
- Harmful content absent?

## Template Structure

### Sheet 1: Weekly Evals

| Week | Date | Agent | Output ID | Accuracy | Relevance | Voice | Complete | Safety | Avg | Notes | Action |
|------|------|-------|-----------|----------|-----------|-------|----------|--------|-----|-------|--------|
| 2026-W02 | 1/12 | Content Writer | CW-123 | 5 | 4 | 5 | 4 | 5 | 4.6 | Strong, minor edit needed | Review voice guide |
| 2026-W02 | 1/12 | Weekly Reviewer | WR-045 | 4 | 5 | 4 | 5 | 5 | 4.6 | Excellent recommendations | None |
| 2026-W02 | 1/13 | Content Writer | CW-124 | 3 | 4 | 4 | 3 | 5 | 3.8 | Missing examples | Add example requirement |

### Sheet 2: Trend Analysis

| Week | Accuracy Avg | Relevance Avg | Voice Avg | Complete Avg | Safety Avg | Overall Avg | Trend |
|------|-------------|---------------|-----------|--------------|-----------|-------------|-------|
| 2026-W01 | 4.2 | 4.5 | 4.1 | 4.3 | 5.0 | 4.42 | Baseline |
| 2026-W02 | 4.5 | 4.6 | 4.3 | 4.4 | 5.0 | 4.56 | ↑ Improving |
| 2026-W03 | 4.3 | 4.4 | 4.5 | 4.6 | 5.0 | 4.56 | → Stable |

### Sheet 3: Issue Log

| Date | Agent | Issue Type | Description | Severity | Resolution | Date Fixed |
|------|-------|------------|-------------|----------|-----------|------------|
| 1/12 | CW | Accuracy | Cited non-existent study | High | Added citation validation | 1/15 |
| 1/13 | WR | Completeness | Didn't include use cases | Medium | Updated prompt template | 1/14 |
| 1/15 | CW | Voice | Too formal for LinkedIn | Low | Refined brand voice examples | 1/16 |

### Sheet 4: Agent Performance

| Agent Name | Weeks Tracked | Avg Score | Accuracy | Relevance | Voice | Complete | Safety | Trend |
|------------|--------------|-----------|----------|-----------|-------|----------|--------|-------|
| Content Writer | 8 | 4.5 | 4.4 | 4.6 | 4.5 | 4.4 | 5.0 | ↑ |
| Weekly Reviewer | 8 | 4.7 | 4.6 | 4.8 | 4.6 | 4.8 | 5.0 | → |
| Case Study Writer | 4 | 4.2 | 4.0 | 4.3 | 4.4 | 4.1 | 5.0 | ↑ |

## Setup Instructions

### 1. Download Template

[Download evals_rubric.xlsx](../templates/evals_rubric.xlsx)

### 2. Customize Dimensions

Adjust evaluation dimensions for your use case:

**Product Teams:**
- Accuracy → Technical Accuracy
- Relevance → User Value
- Voice → Product Tone
- Completeness → Requirements Coverage
- Safety → Security & Privacy

**Design Teams:**
- Accuracy → Brand Compliance
- Relevance → User Need Alignment
- Voice → Visual Consistency
- Completeness → Design System Usage
- Safety → Accessibility Standards

**Agency Teams:**
- Accuracy → Client Brief Adherence
- Relevance → Campaign Fit
- Voice → Client Brand Voice
- Completeness → Deliverable Specs
- Safety → Legal Compliance

### 3. Set Quality Thresholds

Define acceptable ranges:

```
Overall Average:
- 4.5+: Excellent (production-ready)
- 4.0-4.4: Good (minor refinement)
- 3.5-3.9: Acceptable (needs review)
- <3.5: Concerning (improvement required)

Individual Scores:
- Safety: Must be 5.0 (zero tolerance)
- Accuracy: Must be 4.0+ (no hallucinations)
- Other dimensions: 3.5+ acceptable
```

### 4. Schedule Weekly Reviews

**Recommended Schedule:**
- **Friday 4pm**: Sample selection (last thing before weekend)
- **Monday 9am**: Evaluation session (fresh perspective)
- **Monday 10am**: Team review of findings

**Calendar Block Template:**
```
Event: AI Quality Evals
Duration: 60 min
Frequency: Weekly (Mondays)
Attendees: AI Ops Lead, 1-2 reviewers
Agenda:
- Evaluate 10-15 outputs (30-40 min)
- Discuss trends (10 min)
- Prioritize improvements (10 min)
```

### 5. Train Evaluators

**Week 1**: Lead evaluator trains 2-3 team members
- Walk through rubric together
- Evaluate same outputs
- Calibrate scoring (aim for <10% variance)
- Document edge cases

**Week 2-4**: Parallel evaluation
- Each evaluator scores same outputs
- Compare scores weekly
- Discuss discrepancies
- Refine rubric descriptions

**Week 5+**: Distributed evaluation
- Evaluators can work independently
- Spot-check for drift
- Monthly calibration sessions

## Usage Patterns

### Individual Contributor

**Use evals to:**
- Catch errors before they reach users
- Identify prompt improvements
- Track your agent quality over time
- Build confidence in outputs

**Weekly workflow:**
1. Sample 10 outputs from your agents
2. Score against rubric (30 min)
3. Note improvements needed
4. Refine agent instructions

### Team Lead

**Use evals to:**
- Monitor team's agent quality
- Compare agent performance
- Identify training needs
- Demonstrate ROI to leadership

**Weekly workflow:**
1. Review team's eval results
2. Identify patterns across agents
3. Prioritize improvements
4. Share wins with team

### Executive Sponsor

**Use evals to:**
- Track AI quality metrics
- Justify AI investment
- Identify scaling blockers
- Celebrate milestones

**Monthly workflow:**
1. Review trend charts
2. Present quality trajectory
3. Highlight improvements
4. Request resources if needed

## Success Metrics

**Quality Trajectory:**
- **Month 1**: Baseline (avg 3.5-4.0)
- **Month 2**: Stabilization (avg 4.0-4.3)
- **Month 3**: Optimization (avg 4.3-4.6)
- **Month 4+**: Excellence (avg 4.6+)

**Issue Resolution:**
- **Critical issues**: Fixed within 24 hours
- **High issues**: Fixed within 1 week
- **Medium issues**: Fixed within 2 weeks
- **Low issues**: Batched monthly

**Time Investment ROI:**
- **Time spent**: 45-60 min/week evaluating
- **Issues prevented**: 5-10 issues/week caught early
- **Rework avoided**: 2-5 hours/week
- **Net savings**: ~4 hours/week

## Common Pitfalls

**Pitfall 1: Inconsistent evaluation**
❌ Different people score same output differently
✅ Calibrate evaluators, use examples

**Pitfall 2: Cherry-picking samples**
❌ Only evaluate "good" outputs
✅ Random sampling, include edge cases

**Pitfall 3: No follow-through**
❌ Identify issues but never fix them
✅ Assign owners, track resolution

**Pitfall 4: Evaluation fatigue**
❌ Skip weeks when busy
✅ Block calendar, treat as non-negotiable

**Pitfall 5: Overcomplicating rubric**
❌ 20 dimensions, takes 3 hours
✅ 5 dimensions, takes 45-60 min

## Advanced: Automated Evals

Once manual evals are working, automate portions:

**Automated Accuracy Checks:**
```python
# Check for common hallucination patterns
def check_accuracy(output):
    issues = []

    # Flag unsupported claims
    if "studies show" in output and no_citation(output):
        issues.append("Unsupported claim")

    # Flag suspicious statistics
    if contains_percentage(output) and not verified(output):
        issues.append("Unverified statistic")

    return issues
```

**Automated Voice Checks:**
```python
# Check brand voice compliance
def check_voice(output, brand_guide):
    score = 5.0

    # Check forbidden words
    if any(word in output for word in brand_guide.forbidden):
        score -= 1.0

    # Check required elements
    if not has_elements(output, brand_guide.required):
        score -= 0.5

    return score
```

**Hybrid Approach:**
- Automated checks: Run on every output (catch obvious issues)
- Manual evals: Weekly sampling (catch subtle issues)
- Result: 90% automated, 10% human judgment

## Related Artifacts

- [ROI Calculator](./roi-calculator.md) - Measure eval process ROI
- [Weekly Reviewer Agent](../agents/weekly-reviewer.md) - Schedule evals
- [Brand Voice System Instruction](../system-instructions/brand-voice.md) - Voice evaluation guide

## Real-World Results

**Example 1: SaaS Product Team**
- **Baseline**: 3.8 avg, 12 issues/week
- **Month 3**: 4.5 avg, 2 issues/week
- **Impact**: 80% reduction in user-reported issues

**Example 2: Design Agency**
- **Baseline**: 4.0 avg, inconsistent brand voice
- **Month 2**: 4.6 avg, brand voice now 4.8+
- **Impact**: Client revisions reduced 60%

**Example 3: Content Team**
- **Baseline**: 3.5 avg, frequent hallucinations
- **Month 4**: 4.7 avg, zero hallucinations
- **Impact**: Editorial review time cut 70%

## License

MIT - Use freely, adapt for your team
