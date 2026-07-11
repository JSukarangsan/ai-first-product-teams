# System Instructions - Cross-Platform Consistency (Notion Companion Page Outline)

**Purpose**: Explain system instructions as cross-platform consistency mechanism and team standardization tool

**Connection to 4 C's**: **Craft** domain (how work gets done) + **Capability** domain (standardized practices)

**Companion to**: `github-artifacts/system-instructions/` folder

**Flow**: This Notion page (concept + why) → GitHub folder (platform-specific implementations)

---

## What Are System Instructions?

**Definition**:
- Persistent behavioral guidelines for AI tools
- Different from prompts (which are one-time)
- Tell AI "how to behave" across all interactions

**Platform examples**:
- **ChatGPT**: Custom Instructions
- **Claude Projects**: System prompt
- **GitHub Copilot**: `.github/copilot-instructions.md`
- **Cursor**: `.cursorrules`
- **Gemini**: Instructions tab

**Why they matter**:
- Without: Every team member uses AI differently → inconsistent outputs
- With: Standardized behavior → consistent quality across team

**Real example**:
- **Problem**: 5 designers use ChatGPT, each gets different tone/format in generated copy
- **Solution**: Brand voice system instructions → all 5 get on-brand copy
- **Result**: No more "this doesn't sound like us" feedback loops

---

## Platform-Specific vs Universal Instructions

**The challenge**: Each platform has different format and limits

### Platform Constraints

**ChatGPT Custom Instructions**:
- **Limit**: 1,500 characters
- **Location**: Settings → Custom instructions
- **Scope**: All conversations (cannot vary per project)
- **Format**: Free text, two fields (about you, how to respond)

**Claude Projects**:
- **Limit**: ~100K characters (200K token context window)
- **Location**: Project settings → Custom instructions
- **Scope**: Per-project (can have different instructions per project)
- **Format**: Free text, supports uploaded documents

**GitHub Copilot**:
- **Limit**: No hard limit
- **Location**: `.github/copilot-instructions.md` in repo
- **Scope**: Per-repository
- **Format**: Markdown file

**Cursor**:
- **Limit**: No hard limit (but affects context window)
- **Location**: `.cursorrules` in project root
- **Scope**: Per-project
- **Format**: Free text file

**Gemini**:
- **Limit**: ~8K characters
- **Location**: Instructions tab
- **Scope**: All conversations
- **Format**: Free text

### Universal Instructions Strategy

**Start with universal template**:
- Core behavioral guidelines that apply everywhere
- Platform-agnostic principles
- Fits within smallest constraint (1,500 chars for ChatGPT)

**Adapt for platform**:
- ChatGPT: Condensed version (1,500 char limit)
- Claude Projects: Full version + examples + context docs
- Cursor: Code-focused version
- Gemini: Mid-length version

**Example: Brand Voice Instructions**

**Universal template** (500 characters - fits everywhere):
```
Brand voice: Clear, direct, helpful. No marketing speak.
Tone: Professional but approachable. Assume smart reader.
Style: Active voice. Short sentences. Concrete examples.
Avoid: Jargon, superlatives, "revolutionary", "game-changing"
Format: Use headings, bullets, code blocks. Mobile-friendly.
```

**Claude Projects version** (expanded with examples):
```
Brand voice: Clear, direct, helpful. No marketing speak.

Tone: Professional but approachable. We assume smart readers who value their time.

Good: "This feature saves 3 hours/week on customer research"
Bad: "Revolutionary AI-powered customer insights platform"

Style guidelines:
- Active voice ("We built X" not "X was built")
- Short sentences (15-20 words max)
- Concrete examples (numbers, names, specifics)
- Avoid qualifiers ("very", "quite", "pretty")

Words we don't use:
- Jargon without definition
- Superlatives ("best", "perfect", "ultimate")
- Vague claims ("game-changing", "innovative", "cutting-edge")

Format preferences:
- Use headings (##) for structure
- Bullets for lists
- Code blocks for examples
- Write for mobile (short paragraphs)

Examples: [Link to example docs in project]
```

---

## Why Version Control for Teams?

**Four benefits of version-controlled system instructions**:

### Benefit 1: Consistency Across Individuals

