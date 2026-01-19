# Development Mode Setup

**Date**: January 13, 2026
**Status**: V2 agents validated, ready for local development
**Mode**: Claude Code + Local testing (no external API costs)

---

## ✅ What's Validated

### V2 Agent System
All 3 V2 agents are complete, syntax-validated, and structurally tested:

**Writer Agent V2** (`agents/writer_agent_v2.py`)
- ✅ 5 content-type methods implemented
- ✅ Voice adaptation (strategic → tactical → technical)
- ✅ Cross-reference integration
- ✅ Resource format enforcement

**Curator Agent V2** (`agents/curator_agent_v2.py`)
- ✅ 5 research domains (CSV, Jon's work, industry, docs, strategic patterns)
- ✅ Context management
- ✅ Gap analysis

**Reviewer Agent V2** (`agents/reviewer_agent_v2.py`)
- ✅ Content-type-aware scoring
- ✅ 5 weighted evaluation dimensions
- ✅ 4.5/5.0 quality threshold

### Tests Passing
- ✅ Mock tests (4/4 passed) - Structure and methods validated
- ✅ Sample output tests (2/2 passed) - Quality standards validated
- ⏳ Full API tests - Waiting for credits OR using Claude Code directly

---

## 🔧 Development Workflow (Local Mode)

### Option 1: Use Claude Code Directly (Recommended for Dev)

Instead of calling the Anthropic API (which costs money), you can work directly with Claude Code in this conversation to:

1. **Generate content samples**
   - Ask me to write strategic frameworks
   - Ask me to write recipes
   - Ask me to research topics
   - Ask me to review content

2. **Test prompts and templates**
   - I'll use the exact same prompts that the agents would use
   - You can iterate on prompt quality
   - No API costs during development

3. **Validate output quality**
   - I'll produce content following the V2 agent standards
   - You can review and refine the approach
   - Once satisfied, the same prompts will work via API

**Example Development Loop:**
```
You: "Using the Writer V2 strategic framework method, write about the 4 C's Framework"

Me: [Generates content using exact Writer V2 system prompt and format]

You: "Good, but make it more specific about tool selection"

Me: [Refines based on feedback]

You: "Perfect, that's the quality bar. Let's try a recipe next."
```

### Option 2: SQLite Local Storage (When Ready)

When you want to store generated content:

```bash
# Create local database
sqlite3 content_library.db

# Store generated content
INSERT INTO content (type, title, body, created_at)
VALUES ('strategic_framework', 'Tooling Architecture', '...', datetime('now'));

# Query content
SELECT * FROM content WHERE type = 'strategic_framework';
```

**Database Schema (Simple):**
```sql
CREATE TABLE content (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content_type TEXT NOT NULL,  -- strategic_framework, recipe, etc.
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    research_context TEXT,
    cross_references TEXT,  -- JSON array
    review_score REAL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content_id INTEGER,
    strategic_value REAL,
    operator_utility REAL,
    specificity_evidence REAL,
    resource_format REAL,
    integration REAL,
    overall_score REAL,
    feedback TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (content_id) REFERENCES content(id)
);
```

---

## 🎯 Development Priorities

### Phase 1: Validate Content Quality (Current)
Work directly with Claude Code to generate samples of each content type:

1. **Strategic Frameworks** (3-5 samples)
   - Tooling & Agent Architecture ✅ (sample validated)
   - 4 C's Framework
   - AI Strategy & Adoption Framework
   - 8 Universal Agentic Patterns

2. **Use Case Recipes** (5-10 samples)
   - PRD Automation ✅ (sample validated)
   - Design QA Automation
   - User Interview Analysis
   - Competitive Research
   - Release Notes Generation

3. **Role Playbook Sections** (2-3 samples)
   - AI Product Manager: "From Feature Specs to Autonomous Features"
   - AI Designer: "From Manual QA to Automated Design Review"

4. **How-To Guides** (1-2 samples)
   - Setting Up Claude Projects for Team Use
   - Building Custom MCP Servers

### Phase 2: Build Content Strategy V2 (Next)
Once content quality is validated:

- Update Content Strategy Agent to plan library-wide IA
- Define production order (strategic → tactical → technical)
- Create content dependencies map

### Phase 3: Build Orchestrator V2 (After)
Multi-content-type production workflow:

- Batch production capabilities
- Quality gating (4.5+ threshold)
- Revision cycles
- Export to Notion

### Phase 4: Production Run (Final)
Full library generation:

- All strategic frameworks
- All role playbook sections
- All how-to guides
- All artifact documentation
- All 82 use case recipes

---

## 💰 Cost Management

### Current Approach (Dev Mode)
- **Claude Code**: Free for development/testing
- **Local SQLite**: Free storage
- **No API calls**: $0 cost during iteration

### Future Production Mode
When ready to automate:

- **Estimated Cost**: ~$15-25 for complete library
  - Strategic content: ~$5 (10-15 pieces × ~$0.30 each)
  - Role playbooks: ~$5 (20-30 sections × ~$0.15 each)
  - How-to guides: ~$3 (15-20 guides × ~$0.15 each)
  - Recipes: ~$8 (82 recipes × ~$0.10 each)
  - Reviews: ~$4 (all content reviewed)

- **With API Credits**: Add $25-50 to account for buffer

---

## 🚀 Next Steps

### Immediate (This Session)
1. **Validate content quality** - Generate 2-3 samples per content type using Claude Code
2. **Refine prompts** - Iterate until quality consistently hits 4.5+ standards
3. **Define production order** - Which content to generate first

### Short-term (Next Sessions)
1. **Build Content Strategy V2** - Library-wide IA planning
2. **Build Orchestrator V2** - Multi-content workflow
3. **Set up SQLite** - Local content storage

### Medium-term (When Ready to Deploy)
1. **Add API credits** - For automated production
2. **Run production batch** - Generate all content
3. **Export to Notion** - Publish to resource hub

---

## 📝 Development Commands

**Generate Strategic Framework:**
```
You: Using Writer V2's write_strategic_framework method, create a framework about [topic]. Include research context from [sources] and cross-references to [related content].
```

**Generate Recipe:**
```
You: Using Writer V2's write_use_case_recipe method, create a recipe for [use case]. Tool stack is [tools]. Expected outcome is [result].
```

**Review Content:**
```
You: Using Reviewer V2's review_content method, evaluate this [content_type]. Score on all 5 dimensions and provide feedback.
```

**Research Topic:**
```
You: Using Curator V2's research_strategic_patterns method, research [topic] focusing on [CPO-level/implementation/etc] insights.
```

---

## 🎓 Quality Standards (Enforced in Dev Mode)

Every piece of content must include:
- ✅ Real company examples (Linear, Vercel, Notion, etc.)
- ✅ Quantified metrics (85% faster, $26K savings, etc.)
- ✅ Specific tools (Claude Projects, MCP servers, etc.)
- ✅ Cross-references to related content
- ✅ Resource format (not marketing speak)
- ✅ Appropriate voice (strategic vs tactical vs technical)

---

## Bottom Line

**Current Status**: V2 agents validated and ready for content generation

**Development Mode**: Use Claude Code directly (this conversation) to generate and refine content without API costs

**Storage**: SQLite for local development, Notion for production

**Next Action**: Start generating content samples using Claude Code to validate quality before building automation

**Recommendation**: Generate 5-10 high-quality pieces manually with Claude Code first, then automate the rest once quality bar is proven
