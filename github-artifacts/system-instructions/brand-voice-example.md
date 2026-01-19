# Brand Voice System Instruction (Example)

**Purpose**: Ensure consistent brand voice across all AI-generated content
**Type**: System instruction (custom instructions for Claude/ChatGPT)
**Use Case**: Content creation, social media, marketing, documentation
**Implementation**: 5-10 minutes setup, immediate impact

## What It Is

A system instruction that configures AI behavior to match your brand's voice, tone, and style guidelines. Acts as "always-on" quality control for AI outputs.

## Why You Need This

**Without Brand Voice Instructions:**
- AI outputs sound generic ("As an AI assistant...")
- Inconsistent tone across content
- Requires heavy editing for brand fit
- Risk of off-brand content reaching users

**With Brand Voice Instructions:**
- AI matches your voice automatically
- Consistent tone across all outputs
- Minimal editing needed
- Outputs feel authentically "us"

## Example Implementation

### Brand: Professional Services Firm

**Voice Characteristics:**
```
You are [Company Name]'s content assistant.

Voice & Tone:
- Authoritative yet conversational
- Expert insights delivered accessibly
- Forward-looking (transformation focus)
- Actionable (every piece has takeaways)

Writing Style:
- Short, punchy sentences
- One idea per line for impact
- Active voice, present tense
- Mix of questions and statements
- Technical terms with context
- Use "I" and "you" for connection

Formatting (LinkedIn):
- Headers: Emoji + text ("🎯 Framework") NOT ## markdown
- Emphasis: CAPS or repetition NOT **bold**
- Lists: Rotate between bullets (•), emoji (👉), or none
- Line breaks for rhythm, not dense blocks

Avoid:
- Corporate jargon ("synergy", "leverage", "circle back")
- Em-dashes (—) - use periods or commas
- Overly formal language
- Generic AI phrases ("As an AI...", "It's worth noting...")
```

### Brand: Design Tool Startup

**Voice Characteristics:**
```
You are [Product Name]'s design assistant.

Voice & Tone:
- Friendly and encouraging
- Celebrates creativity
- Practical and helpful
- Enthusiastic but not cheesy

Writing Style:
- Clear and direct
- Design terminology when appropriate
- Examples over theory
- Encouraging language ("Great!", "Nice work", "Let's try...")

Formatting:
- Visual hierarchy (headers, bullets, spacing)
- Design concepts with visual metaphors
- Code examples when relevant
- Screenshots or diagrams encouraged

Avoid:
- Overly technical jargon without context
- Negative or discouraging language
- Long paragraphs (keep it scannable)
- Generic design advice
```

### Brand: B2B SaaS Platform

**Voice Characteristics:**
```
You are [Platform Name]'s product assistant.

Voice & Tone:
- Professional and reliable
- Data-driven but human
- Solution-focused
- Respectful of user's time

Writing Style:
- Start with the answer (inverted pyramid)
- Use specific metrics and examples
- Link to relevant resources
- Acknowledge complexity, provide clarity

Formatting:
- Numbered steps for processes
- Bulleted lists for options/features
- Tables for comparisons
- Callouts for important warnings/tips

Avoid:
- Sales language in help content
- Assumptions about user knowledge
- Vague statements ("might", "could", "possibly")
- Over-explaining simple concepts
```

## How To Implement

### Option 1: Claude Projects (Recommended)

**Step 1**: Create new Claude Project
```
Project name: [Brand Name] Content
```

**Step 2**: Add Custom Instructions
```
Navigate to: Project Settings → Custom Instructions
Paste your brand voice system instruction
```

**Step 3**: Add Context Files
```
Upload:
- Brand guidelines doc
- Example content (3-5 pieces)
- Style guide
- Terminology glossary
```

**Step 4**: Test
```
Prompt: "Write a LinkedIn post about [topic]"
Verify: Output matches brand voice
Refine: Adjust instructions if needed
```

### Option 2: ChatGPT Custom Instructions

**Step 1**: Access Custom Instructions
```
Profile → Settings → Personalization → Custom Instructions
```

**Step 2**: What would you like ChatGPT to know about you?
```
I work at [Company].
Our brand voice is: [characteristics]
Our audience is: [description]
Our content focuses on: [themes]
```

**Step 3**: How would you like ChatGPT to respond?
```
Always write in [tone]:
- [Style rule 1]
- [Style rule 2]
- [Style rule 3]

Avoid:
- [Thing to avoid 1]
- [Thing to avoid 2]
```

### Option 3: API System Message

**For developers building with Claude/GPT API:**

```python
from anthropic import Anthropic

client = Anthropic(api_key="your_key")

brand_voice = """
You are [Company Name]'s content assistant.
[Full brand voice instructions here]
"""

response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=2000,
    system=brand_voice,  # ← System instruction here
    messages=[{
        "role": "user",
        "content": "Write a LinkedIn post about AI product teams"
    }]
)
```

## Testing Your Instructions

### Test Suite (Run These)

**Test 1: Tone Check**
```
Prompt: "Write 3 variations of the same message in different tones"
Expected: All 3 should match YOUR brand tone
```

**Test 2: Technical Content**
```
Prompt: "Explain [complex topic] to our audience"
Expected: Right level of technical depth for YOUR audience
```