**Problem**: Every team member develops their own AI workflow
- Designer A: Asks AI for feedback, gets verbose academic analysis
- Designer B: Asks AI for feedback, gets bullet points
- Designer C: Asks AI for feedback, gets step-by-step instructions

**Solution**: Shared system instructions
```
When providing design feedback:
- Format: Bullet points (one issue per bullet)
- Structure: What works + What needs improvement
- Specificity: Reference design system components
- Actionability: Suggest concrete fixes
```

**Result**: All designers get same format → easier to review, compare, act on

### Benefit 2: Consistency Across Platforms

**Problem**: Team uses multiple AI tools
- ChatGPT for copywriting
- Claude for product strategy
- Copilot for coding
- Each platform = different output style

**Solution**: Version-controlled instructions adapted per platform
- Store universal template in git
- Create platform-specific versions
- All versions follow same core principles

**Result**: On-brand output whether using ChatGPT, Claude, or Copilot

### Benefit 3: Auditability and Iteration

**Problem**: Instructions evolve, no one remembers what changed
- "Why does AI suddenly give different feedback?"
- "What did we change last month that broke X?"

**Solution**: Git history
```
v1.0: Initial brand voice instructions
v1.1: Added "avoid superlatives" rule (AI was too hypey)
v1.2: Specified bullet format (was getting paragraphs)
v1.3: Added mobile-friendly guideline (paragraphs too long)
```

**Result**: Track what changed when, rollback if needed

### Benefit 4: Onboarding New Team Members

**Problem**: New hires spend weeks learning "how we use AI"
- Watch over senior's shoulder
- Learn through trial and error
- Inconsistent for first months

**Solution**: Clone repo, import instructions
```
Day 1:
1. Clone team-ai-instructions repo
2. Import brand-voice-chatgpt.txt to ChatGPT
3. Import brand-voice-claude.txt to Claude Projects
4. Import .cursorrules to Cursor
```

**Result**: Instant access to team standards, productive immediately

---

## Real Team Examples

### Example 1: Brand Voice Instructions (Marketing Team)

**Challenge**: Marketing team of 8, all use ChatGPT for copy, inconsistent brand voice

**Solution**: Version-controlled brand voice instructions

**ChatGPT version** (1,500 char limit):
```
Brand: [Company name] - B2B SaaS for product teams

Voice: Clear, direct, helpful. No marketing fluff.
Tone: Professional but approachable. Assume smart audience.
Style: Active voice, short sentences, concrete examples.

Don't use:
- Jargon without definition
- Superlatives ("best", "revolutionary")
- Vague benefits ("improve productivity")

Do use:
- Specific metrics ("save 5 hours/week")
- Real examples ("like Linear's issue triage")
- Active voice ("We built" not "It was built")

Format:
- Headings for structure
- Bullets for scanning
- Short paragraphs (2-3 sentences)
- One idea per paragraph

When writing copy:
1. Lead with specific benefit
2. Back up with evidence
3. Show concrete example
4. End with clear CTA
```

**Claude Projects version**: Same core + expanded examples + link to brand guidelines doc

**Result**: AI-generated copy matches brand 90% of time, minimal editing needed

### Example 2: Code Review Standards (Engineering Team)

**Challenge**: 12 engineers use GitHub Copilot + Cursor, different code standards

**Solution**: Shared `.github/copilot-instructions.md` and `.cursorrules`

**Instructions**:
```markdown
# Code Standards

## Style
- TypeScript (strict mode)
- Functional components (no class components)
- Explicit types (no `any`)
- Named exports (no default exports)

## Patterns
- React hooks for state
- Tanstack Query for data fetching
- Zod for validation
- Error boundaries for error handling

## Testing
- Vitest + React Testing Library
- Test user behavior, not implementation
- Mock external services
- 80% coverage target

## Comments
- Why, not what
- Link to docs for complex logic
- TODO with name + date

## When suggesting code:
- Follow these patterns exactly
- Explain tradeoffs if deviating
- Suggest tests for new features
```

**Result**: Copilot suggestions follow team conventions, less "this isn't how we do it" in code review

### Example 3: Design Feedback Format (Design Team)

**Challenge**: Designers get inconsistent feedback format from AI

**Solution**: Shared Claude Projects instructions for design review

