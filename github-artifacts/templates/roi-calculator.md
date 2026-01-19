# ROI Calculator Template

**Purpose**: Calculate payback period and ROI for AI implementations
**Format**: Excel template (.xlsx) with built-in formulas
**Time Required**: 15-20 min per agent/workflow
**Use Case**: Justify AI investment, prioritize implementations, measure success

## What It Calculates

### Core Metrics

1. **Time Savings**: Hours saved per week/month
2. **Cost Savings**: Dollar value of time saved
3. **Implementation Cost**: Setup + maintenance costs
4. **Payback Period**: Weeks/months to break even
5. **Annual ROI**: Return on investment percentage
6. **5-Year Value**: Long-term financial impact

### Real Example

**Content Writer Agent**:
- Time saved: 6 hours/week → 312 hours/year
- Cost savings: 312 hrs × $75/hr = $23,400/year
- Implementation cost: $2,000 (40 hours setup)
- Payback period: 3.4 weeks
- Annual ROI: 1,070%
- 5-year value: $115,000

## Template Structure

### Sheet 1: Quick Calculator

**Inputs:**
```
Agent/Workflow Name: Content Writer Agent
Weekly Time Saved: 6 hours
Hourly Rate: $75
Setup Time: 40 hours
Maintenance Time/Week: 0.5 hours
Tool Costs/Month: $20 (Claude Pro)
```

**Calculated Outputs:**
```
Annual Time Savings: 312 hours
Annual Cost Savings: $23,400
Total Implementation Cost: $2,000
Annual Maintenance Cost: $2,160
Net Annual Savings: $21,240
Payback Period: 3.4 weeks
Annual ROI: 1,062%
5-Year NPV: $103,184
```

### Sheet 2: Detailed Breakdown

#### Time Analysis

| Task | Before AI | After AI | Savings/Week | Annual Savings |
|------|-----------|----------|--------------|----------------|
| Draft posts | 4 hrs | 1 hr | 3 hrs | 156 hrs |
| Research | 2 hrs | 0.5 hrs | 1.5 hrs | 78 hrs |
| Editing | 1 hr | 0.5 hrs | 0.5 hrs | 26 hrs |
| Formatting | 0.5 hrs | 0.1 hrs | 0.4 hrs | 21 hrs |
| **Total** | **7.5 hrs** | **2.1 hrs** | **5.4 hrs** | **281 hrs** |

#### Cost Analysis

| Category | One-Time | Monthly | Annual | 5-Year |
|----------|----------|---------|--------|--------|
| **Costs** | | | | |
| Setup labor | $3,000 | - | - | - |
| Tools (Claude Pro) | - | $20 | $240 | $1,200 |
| Training | $500 | - | - | - |
| Maintenance | - | $38 | $450 | $2,250 |
| **Subtotal** | **$3,500** | **$58** | **$690** | **$3,450** |
| | | | | |
| **Savings** | | | | |
| Time saved | - | $1,950 | $23,400 | $117,000 |
| Opportunity cost | - | $500 | $6,000 | $30,000 |
| **Subtotal** | - | **$2,450** | **$29,400** | **$147,000** |
| | | | | |
| **Net** | **-$3,500** | **$2,392** | **$28,710** | **$143,550** |

#### Payback Timeline

| Week | Cumulative Cost | Cumulative Savings | Net Position |
|------|----------------|-------------------|--------------|
| 0 | -$3,500 | $0 | -$3,500 |
| 1 | -$3,558 | $488 | -$3,070 |
| 2 | -$3,616 | $975 | -$2,641 |
| 3 | -$3,674 | $1,463 | -$2,211 |
| **4** | **-$3,732** | **$1,950** | **-$1,782** |
| 8 | -$3,964 | $3,900 | -$64 |
| **9** | **-$4,022** | **$4,388** | **$366 ✓** |

*Payback achieved in Week 9*

### Sheet 3: Scenario Analysis

| Scenario | Time Saved/Wk | Annual ROI | Payback (Weeks) |
|----------|---------------|------------|-----------------|
| Conservative | 4 hrs | 710% | 13 weeks |
| Expected | 6 hrs | 1,062% | 9 weeks |
| Optimistic | 8 hrs | 1,414% | 6 weeks |

### Sheet 4: Portfolio View