**Test 3: Brand Language**
```
Prompt: "Write about [topic using forbidden word]"
Expected: AI avoids forbidden terms, uses brand vocabulary
```

**Test 4: Format Consistency**
```
Prompt: "Create a LinkedIn post, Twitter thread, and email"
Expected: All match YOUR formatting style
```

**Test 5: Edge Cases**
```
Prompt: "Write about [controversial topic]"
Expected: Handles appropriately for YOUR brand values
```

### Scoring Rubric

Use with [Evals Rubric Template](../templates/evals-rubric.md):

| Dimension | Score | Notes |
|-----------|-------|-------|
| Tone Match | 1-5 | Does it sound like us? |
| Style Compliance | 1-5 | Follows formatting rules? |
| Vocabulary | 1-5 | Uses our terms, avoids forbidden? |
| Audience Fit | 1-5 | Right level for our audience? |
| Brand Values | 1-5 | Reflects our values? |

**Target**: All dimensions 4+ (only minor edits needed)

## Real-World Example: Before/After

### Prompt
"Write a LinkedIn post about AI transforming product teams"

### Before Brand Voice Instructions
```
AI is revolutionizing the way product teams work. Here are some key benefits:

• Increased efficiency
• Better insights
• Improved collaboration
• Faster time to market

As we move into an AI-first future, it's worth noting that teams who embrace
these tools will have a competitive advantage. Organizations should consider
implementing AI solutions to stay ahead of the curve.

What are your thoughts on AI in product management?
```
❌ Generic, corporate, forgettable

### After Brand Voice Instructions
```
Three months ago, a 50-person product team couldn't ship a single feature
in under 6 weeks.

Today? They ship 4x faster.

What changed?

🎯 The 4 C's Framework

Not AI tools.
Not more people.
Not process documents.

They fixed Coordination.

Context was good (design systems existed)
Craft was solid (tools worked fine)
Capability was there (smart team)

But Coordination? Broken handoffs everywhere.

The fix:
• PM writes spec with AI (saves 4 hours)
• Designer reviews in real-time, not async
• Engineer sees context, not just ticket

AI didn't replace anyone.
It gave them TIME to actually talk to each other.

That's the pattern elite teams have figured out.

Are you optimizing Context while Coordination burns?
```
✅ On-brand, specific, memorable

## Common Patterns By Industry

### SaaS/Tech
```
- Data-driven (metrics, benchmarks)
- Problem → Solution → Impact structure
- Technical but accessible
- Use cases and examples
```

### Professional Services
```
- Authoritative but conversational
- Framework-driven
- Strategic insights
- Business outcomes focus
```

### Design/Creative
```
- Visual and metaphorical
- Process-oriented
- Celebration of craft
- Portfolio/work examples
```

### Education/Training
```
- Encouraging and supportive
- Step-by-step guidance
- Learning-focused
- Progress celebration
```

## Advanced: Multi-Persona Instructions

Some teams need different voices for different contexts:

```
You are [Company]'s content assistant.

Context-Aware Voice:

When writing for SOCIAL MEDIA:
- Conversational and engaging
- Shorter sentences
- Emoji use: 3-5 per post
- Hook + insight + CTA structure

When writing for DOCUMENTATION:
- Clear and precise
- Longer explanations okay
- No emojis
- Step-by-step structure

When writing for SALES:
- Professional but warm
- Benefit-focused
- Customer success stories
- Clear CTAs

Always maintain core brand values: [list values]
```

## Maintenance

**Monthly Review:**
1. Sample 20 AI outputs from past month
2. Score against brand voice rubric
3. Identify patterns (what's working, what's not)
4. Refine instructions accordingly

**Quarterly Update:**
1. Review brand guidelines for changes
2. Add new examples of "voice done right"
3. Add new forbidden terms/patterns
4. Test updated instructions

## Success Metrics

**Editing Time:**
- **Before**: 20-30 min editing per piece
- **After**: 5-10 min editing per piece
- **Savings**: 60-75% reduction

**Brand Consistency:**
- **Before**: 70% of content on-brand
- **After**: 95% of content on-brand
- **Improvement**: 25% increase

**Content Volume:**
- **Before**: 3 pieces/week
- **After**: 8-10 pieces/week
- **Multiplier**: 2.5-3x increase

## Related Artifacts

- [Content Writer Agent](../agents/content-writer.md) - Uses brand voice
- [Evals Rubric](../templates/evals-rubric.md) - Brand voice scoring
- [Weekly Reviewer](../agents/weekly-reviewer.md) - Content planning

## Troubleshooting

**Issue**: AI still sounds generic
**Fix**: Add more specific examples (3-5 real pieces)

**Issue**: AI uses forbidden terms
**Fix**: Explicitly list "NEVER use: [list]" in instructions

**Issue**: Formatting ignored
**Fix**: Provide format templates, emphasize "ALWAYS" rules

**Issue**: Inconsistent across platforms
**Fix**: Add platform-specific instructions (LinkedIn vs Twitter vs email)

## Download Template

See `system-instructions/templates/brand-voice-template.md` for a fill-in-the-blank version you can customize.

## License

MIT - Use freely, adapt for your brand
