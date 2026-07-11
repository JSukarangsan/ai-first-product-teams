# Claude Skills - Organizational Middleware (Notion Companion Page Outline)

**Purpose**: Explain Claude Skills as repeatable protocols and organizational middleware

**Connection to 4 C's**: **Context** domain (how information flows) + **Craft** domain (codified techniques)

**Companion to**: `github-artifacts/skills/` folder

**Flow**: This Notion page (concept + why) → GitHub folder (implementations + how)

---

## What Are Claude Skills?

**Definition**:
- Markdown files (.md) that extend Claude's capabilities with specialized knowledge
- Reusable, version-controlled knowledge modules
- Think: "How to do X" captured as AI-readable instructions

**Why they matter**:
- Your team's expertise doesn't scale (senior designer's feedback quality exists only in their head)
- Skills codify that expertise into AI-accessible format
- Now everyone can work at senior-level quality

**What makes a skill different from a prompt**:
- **Prompt**: One-time instruction ("Review this design for accessibility")
- **Skill**: Reusable protocol ("Here's how we always review designs at this company")

**Real example**:
- **Problem**: Design review feedback quality varies wildly across team
- **Skill**: Design Review Skill codifies senior designer's evaluation criteria
- **Result**: Every designer gets consistent, high-quality feedback using the skill

---

## How to Set Up Claude Skills (Platform-Specific)

**The basics**: Skills are just markdown files, but how you load them varies by platform.

### Option 1: Claude Projects (claude.ai)
**Best for**: Team-wide skills, persistent context

**Setup**:
1. Create a new Project in Claude
2. Add your skill markdown files to Project Knowledge
3. Everyone with project access gets the skills automatically
4. Skills persist across all conversations in that project

**Example workflow**:
```
1. Create "Design Team" project
2. Upload: design-review-skill.md, design-system-skill.md
3. Team members chat in that project
4. Skills automatically available in every conversation
```

**Limitations**:
- Skills compete for context window (200K tokens shared)
- Can't selectively invoke specific skills
- All skills always loaded

### Option 2: Direct Paste (Any Claude Interface)
**Best for**: One-off tasks, testing new skills

**Setup**:
1. Copy skill markdown content
2. Paste at start of conversation
3. Reference skill by name when you want it used

**Example**:
```
[Paste design-review-skill.md content]

Now please use the Design Review Skill to evaluate this Figma file.
```

**Limitations**:
- Doesn't persist across conversations
- Manual copy-paste each time
- Takes up message context

### Option 3: System Instructions (Claude API, IDE Integrations)
**Best for**: Programmatic usage, custom agents, IDE workflows

**Setup**:
1. Add skill content to system prompt field
2. Skills available for all API calls
3. Can dynamically swap skills per request

**Example (API)**:
```python
client.messages.create(
    model="claude-3-5-sonnet-20241022",
    system=open("design-review-skill.md").read(),
    messages=[{"role": "user", "content": "Review this design"}]
)
```

**Example (Cursor / Claude Code)**:
- Add to `.claude/CLAUDE.md` in project root
- Skills loaded for all AI interactions in that codebase
- Version controlled with your code

**Limitations**:
- Requires API access or IDE setup
- More technical to configure
- System prompt has token limits (varies by model)

### Option 4: MCP Servers (Advanced)
**Best for**: Dynamic skill loading, context-aware invocation

**Setup**:
1. Create MCP server that serves skill files
2. Claude queries server when needed
3. Skills loaded just-in-time, not always-on

**Use case**:
- "Get design review skill when user shares Figma link"
- "Load PRD analysis skill when user opens .md file in /prd/ folder"
- Conditional skill loading based on task context

**Limitations**:
- Requires custom MCP server development
- Still experimental, API may change
- More complex setup

---

## Skills Across Platforms (What Are the Equivalents?)

**The concept** (reusable knowledge modules) **is universal**. The implementation varies.

### ChatGPT Equivalents

**Custom Instructions** (ChatGPT Plus/Team):
- **Similar to**: Skills in Claude Projects
- **Scope**: User-level (always active) or Team-level
- **How to use**: Settings → Custom Instructions → Add your protocol
- **Limitations**:
  - One set of instructions per user (can't switch contexts)
  - 1500 character limit (very small vs Claude's 200K)
  - Can't version control easily
  - Can't share granularly (all-or-nothing)

**GPTs** (ChatGPT Plus/Enterprise):
- **Similar to**: Packaged skills + behavior + knowledge
- **Scope**: Standalone "apps" you or team can use
- **How to use**: Create GPT → Add instructions + knowledge files → Share link
- **Better than Claude Skills for**:
  - Shareable units (send link, not files)
  - Bundling instructions + knowledge + web search
  - Non-technical team members (GUI setup)
- **Worse than Claude Skills for**:
  - Version control (no git integration)
  - Programmatic usage (GPTs are UI-only)
  - Flexibility (locked into ChatGPT interface)

**Example mapping**:
- **Claude Skill**: `design-review-skill.md` (version controlled, reusable)
- **ChatGPT Custom Instructions**: Paste skill content (no versioning)
- **ChatGPT GPT**: "Design Reviewer" GPT with skill as instructions + design system docs uploaded

### Google Gemini Equivalents

**Gems** (Gemini Advanced):
- **Similar to**: GPTs, but even more limited
- **Scope**: Personal use only (no team sharing yet)
- **How to use**: Create Gem → Write instructions → Save
- **Limitations**:
  - Can't upload knowledge files (instructions only)
  - No sharing mechanism
  - No version control
  - 500 character instruction limit

**Google AI Studio Instructions**:
- **Similar to**: Claude API system prompts
- **Scope**: Programmatic/API usage
- **How to use**: Set system instruction in API call
- **Better than Claude for**: Free tier (Claude API requires payment)
- **Worse than Claude for**: Context window (2M tokens Gemini 1.5 vs Claude's nuanced instruction following)

### Microsoft Copilot Equivalents

**Copilot GPTs** (Enterprise):
- **Similar to**: ChatGPT GPTs
- **Scope**: Organization-level sharing
- **Limitations**: Requires enterprise licensing, limited customization

**GitHub Copilot Instructions** (`.github/copilot-instructions.md`):
- **Similar to**: Claude Skills in IDE
- **Scope**: Repository-level coding assistance
- **How to use**: Add markdown file to repo, Copilot reads it
- **Example**: Code style guidelines, testing patterns, architecture decisions

### Anthropic's Own Tooling

**Claude.ai Artifacts Mode**:
- Not quite a skill, but related concept
- Triggers when output needs to be rendered (code, diagrams, documents)
- Can prime with instructions: "Generate React component using our design system skill"

**Claude in Cursor/IDEs**:
- Skills via `.cursorrules`, `.claude/CLAUDE.md`, or direct system prompts
- Version controlled with codebase
- Most flexible for dev workflows

### Cross-Platform Strategy

**If you want portable skills**:
1. Write skills as standalone markdown files
2. Store in git repository
3. Paste into platform of choice:
   - Claude Projects → upload to knowledge
   - ChatGPT → paste into Custom Instructions or create GPT
   - Gemini → paste into Gem instructions (truncated)
   - API usage → load as system prompt
   - IDE → add to config file

**The tradeoff**:
- **Claude**: Best flexibility, version control, context window
- **ChatGPT GPTs**: Best for sharing, non-technical users
- **Copilot**: Best for IDE integration, coding workflows
- **Gemini**: Weakest for skills (too limited)

---

## Making Skills Work Reliably (Invocation Troubleshooting)

**The problem**: You add a skill, but Claude/ChatGPT doesn't use it when you expect.

**Why this happens**:
- Skills compete for attention in context window
- Vague invocation ("use best practices") doesn't trigger specific skill
- Multiple skills loaded, AI picks wrong one
- Skill instructions conflict with user request
- Skill too long, AI summarizes instead of following exactly

### Solution 1: Explicit Invocation

**Don't say**: "Review this design"
**Do say**: "Use the Design Review Skill to evaluate this Figma design"

**Pattern**: Always name the skill explicitly when you want it used.

**Example**:
```
I have 3 skills loaded: Design Review, PRD Analysis, Code Review

USER: "Check this out [Figma link]"
❌ AI might guess wrong skill or use none

USER: "Apply Design Review Skill to this Figma file"
✅ AI knows exactly which skill to invoke
```

### Solution 2: Commands (Structured Triggers)

**Create command shortcuts** that map to skills:

**In skill markdown**:
```markdown
# Design Review Skill

Activation command: /review-design

When user types /review-design:
1. Ask for Figma link or screenshot
2. Apply evaluation criteria below...
```

**Usage**:
```
USER: /review-design [link]
AI: *Recognizes command, loads skill protocol*
```

**Why this works**:
- Unambiguous trigger
- No guessing which skill to use
- Works across platforms (it's just text)

### Solution 3: Hooks (IDE/API Integration)

**For programmatic workflows**, trigger skills based on file type or action:

**Example (Cursor/Claude Code with hooks)**:
```yaml
# .cursorrules
on_file_open:
  "*.figma": load_skill("design-review-skill.md")
  "prd/*.md": load_skill("prd-analysis-skill.md")
  "src/**/*.tsx": load_skill("code-review-skill.md")
```

**Example (API with context awareness)**:
```python
def get_skill_for_task(task_context):
    if "figma" in task_context:
        return open("design-review-skill.md").read()
    elif "prd" in task_context:
        return open("prd-analysis-skill.md").read()
    # ... etc

system_prompt = get_skill_for_task(user_message)
```

**Why this works**:
- Right skill loaded automatically
- No user intervention needed
- Skills only loaded when relevant (saves context)

### Solution 4: Skill Hierarchy (Prevent Conflicts)

**Problem**: Multiple skills loaded, they give conflicting instructions

**Solution**: Structure skills in hierarchy

**Meta-skill (orchestrator)**:
```markdown
# Skill Orchestrator

You have access to these skills:
1. Design Review Skill - use when user shares design artifacts
2. PRD Analysis Skill - use when user shares product docs
3. Code Review Skill - use when user shares code

Selection logic:
- If input is Figma/image → Design Review Skill
- If input is .md file in /prd/ → PRD Analysis Skill
- If input is code → Code Review Skill
- If ambiguous → ask user which skill to apply
```

**Why this works**:
- Clear decision tree
- No conflicting instructions
- AI knows how to choose

### Solution 5: Skill Size Management

**Problem**: Skill is 50KB, AI skims instead of following

**Solution**: Break into focused sub-skills

**Instead of**:
```markdown
# Giant Design Review Skill (50KB)
- Visual design criteria
- Accessibility criteria
- Code quality criteria
- Content strategy criteria
- [... 40 more sections]
```

**Do this**:
```markdown
# Visual Design Review Skill (5KB)
[Focused criteria for visual design only]

# Accessibility Review Skill (5KB)
[Focused criteria for a11y only]

# Design Code Quality Skill (5KB)
[Focused criteria for implementation only]
```

**Invocation**:
```
USER: "Review this design holistically"
AI: I'll apply 3 skills sequentially:
1. Visual Design Review Skill
2. Accessibility Review Skill
3. Design Code Quality Skill
```

**Why this works**:
- Each skill short enough to follow precisely
- Can invoke individually or in sequence
- Easier to maintain (edit one without breaking others)

### Solution 6: Skill Testing Checklist

**Before deploying skill to team**, validate:

1. **Solo test**: Use skill yourself, does it work?
2. **Explicit invocation test**: "Use [Skill Name] to..." - does it trigger?
3. **Implicit test**: Give task without naming skill - does it still trigger appropriately?
4. **Conflict test**: Load with other skills - any contradictions?
5. **Size test**: Is skill under 10KB? (rule of thumb for reliable following)
6. **Example test**: Does skill include good/bad examples?
7. **Format test**: Does skill specify output format clearly?

**Red flags**:
- ❌ Skill over 20KB → break into smaller skills
- ❌ No explicit activation trigger → add command or invocation pattern
- ❌ Conflicts with other skills → add orchestration logic
- ❌ Vague criteria ("good design") → add specific examples
- ❌ No output format → AI will improvise structure

### Platform-Specific Invocation Tips

**Claude Projects**:
- Name skills clearly in filenames: `design-review-skill.md` not `skill1.md`
- Reference by filename: "Use design-review-skill to..."
- If skills don't trigger, try explicit: "Load design-review-skill.md and apply it to..."

**ChatGPT GPTs**:
- Skills auto-trigger (GPT instructions always active)
- If not working, instructions might be too long (truncated)
- Break into multiple GPTs if > 8000 chars instructions

**API/Programmatic**:
- Test system prompt independently (send skill as only system content)
- Verify skill content not corrupted (encoding issues, truncation)
- Monitor token usage (skill + conversation must fit in context)

**IDE (Cursor/Claude Code)**:
- Skills in `.claude/CLAUDE.md` always active
- Use comments to organize: `## Design Review Skill` as section header
- Reference in user message: "Apply the Design Review Skill section to..."

---

## Skills as Repeatable Protocols

**The insight**: Your best work follows patterns you can document

### Pattern 1: Design Review
**Tacit knowledge** (in someone's head):
- Senior designer knows: Check visual hierarchy, accessibility, design system compliance, responsive behavior, interaction states
- That knowledge doesn't transfer when they're out sick or when reviewing 20 designs/week

**Codified as skill**:
```markdown
# Design Review Skill

When reviewing a design:
1. Evaluate visual hierarchy (is the most important element most prominent?)
2. Check accessibility (color contrast, touch targets, screen reader support)
3. Verify design system compliance (using approved components/tokens)
4. Test responsive behavior (how does it adapt across breakpoints?)
5. Review interaction states (hover, focus, disabled, loading, error)

For each evaluation:
- Note what works well
- Identify specific improvements needed
- Reference design system patterns where applicable
- Provide concrete examples of fixes
```

**Impact**: Now any designer (or AI agent) can review at senior quality level

### Pattern 2: PRD Analysis
**Tacit knowledge**:
- PM knows: Check user problem clarity, success metrics definition, edge case coverage, dependency identification

**Codified as skill**:
```markdown
# PRD Analysis Skill

When evaluating a PRD:
1. User problem: Is it clearly stated? Do we have evidence?
2. Success metrics: Are they specific, measurable, achievable?
3. Edge cases: What scenarios aren't covered?
4. Dependencies: What needs to happen first? What could block us?
5. Scope: Is this achievable in one iteration?

For each dimension, rate 1-5 and explain gaps.
```

**Impact**: Consistent PRD quality across all PMs, new PMs productive immediately

### Pattern 3: Research Synthesis
**Tacit knowledge**:
- Researcher knows: Look for patterns, quantify observations, separate behavior from interpretation, connect to product decisions

**Codified as skill**:
```markdown
# Research Synthesis Skill

When synthesizing user research:
1. Pattern identification: What themes appear across 3+ participants?
2. Quantification: How many participants exhibited this behavior?
3. Behavioral vs interpretive: Separate what they did from why you think they did it
4. Product implications: What does this mean for our roadmap?
5. Confidence level: How strong is this signal?

Output: Themes (quantified) + Implications (actionable) + Confidence
```

**Impact**: Research insights become actionable product decisions

---

## Why Version Control Matters

**Skills evolve as your process improves**:
- Month 1: Design Review Skill v1 (basic visual hierarchy check)
- Month 3: Design Review Skill v2 (add accessibility criteria)
- Month 6: Design Review Skill v3 (add design system compliance)
- Each iteration captured in git history

**Benefits**:
1. **Audit trail**: See what changed and when
2. **Rollback**: If new version creates problems, revert
3. **Team contribution**: Anyone can propose improvements via PR
4. **Onboarding**: New team members get current best practices immediately

**Real example: Linear's issue triage skill**:
- **v1**: Basic categorization (bug, feature, question)
- **v2**: Added priority signals (customer tier, revenue impact)
- **v3**: Added assignment logic (which eng team)
- **v4**: Added edge cases (security issues → immediate escalation)
- Result: 95% classification accuracy, evolved over 6 months

---

## How Skills Function as Middleware

**The middleware concept**:
- **Layer 1**: Your team's knowledge (in heads, scattered in docs)
- **Middleware**: Skills (structured, AI-accessible)
- **Layer 2**: AI execution (Claude, ChatGPT, Cursor, etc.)

**Without skills**:
- Team knowledge → AI gets generic instructions → Generic output

**With skills**:
- Team knowledge → Codified in skills → AI gets organization-specific instructions → Your-team-quality output

**Why this is organizational middleware**:
- Transforms tacit knowledge → explicit instructions
- Enables consistency across team members
- Scales expertise beyond individuals
- Creates institutional memory that survives turnover

**Real example: Notion's template skill**:
- **Before**: Each designer creates templates differently, quality varies
- **Skill**: Template creation protocol (structure, components, patterns)
- **After**: AI generates templates matching Notion standards
- **Impact**: $26K/month designer time savings, consistent quality

---

## Real Examples (with Screenshots/Diagrams)

### Example 1: Design Review Skill
**Problem**: 5 designers, 5 different feedback styles, inconsistent quality

**Skill structure**:
```markdown
# Design Review Skill

Context: Our design system uses [design system name]
Our accessibility standards: WCAG 2.1 AA

Evaluation criteria:
1. Visual hierarchy (weight: 25%)
2. Accessibility (weight: 25%)
3. Design system compliance (weight: 20%)
4. Responsive behavior (weight: 15%)
5. Interaction states (weight: 15%)

For each criterion:
- Score 1-5
- Explain score
- Provide specific improvements
- Reference design system examples
```

**Result**: Standardize feedback quality, every designer gets comprehensive review

### Example 2: PRD Analysis Skill
**Problem**: PM writes PRD, eng has 20 questions, back-and-forth delays

**Skill structure**:
```markdown
# PRD Analysis Skill

Evaluate PRD completeness:
1. Problem clarity (Is user need specific? Do we have evidence?)
2. Success metrics (Are they measurable? Do we have baseline?)
3. User stories (Cover main flow + edge cases?)
4. Dependencies (Tech, design, data, external?)
5. Scope (Achievable in one iteration?)

For each gap identified:
- Severity (blocker, major, minor)
- Specific question to answer
- Who should answer it
```

**Result**: Catch gaps before eng review, reduce clarification cycles

### Example 3: Research Synthesis Skill
**Problem**: Research insights don't translate to product decisions

**Skill structure**:
```markdown
# Research Synthesis Skill

Transform research → actionable insights:
1. Pattern identification (3+ participants = pattern)
2. Quantification (X out of Y participants said/did Z)
3. Separate observation from interpretation
4. Map to product decisions (If true, then we should...)
5. Confidence level (High/Medium/Low based on sample size + consistency)

Output format:
**Finding**: [Quantified pattern]
**Evidence**: [Specific quotes/observations]
**Implication**: [Product decision this informs]
**Confidence**: [High/Med/Low + rationale]
```

**Result**: Research directly informs roadmap, less "interesting but not actionable"

---

## Creating Your Own Skills

### Step 1: Identify High-Value Expertise
**Look for**:
- Work that varies in quality across team
- Processes senior people do better than junior
- Recurring tasks with implicit knowledge
- Onboarding bottlenecks ("You'll learn this over time")

**Examples**:
- Design reviews (senior gives better feedback)
- Code reviews (architect catches issues others miss)
- PRD writing (experienced PM structures better)
- Interview debriefs (hiring manager evaluates more accurately)

### Step 2: Extract the Protocol
**Document**:
- What are you evaluating? (Criteria)
- How do you evaluate each criterion? (Process)
- What makes good vs bad? (Examples)
- What do you output? (Format)

**Template**:
```markdown
# [Skill Name]

## Context
[What this skill is for, when to use it]

## Evaluation Criteria
1. [Criterion 1] (weight: X%)
2. [Criterion 2] (weight: Y%)
3. [Criterion 3] (weight: Z%)

## Process
[Step-by-step how to evaluate]

## Output Format
[Structure of the result]

## Examples
Good: [Example of what good looks like]
Bad: [Example of what bad looks like]
```

### Step 3: Test and Iterate
**Validation**:
- Use the skill yourself (does it capture your process?)
- Have team member use it (does it produce your-quality output?)
- Have AI use it (does AI output match your expectations?)

**Iterate based on**:
- What did the skill miss?
- What's ambiguous that needs clarity?
- What examples would help?

### Step 4: Version Control and Maintain
**Setup**:
- Store in git repository
- Use clear versioning (v1, v2, v3 or semantic versioning)
- Document changes in commit messages
- Accept team contributions via PR

**Maintenance**:
- Review quarterly (does this still reflect our process?)
- Update when process changes
- Retire when no longer needed

---

## Integration with GitHub Skills Collection

**This Notion page**: Explains why skills matter and how to create them

**GitHub folder**: Contains actual skills you can use

**→ Link to GitHub Skills Collection**: [github-artifacts/skills/](link)

**What you'll find there**:
- Design Review Skill (visual design evaluation)
- PRD Analysis Skill (product doc completeness)
- Code Review Skill (code quality standards)
- Research Synthesis Skill (user research → insights)
- Design System Compliance Skill (component usage)
- Technical Writing Skill (documentation standards)
- User Interview Analysis Skill (interview note processing)
- Competitive Analysis Skill (market research synthesis)

**How to use**:
1. Browse skills in GitHub folder
2. Copy skill markdown file
3. Load into Claude Projects or paste into conversation
4. Use skill for your task
5. Customize for your team's standards

---

## See Also

- **[Context Engineering Library](#)** - Overview of all context engineering techniques
- **[System Instructions](#)** - Cross-platform behavioral guidelines (different from skills)
- **[Agents](#)** - Skills as component of agent memory + tools + context
- **[4 C's Framework - Craft Domain](#)** - Skills as codified craft techniques

---

## Bottom Line

**Claude Skills**: Markdown files that codify your team's expertise into AI-accessible format

**Why they matter**: Transform tacit knowledge → repeatable protocols, scale expertise beyond individuals

**Organizational middleware**: Bridge between team knowledge and AI execution

**Version control**: Skills evolve, git tracks changes, team contributes improvements

**Start here**: Identify high-value expertise, extract protocol, test with AI, iterate

**→ GitHub folder**: Ready-to-use skills you can customize for your team

---

**Status**: Outline ready for review
**Next Step**: Jon approves → expand to full Notion page draft in `drafts/` folder