| Agent/Workflow | Weekly Savings | Annual ROI | Payback | Priority |
|----------------|----------------|------------|---------|----------|
| Content Writer | 6 hrs | 1,062% | 9 wks | ✅ High |
| Weekly Reviewer | 2 hrs | 1,250% | 4 wks | ✅ High |
| Design Review | 4 hrs | 890% | 11 wks | ⚠️ Medium |
| Code Review | 8 hrs | 2,100% | 5 wks | ✅ High |
| Meeting Notes | 3 hrs | 670% | 14 wks | ⚠️ Medium |

## Setup Instructions

### 1. Download Template

[Download roi_calculator.xlsx](../templates/roi_calculator.xlsx)

### 2. Gather Baseline Data

**For each workflow:**

```markdown
Current Process:
- Task: Write LinkedIn post
- Frequency: 3x/week
- Time per task: 2 hours
- Who does it: Senior PM ($100/hr)
- Quality issues: 20% need major revisions

Weekly Total: 6 hours
Annual Total: 312 hours
Annual Cost: $31,200
```

### 3. Estimate AI-Assisted Process

```markdown
AI-Assisted Process:
- Task: Write LinkedIn post with agent
- Frequency: 3x/week
- Time per task: 30 min (agent drafts, human refines)
- Who does it: Senior PM ($100/hr)
- Quality issues: 5% need major revisions

Weekly Total: 1.5 hours
Annual Total: 78 hours
Annual Cost: $7,800
```

### 4. Calculate Implementation Costs

**Setup (One-Time):**
```
- Agent configuration: 20 hours @ $100/hr = $2,000
- Context engineering: 10 hours @ $100/hr = $1,000
- Training: 5 hours @ $100/hr = $500
- Testing: 5 hours @ $100/hr = $500
Total: $4,000
```

**Ongoing (Monthly):**
```
- Claude Pro subscription: $20/mo
- Maintenance/refinement: 2 hours @ $100/hr = $200/mo
- Evaluation time: 1 hour @ $100/hr = $100/mo
Total: $320/mo ($3,840/yr)
```

### 5. Run Calculations

Template automatically calculates:
- Net annual savings: $31,200 - $7,800 - $3,840 = $19,560
- Payback period: $4,000 ÷ ($19,560 ÷ 52) = 10.6 weeks
- Annual ROI: ($19,560 ÷ $4,000) × 100 = 489%

## Usage Patterns

### For Individual Contributors

**Use ROI calc to:**
- Justify time spent on AI setup
- Show value to manager
- Prioritize which agents to build first
- Track actual vs predicted savings

**Weekly tracking:**
1. Log actual time saved
2. Update "actuals" column
3. Compare to predictions
4. Adjust future estimates

### For Team Leads

**Use ROI calc to:**
- Prioritize team's AI investments
- Request budget for tools/training
- Measure team productivity gains
- Report to leadership

**Monthly review:**
1. Aggregate team's ROI
2. Identify best-performing agents
3. Share wins with leadership
4. Adjust roadmap based on results

### For Executives

**Use ROI calc to:**
- Justify AI transformation budget
- Compare AI vs hiring decisions
- Set org-wide ROI targets
- Track portfolio performance

**Quarterly review:**
1. Review portfolio ROI
2. Calculate org-wide savings
3. Present to board/investors
4. Allocate resources to high-ROI areas

## Real-World Examples

### Example 1: Product Team (50 people)

**Agents Implemented:**
- PRD Writer (saves 4 hrs/PM/week)
- User Research Synthesizer (saves 6 hrs/PM/week)
- Meeting Summarizer (saves 2 hrs/PM/week)

**Results:**
- Time saved: 600 hrs/week (50 PMs × 12 hrs/week)
- Annual savings: 31,200 hrs × $100/hr = $3.12M
- Implementation cost: $250K (setup + tools + training)
- Payback period: 4.2 weeks
- Annual ROI: 1,148%

**Translation**: "For every $1 invested in AI, we get $11.48 back in year 1"

### Example 2: Design Team (15 people)

**Agents Implemented:**
- Design System Auditor (saves 3 hrs/designer/week)
- Component Generator (saves 4 hrs/designer/week)
- Accessibility Checker (saves 2 hrs/designer/week)

