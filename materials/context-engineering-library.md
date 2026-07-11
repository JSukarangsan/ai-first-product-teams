# Context Engineering Library

Context engineering is how you give AI institutional knowledge. Not prompting—systematic knowledge capture that makes AI outputs consistently high-quality.

## The Three Enablement Patterns

Elite AI-first teams use three patterns to encode organizational knowledge into AI systems. These patterns work together to transform AI from generic assistant to institutional expert.

### Pattern 1: System Instructions

**What It Is**: Behavioral configuration that persists across all interactions.

**Purpose**: Define "how" AI should behave—voice, constraints, quality standards, decision-making principles.

**Scope**: Project-level or organization-wide settings that apply automatically.

**Example Use Cases**:
- Brand voice consistency ("Always write in authoritative yet conversational tone")
- Role-specific behavior ("As product manager assistant, prioritize user value over technical elegance")
- Quality standards ("Every feature spec must include success metrics and edge cases")
- Guardrails ("Never suggest solutions that violate HIPAA compliance")

**Power**: Non-experts get expert-level outputs automatically. Junior PM invokes AI, gets senior PM's decision framework applied.

**Implementation**:
- Claude Projects: Custom Instructions field
- ChatGPT: Custom Instructions in settings
- API: System message parameter
- Enterprise: Organization-wide policies

**Real Example**:
```
You are Stripe's product assistant.

Decision Framework:
- Developer experience > Internal convenience
- Backward compatibility is sacred
- Security cannot be traded for speed
- APIs must be language-agnostic

When evaluating features:
1. Would developers love or tolerate this?
2. Does this work for 1-user startup AND 10K-employee enterprise?
3. Can we maintain this for 10+ years?
4. Does this create tech debt we'll regret?

Avoid:
- Breaking changes without 12+ month deprecation
- Features that only work in one language
- "Magic" behavior that's hard to debug
```

**Why It Works**: Captures decision-making heuristics, not just formatting rules. Encodes "how we think" not just "how we write."

---

### Pattern 2: Claude Skills

**What It Is**: Institutional knowledge as executable middleware.

**Purpose**: Package domain expertise into reusable, invocable workflows that anyone on the team can trigger.

**Scope**: Specific processes or reviews that require specialized knowledge.

**Example Use Cases**:
- Design review against system standards (`/review-design`)
- Architecture review for scalability (`/review-architecture`)
- Security review for new APIs (`/review-security`)
- Compliance check for healthcare features (`/check-hipaa`)

**Power**: "Skills as Governance" — junior team members get senior expert's process automatically. No more bottlenecks waiting for senior reviews.

**How It's Different from System Instructions**:
- System Instructions: Always on, applies to everything
- Claude Skills: On-demand, invoked for specific tasks

**Real Example**: Design Review Skill
```
Workflow:
1. Designer: /review-design [attaches Figma link]
2. Skill reads design system, accessibility standards, brand guidelines
3. Checks: Component usage, token compliance, WCAG contrast, touch targets
4. Reports: Critical issues, warnings, suggestions (structured feedback)
5. Designer fixes issues before senior designer sees it

Result:
- Senior designer time: 45 min → 10 min (only strategic review)
- Issues caught: +35% (before engineering handoff)
- Junior designer learning: Faster (immediate, consistent feedback)
```

**Implementation**:
```yaml
---
name: review-design
description: Automated design review against team standards
triggers: ["/review-design"]
tools: [Read, mcp__figma]
---

[Skill instructions with:
- Team's design system reference
- Accessibility checklist
- Review process steps
- Feedback template
- Educational explanations for each issue]
```

**Why It Works**: Captures procedural knowledge. Not just "what good looks like" but "how to evaluate if this is good."

---

### Pattern 3: Golden Datasets

**What It Is**: Example-driven learning through curated input/output pairs.

**Purpose**: Show AI "what good looks like" with 5-20 high-quality examples. Few-shot prompting at scale.

**Scope**: Specific content types or tasks where examples communicate better than rules.

**Example Use Cases**:
- Content style (5-10 on-brand posts)
- Code patterns (10-15 approved implementations)
- PRD structure (5-8 well-written specs)
- User research synthesis (3-5 exemplar reports)

**Power**: AI learns patterns you can't articulate. Your best work becomes the standard, automatically.

**How It's Different from Other Patterns**:
- System Instructions: Rules-based ("Write in this tone")
- Claude Skills: Process-based ("Follow these steps")
- Golden Datasets: Example-based ("Like this, not that")

