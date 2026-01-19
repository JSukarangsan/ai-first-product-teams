# Weekly Reviewer Agent

**Purpose**: Automated weekly strategic planning and content review
**Type**: Scheduled agent (Sunday 5pm trigger)
**Tools Required**: File system access, Google Sheets MCP, Notion MCP
**Time Savings**: 2-3 hours/week → 5 min automated + 15 min review

## What It Does

Analyzes your week's work activity (ideas captured, content created, use cases added) and generates a strategic digest with specific recommendations for next week's priorities.

## When To Use

- **Weekly planning**: Every Sunday evening, automated
- **Sprint reviews**: End of 2-week sprints for product teams
- **Monthly reviews**: Scaled up for quarterly planning
- **Team standups**: Modified for team-wide activity summaries

## How It Works

### 1. Review This Week (Automated)

The agent scans:
- **Ideas Captured**: Files created in `content/ideas/backlog/` this week
- **Content Created**: Drafts and published pieces in content directories
- **Use Cases Updated**: Google Sheets rows added via MCP
- **Notion Activity**: Recent saves, bookmarks via Notion MCP

### 2. Analyze Performance

If you track engagement metrics:
- What content types performed best?
- What topics resonated?
- Extract patterns for strategic decisions

### 3. Check Strategy Alignment

Reads your strategy file (e.g., `context/strategy/q4-2025.md`):
- Are this week's ideas aligned with quarterly goals?
- Which strategic themes have sufficient content?
- What gaps exist?

### 4. Plan Next Week

Generates specific recommendations:
- 3-5 content pieces to create (with timing)
- Which backlog ideas should move to ready
- Which use cases should inform content
- Research/prep tasks needed

## Output Format

Saves to `content/digests/weekly-[YYYY-MM-DD].md`:

```markdown
# Weekly Digest - [Date]

## 📊 This Week's Activity

### Ideas Captured
- **Total new ideas**: 12
- **High-priority**: 4 aligned with Q4
- **Themes emerging**: AI workflow automation, design systems

**Notable ideas:**
1. "8 Agentic Patterns" - Strong framework, ready for LinkedIn series
2. "Navigator Framework" - Unique 2x2, can be visual asset

### Content Created
- **Drafts**: 3 (LinkedIn, Twitter)
- **Published**: 2 (LinkedIn)

**This week's content:**
- LinkedIn: "Why Coordination is the Missing Piece" - High engagement
- Twitter: "4 C's Framework thread" - Moderate reach

### Use Cases Added
- **New use cases**: 5
- **Industries**: SaaS, Healthcare, Fintech
- **Content opportunities**: Healthcare compliance angle untapped

### Notion Updates
- **Saved ideas/bookmarks**: 8
- **Worth developing**: "Linear's Living PRDs" example

## 🎯 Q4 Strategy Check

**Quarterly Priorities** (from q4-2025.md):
- Thought leadership on AI product teams: ✅ Good coverage
- VP-level positioning content: ⚠️ Needs more
- Case studies with metrics: ⚠️ Only 1 published

**Gaps Identified:**
- Need more content on: Hiring AI-first teams
- Missing format: Newsletter deep dives
- Underrepresented audience: VP Product Ops

**Alignment Score**: 7/10 - Strong progress, need more VP positioning

## 📅 Next Week's Plan

### Recommended Content (Priority Order)

**Monday:**
- **Post**: "How VP Product Ops Roles Are Changing in 2026"
- **Format**: LinkedIn (800 words)
- **Why**: Direct positioning for target role
- **Based on**: Org analysis research + Q4 priority

**Wednesday:**
- **Post**: "Living PRDs at Linear: A Case Study"
- **Format**: LinkedIn with visual
- **Why**: Concrete example, shareable
- **Based on**: Notion bookmark + backlog idea

**Friday:**
- **Post**: "8 Agentic Patterns" (Pattern 1-2)
- **Format**: Twitter thread
- **Why**: Start serialized framework content
- **Based on**: Ready research doc

### Ideas to Develop
Move these from backlog to ready:
1. "Hiring AI PMs" - needs: interview 2-3 AI PMs for quotes
2. "Design Systems for AI" - needs: Figma examples

### Use Cases to Feature
- Healthcare + HIPAA compliance: Great for LinkedIn thought leadership
- Fintech + fraud detection: Could be newsletter case study

### Research/Prep Needed
- [ ] Interview 2 AI PMs about hiring criteria
- [ ] Create visual for Navigator Framework
- [ ] Pull metrics from Evissa content engine

## 💡 Strategic Insights

**What's Working:**
- Frameworks content (4 C's, 8 Patterns) getting strong saves/shares
- Mixing strategy + tactical examples resonates

**What to Adjust:**
- Need more VP-level positioning (not just IC content)
- Underutilizing case studies (only 1 of 3 published)

**Opportunities This Week:**
- Linear example is trending topic, strike while hot
- Healthcare compliance angle is uncontested (low competition)

## 🎬 Quick Wins

**Can create in <30 min:**
- "3 Signs Your PM Team Needs AI Ops" (hook ready)
- "Coordination vs Craft: Why Teams Focus on Wrong Thing" (mini-essay)

**Can repurpose:**
- 4 C's Framework → visual carousel for LinkedIn
- Agentic Patterns research → 8-part Twitter thread series

---

*Next digest: Sunday, [Date] 5pm*
```