**Results:**
- Time saved: 135 hrs/week (15 designers × 9 hrs/week)
- Annual savings: 7,020 hrs × $85/hr = $596,700
- Implementation cost: $75K
- Payback period: 6.5 weeks
- Annual ROI: 695%

**Translation**: "Design team now 30% more productive, equivalent to adding 4-5 designers"

### Example 3: Content Team (3 people)

**Agents Implemented:**
- Content Writer (saves 6 hrs/writer/week)
- SEO Optimizer (saves 2 hrs/writer/week)
- Social Media Scheduler (saves 1 hr/writer/week)

**Results:**
- Time saved: 27 hrs/week (3 writers × 9 hrs/week)
- Annual savings: 1,404 hrs × $75/hr = $105,300
- Implementation cost: $15K
- Payback period: 7.4 weeks
- Annual ROI: 602%

**Translation**: "Team outputs 2.3x more content with same headcount"

## Advanced: Opportunity Cost Calculation

Some savings are hard to quantify but real:

### Strategic Time

**Before AI**: PM spends 60% on execution, 40% on strategy
**After AI**: PM spends 20% on execution, 80% on strategy

**Value**: Can't measure "better strategy" in hours, but:
- More time for customer conversations
- Deeper competitive analysis
- Better product decisions
- Higher-impact roadmap

**Conservative estimate**: 20% improvement in feature success rate
- If team ships $1M/year in value, AI enables $200K more value

### Quality Improvements

**Before AI**: 15% of designs need major revisions
**After AI**: 3% of designs need major revisions

**Value**:
- Faster time-to-market
- Less rework
- Higher team morale
- Better end product

**Conservative estimate**: 10% reduction in revision cycles
- If design team costs $1M/year, saves $100K in rework

### Scaling Without Hiring

**Before AI**: Need to hire 2 more PMs to handle roadmap
**After AI**: Existing team can handle with AI assistance

**Value**:
- 2 PM salaries: ~$350K/year
- Recruiting costs avoided: ~$40K
- Onboarding time saved: ~6 months productivity

**Total avoided cost**: ~$400K first year

## Common Mistakes

**Mistake 1: Only counting direct time savings**
❌ "Agent saves 5 hours/week"
✅ "Agent saves 5 hours + improves quality + enables strategic work"

**Mistake 2: Overestimating savings**
❌ "Agent will save 100% of time on task"
✅ "Agent will save 60-80% of time (humans still review/refine)"

**Mistake 3: Underestimating setup costs**
❌ "Setup takes 10 hours"
✅ "Setup: 10 hrs + context engineering: 15 hrs + training: 10 hrs + testing: 5 hrs"

**Mistake 4: Not tracking actuals**
❌ Calculate predicted ROI, never verify
✅ Track actual time saved weekly, compare to predictions

**Mistake 5: Ignoring maintenance**
❌ Assume agent works forever with zero effort
✅ Budget 1-2 hrs/week for refinement, evaluation, updates

## Integration with Other Artifacts

**Evals Rubric**: Quality improvements → quantify in ROI
**Weekly Reviewer**: Track actual time savings → feed into ROI calc
**Navigator Framework**: Prioritize high-ROI, high-readiness opportunities

## Presentation Tips

### For Leadership

**Slide 1: The Opportunity**
```
Current State:
- Team size: 50 people
- Labor cost: $5M/year
- 40% time on routine tasks

AI Opportunity:
- Automate 60% of routine work
- Free up 9,600 hours/year
- Value: $1.2M annually
```

**Slide 2: The Investment**
```
Year 1 Costs:
- Setup: $250K
- Tools: $50K
- Training: $100K
Total: $400K

Year 1 Savings: $1.2M
Net Year 1: $800K profit
Payback: 4 months
```

**Slide 3: The Returns**
```
3-Year Projection:
- Year 1: $800K net
- Year 2: $1.1M net (less setup, more adoption)
- Year 3: $1.3M net (full maturity)
Total: $3.2M value creation
```

### For Team

**Simple Message**:
```
"If we implement these 3 agents:
- We save 12 hours/week collectively
- That's 624 hours/year
- Worth $62,400 at our rates
- Setup takes 60 hours ($6,000)
- Pays back in 4.8 weeks
- We do 20% more work with same team"
```

## License

MIT - Use freely, adapt for your team