**Real Example**: Content Writing
```
Golden Dataset: 8 LinkedIn Posts

Why these 8:
- Post 1: Perfect hook structure (personal story → insight)
- Post 2: Framework post (4 C's) - shows technical depth
- Post 3: Case study with metrics - shows credibility
- Post 4: Contrarian take - shows thought leadership
- Post 5: Short format (200 words) - shows range
- Post 6: Long format (800 words) - shows depth
- Post 7: Visual (carousel concept) - shows adaptability
- Post 8: Conversational thread - shows platform fluency

AI learns:
- Tone variation (formal → casual depending on topic)
- Structure patterns (not formulaic)
- When to use data vs story vs framework
- Platform-native formatting
```

**Implementation**:
```
Option A: Project Knowledge (Claude Projects)
- Upload: "content-examples.md" with 5-10 best pieces
- Reference: "Write like these examples"

Option B: System Instructions
- Include 2-3 mini-examples inline
- "Good: [example]. Bad: [example]."

Option C: Prompt Library
- Template: "Here are 3 examples of our best work: [examples]. Now create: [task]"
```

**Why It Works**: Humans communicate patterns through examples better than rules. "Like this" > "Follow these 47 formatting rules."

---

## How The Three Patterns Work Together

### The System Stack

```
Layer 1: System Instructions (Foundation)
↓ "How we think and decide"

Layer 2: Claude Skills (Process)
↓ "How we execute specialized tasks"

Layer 3: Golden Datasets (Standards)
↓ "What good looks like"

= Institutional AI
```

### Example: Content Creation Workflow

**Layer 1 - System Instructions**:
```
Brand voice: Authoritative yet conversational
Audience: VP-level product leaders
Topics: AI-first product teams, operational excellence
Avoid: Generic advice, obvious insights, corporate jargon
```

**Layer 2 - Claude Skill** (`/write-post`):
```
Process:
1. Clarify: What's the insight? What's the outcome?
2. Research: Scan related content, find unique angle
3. Structure: Hook → Framework → Example → Takeaway
4. Draft: Following golden dataset patterns
5. Review: Check against brand voice, add specificity
```

**Layer 3 - Golden Dataset**:
```
8 exemplar posts uploaded showing:
- Voice range (formal ↔ casual)
- Structure variety (not formulaic)
- Depth levels (200 words ↔ 800 words)
- Platform formatting (native LinkedIn style)
```

**Result**:
- Without layers: Generic, requires 20 min editing
- With all 3 layers: On-brand, specific, requires 5 min refinement
- **Quality multiplier**: 4x

---

## Building Your Context Engineering Library

### Start Here (Week 1)

**Step 1: Pick One High-Value Workflow**
- Which task happens frequently? (3+ times/week)
- Which task has quality variance? (depends on who does it)
- Which task has institutional knowledge? (senior person has "the way")

Examples: Content writing, design review, PRD creation, code review

**Step 2: Create System Instructions**
- Who are we? (company, values, principles)
- How do we decide? (framework, heuristics)
- What do we avoid? (anti-patterns, forbidden practices)

**Step 3: Gather 3-5 Golden Examples**
- Best work from last 3 months
- Diverse examples (not all the same format)
- Add annotations ("This is good because...")

**Step 4: Test and Refine**
- Run 5 test cases
- Compare to human expert output
- Refine instructions based on gaps

**Time Investment**: 4-6 hours to set up first workflow

---

### Scale (Weeks 2-8)

**Add More Workflows** (one per week):
- Week 2: Second high-frequency task
- Week 3: Third high-frequency task
- Week 4: First Claude Skill (domain-specific review)
- Week 5-8: Additional skills as needed

**Build Skill Library**:
1. **Knowledge Capture Skills** (3-4 skills)
   - Meeting summarizer
   - Decision logger
   - Weekly reviewer

2. **Thinking Partner Skills** (3-4 skills)
   - Design critique
   - Product strategy advisor
   - Technical review

3. **Quality Enforcement Skills** (3-4 skills)
   - Brand voice checker
   - Design system validator
   - Code style enforcer

**Pattern**: 10-12 skills cover 80% of team needs

---

### Maintain (Ongoing)

**Weekly** (15 min):
- Review AI outputs from this week
- Note any quality issues
- Update golden dataset if better examples emerge

**Monthly** (1 hour):
- Evaluate: Which skills are used most?
- Refine: Which skills need better instructions?
- Expand: What new skills would unlock value?

**Quarterly** (2 hours):
- Audit: Full library review
- Archive: Retire unused skills
- Document: Share learnings with team

---

## Common Mistakes

### Mistake 1: Too Generic
❌ "Write in professional tone"
✅ "Write like a VP talking to VPs—skip the fluff, lead with insights, data-driven but human"

### Mistake 2: Too Prescriptive
❌ "Every post must have: Hook (50 words), Body (300 words), CTA (25 words)"
✅ "Study these 5 posts—notice the structure variety? Match that range, not a formula."