## Setup Instructions

### 1. Create Agent File

Save as `.claude/agents/weekly-reviewer.md` in your project:

```yaml
---
name: weekly-reviewer
description: Generate weekly digest and strategic plan
tools: [Read, Write, Grep, mcp__google-sheets, mcp__notion]
schedule: "0 17 * * 0"  # Sunday 5pm (cron format)
---

[Paste agent instructions from above]
```

### 2. Configure File Paths

Update these paths for your project structure:

```markdown
Ideas: content/ideas/backlog/
Drafts: content/drafts/
Published: content/published/
Strategy: context/strategy/q4-2025.md
Output: content/digests/
```

### 3. Set Up MCP Connections

**Google Sheets** (for use cases):
```json
{
  "mcpServers": {
    "google-sheets": {
      "spreadsheetId": "YOUR_SHEET_ID",
      "range": "UseCases!A:F"
    }
  }
}
```

**Notion** (for bookmarks):
```json
{
  "mcpServers": {
    "notion": {
      "auth": {
        "token": "secret_xxx"
      }
    }
  }
}
```

### 4. Test Run

Manual trigger before automating:

```bash
# Trigger agent manually first time
claude agent run weekly-reviewer

# Review output
cat content/digests/weekly-$(date +%Y-%m-%d).md
```

### 5. Schedule Automation

**Option A: Cron (Linux/Mac)**
```bash
# Edit crontab
crontab -e

# Add line (Sunday 5pm)
0 17 * * 0 cd /path/to/project && claude agent run weekly-reviewer
```

**Option B: GitHub Actions** (for team use)
```yaml
name: Weekly Digest
on:
  schedule:
    - cron: '0 17 * * 0'  # Sunday 5pm UTC
jobs:
  digest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run Weekly Reviewer
        run: claude agent run weekly-reviewer
      - name: Commit Digest
        run: |
          git add content/digests/
          git commit -m "Weekly digest $(date +%Y-%m-%d)"
          git push
```

**Option C: Manual** (if you prefer control)
```bash
# Run every Sunday evening
claude agent run weekly-reviewer
```

## Customization Options

### For Product Teams

Modify to track:
- PRs merged
- Features shipped
- Sprint velocity
- Bug closure rate

```markdown
**Sprint Metrics:**
- PRs merged: [count]
- Features shipped: [list]
- Velocity: [story points]
- Bug closure: [count]
```

### For Design Teams

Track:
- Designs reviewed
- Components added to system
- User research sessions
- Figma files updated

```markdown
**Design Activity:**
- Designs reviewed: [count]
- Components added: [list]
- Research sessions: [count]
- System updates: [summary]
```

### For Agencies

Track per client:
- Client deliverables
- Billable hours
- Project milestones
- Client communications

```markdown
**Client Activity:**

**Client A:**
- Deliverables: [list]
- Hours: [billable/total]
- Milestone: [status]

**Client B:**
[same format]
```

## Success Metrics

**Time Saved:**
- Manual weekly planning: 2-3 hours
- Automated digest: 5 min generation + 15 min review
- **Savings**: 85-90% time reduction

**Quality Improvements:**
- Strategic alignment increases (measured by goal coverage)
- Fewer missed opportunities (backlog items move to execution)
- Consistent weekly rhythm (planning becomes habit)

**Team Impact:**
- Shared digest creates alignment
- Everyone sees priorities and rationale
- Decisions documented automatically

## Common Issues

**Issue**: Agent doesn't find files
**Fix**: Check file paths match your structure

**Issue**: MCP connections fail
**Fix**: Verify API tokens, test connections separately

**Issue**: Digest too generic
**Fix**: Add more specific strategy context in `q4-2025.md`

**Issue**: Recommendations not actionable
**Fix**: Template more specific prompts ("Write post on X" not "create content")

## Related Artifacts

- [Content Writer Agent](./content-writer.md) - Implements weekly plan
- [ROI Calculator Template](../templates/roi-calculator.xlsx) - Measures agent value
- [Evals Rubric](../templates/evals-rubric.xlsx) - Quality check digest outputs

## Example Results

Real example from production use:

**Week 1 Output**: Identified "8 Agentic Patterns" as high-priority content, recommended LinkedIn series
**Result**: Series generated 40K impressions, 12 inbound leads

**Week 3 Output**: Flagged "VP positioning" gap, recommended "How VP Roles Are Changing"
**Result**: Post led to 3 VP-level conversations, 1 interview request

**Week 5 Output**: Recommended repurposing 4 C's Framework as visual carousel
**Result**: 3x engagement vs text-only posts

## License

MIT - Use freely, adapt for your team