**Instructions**:
```markdown
# Design Feedback Format

When reviewing designs:

Structure:
1. **What works well** (2-3 strengths)
2. **What needs improvement** (prioritized list)
3. **Design system references** (which components/patterns apply)

Specificity requirements:
- Reference specific elements ("The header CTA" not "The button")
- Suggest concrete fixes ("Increase to 48px" not "Make bigger")
- Link to design system components
- Note accessibility implications

Format:
Use markdown headers, bullets, and code blocks:

## What Works Well
- Specific strength with explanation
- Specific strength with explanation

## What Needs Improvement
**High priority**:
- Issue + concrete fix + design system reference

**Medium priority**:
- Issue + concrete fix

**Low priority** (nice-to-have):
- Issue + suggestion

## Design System References
- Component: [Name] - Link: [URL] - Usage: [How to apply]
```

**Result**: Consistent feedback format, easier to act on, clear priorities

---

## Creating Platform-Specific Versions

### Step 1: Write Universal Template

**Start with core principles** (500-1000 characters):
- What defines your output quality?
- What do you always want AI to do?
- What should AI never do?

**Test it fits ChatGPT** (1,500 char limit):
- If it doesn't fit, it won't work on most restrictive platform
- Condense to essentials

### Step 2: Create Platform-Specific Adaptations

**For ChatGPT** (1,500 chars):
- Use universal template
- Add critical context about user (role, company, audience)

**For Claude Projects** (100K chars):
- Start with universal template
- Add detailed examples
- Upload supporting docs (brand guidelines, design system, code standards)
- Include edge cases and exceptions

**For Cursor** (no limit):
- Code-focused version
- Emphasize patterns, style, testing
- Reference linters, formatters
- Link to architecture docs

**For Gemini** (8K chars):
- Mid-length version
- Universal template + key examples
- Less detail than Claude, more than ChatGPT

### Step 3: Version Control All Versions

**Repo structure**:
```
team-ai-instructions/
├── README.md (explains how to use)
├── universal-template.md (core principles)
├── chatgpt/
│   ├── brand-voice.txt
│   ├── code-review.txt
│   └── design-feedback.txt
├── claude-projects/
│   ├── brand-voice.md
│   ├── code-review.md
│   └── design-feedback.md
├── cursor/
│   ├── .cursorrules (code standards)
│   └── README.md (how to install)
└── github-copilot/
    └── copilot-instructions.md
```

**Update workflow**:
1. Change universal template
2. Update each platform-specific version
3. Commit with message explaining change
4. Team pulls latest version
5. Re-import to AI tools

---

## Integration with GitHub System Instructions Library

**This Notion page**: Explains why system instructions matter and how to create them

**GitHub folder**: Contains platform-specific instructions you can use

**→ Link to GitHub System Instructions Library**: [github-artifacts/system-instructions/](link)

**What you'll find there**:
- Product Strategy Assistant (ChatGPT + Claude versions)
- Design Feedback Bot (Claude + Gemini versions)
- Code Documentation Generator (Copilot + Cursor versions)
- Research Interviewer (ChatGPT + Claude versions)
- Technical Spec Writer (Claude + Copilot versions)
- Meeting Facilitator (ChatGPT + Gemini versions)
- Sprint Planning Assistant (Claude version)

**Each folder contains**:
- Universal template
- Platform-specific adaptations
- Usage guide
- Example outputs

---

## See Also

- **[Context Engineering Library](#)** - Overview of all context engineering techniques
- **[Claude Skills](#)** - Reusable protocols (different from persistent instructions)
- **[Agents](#)** - System instructions as component of agent configuration
- **[4 C's Framework - Craft Domain](#)** - System instructions as standardized craft

---

## Bottom Line

**System Instructions**: Persistent behavioral guidelines that standardize AI output across platforms and team members

**Challenge**: Every platform has different formats and limits (ChatGPT 1,500 chars, Claude 100K chars, Cursor unlimited)

**Solution**: Version-controlled universal template + platform-specific adaptations

**Benefits**: Consistency across individuals, consistency across platforms, auditability, instant onboarding

**Start here**: Write 500-char universal template, adapt for each platform, store in git, team imports

**→ GitHub folder**: Ready-to-use system instructions for each platform

---

**Status**: Outline ready for review
**Next Step**: Jon approves → expand to full Notion page draft in `drafts/` folder