### Mistake 3: No Examples
❌ System instructions with 2,000 words of rules
✅ System instructions with 200 words of principles + 5 golden examples

### Mistake 4: Set and Forget
❌ Create once, never update
✅ Treat as living documentation, evolve with team

### Mistake 5: Building Before Observing
❌ Engineer 12 skills upfront based on assumptions
✅ Build 1 skill, use for 2 weeks, learn, then build next

---

## Real-World Implementation Examples

### Example 1: GitHub's Engineering Team

**System Instructions**:
- Code review standards (readability, testability, security)
- PR description template requirements
- Commit message conventions

**Claude Skills**:
- `/review-security` - Checks for common vulnerabilities
- `/review-tests` - Validates test coverage and quality
- `/generate-changelog` - Extracts changes for release notes

**Golden Datasets**:
- 10 exemplar PRs (well-documented, tested, secure)
- 15 good commit messages (informative, scannable)
- 5 security review reports (thorough, actionable)

**Results**:
- PR review time: 45 min → 15 min (senior engineer focuses on architecture)
- Security issues caught: +40% (before merge)
- Junior engineer ramp time: 6 months → 3 months

---

### Example 2: Notion's Product Team

**System Instructions**:
- Product principles (multiplayer-first, speed, delight)
- User empathy standards (quotes required, not assumptions)
- Spec quality bar (edge cases, success metrics, rollout plan)

**Claude Skills**:
- `/critique-spec` - Reviews PRD against quality bar
- `/generate-user-stories` - Converts spec to eng-ready stories
- `/plan-rollout` - Suggests phased launch approach

**Golden Datasets**:
- 8 exemplar PRDs (from shipped successful features)
- 12 user research summaries (well-synthesized)
- 5 launch retrospectives (what we learned)

**Results**:
- Spec quality: 7.2/10 → 9.1/10 (measured by eng feedback)
- Rework cycles: 2.3 → 0.8 (fewer rounds of revision)
- PM output: 4 features/quarter → 10 features/quarter

---

### Example 3: Stripe's Design Team

**System Instructions**:
- Design principles (developer-centric, consistent, trustworthy)
- Accessibility non-negotiables (WCAG AA minimum)
- Documentation requirements (why, not just what)

**Claude Skills**:
- `/review-accessibility` - WCAG compliance check
- `/generate-specs` - Design to engineering handoff docs
- `/audit-consistency` - Design system adherence check

**Golden Datasets**:
- 12 component examples (from design system)
- 5 accessibility audits (comprehensive, educational)
- 8 handoff docs (engineers loved these)

**Results**:
- Accessibility violations: 12/month → 1/month
- Design system compliance: 78% → 95%
- Designer → engineer handoff clarity: 6.5/10 → 9.2/10

---

## Measuring Success

### Leading Indicators (Week 1-4)

**Usage**:
- How often are skills invoked?
- Which skills are used most?
- Who's using them? (just seniors? or whole team?)

**Target**: 10+ invocations/week/skill by Week 4

**Quality**:
- How much editing do outputs need?
- Are outputs matching golden examples?
- Team satisfaction with outputs?

**Target**: 80%+ satisfaction, <10 min editing by Week 4

---

### Lagging Indicators (Month 2-3)

**Velocity**:
- Time to complete task (before vs after)
- Output volume (features, content, reviews)
- Bottleneck reduction (senior review time freed)

**Target**: 2-3x output increase, 60-75% time savings

**Quality**:
- Rework rates (revisions needed)
- Error rates (issues caught post-launch)
- User/customer satisfaction

**Target**: 50% fewer revisions, 40% fewer post-launch issues

**Leverage**:
- Senior time allocation (execution → strategy)
- Junior performance improvement (with AI vs without)
- Team scaling (value created per person)

**Target**: Seniors spend 70% on strategy (vs 40% before)

---

## Related Artifacts

- [Brand Voice Example](../github-artifacts/system-instructions/brand-voice-example.md) - System Instructions implementation
- [Design Review Skill](../github-artifacts/skills/design-review.md) - Claude Skills implementation
- [Weekly Reviewer Agent](../github-artifacts/agents/weekly-reviewer.md) - Complex skill example
- [Evals Rubric](../github-artifacts/templates/evals-rubric.md) - Measure quality improvements

---

## Next Steps

**Ready to build your context engineering library?**

1. **Identify**: Pick one high-value workflow
2. **Document**: Write system instructions
3. **Exemplify**: Gather 3-5 golden examples
4. **Test**: Run 5 test cases
5. **Refine**: Iterate based on results
6. **Scale**: Add one workflow per week

**Time to value**: 1-2 weeks for first workflow, measurable impact by Week 4.

The difference between "using AI" and "AI-first" is context engineering. This is how elite teams scale institutional knowledge.
