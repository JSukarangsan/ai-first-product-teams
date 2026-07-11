# Agent System Redesign Summary

**Date**: January 13, 2026
**Status**: Redesigned for Holistic Playbook Content
**Key Insight**: Agents now think about the entire library, not just use case recipes

---

## What Changed

### Previous Design (Narrow Scope)
- **Focus**: Only use case recipe production
- **Source**: CSV data only
- **Output**: 82 recipes
- **Limitation**: Recipes are just one part of the playbook

### New Design (Holistic Scope)
- **Focus**: Entire playbook content production
- **Sources**: CSV + Jon's work + industry research + documentation
- **Output**: All 5 content types across the complete library
- **Advantage**: Agents understand how everything fits together

---

## The Complete Library Architecture

Agents now think about building this entire research library:

```
AI-First Product Teams Playbook
│
├── Main Reading Room: Strategic Frameworks
│   ├── Operating Model (4 C's, 8 Patterns, Navigator) ← Already exists
│   ├── Tooling & Agent Architecture (3-layer model) ← NEW
│   └── AI Strategy & Adoption Framework ← NEW
│
├── Role-Specific Wings: Practical Playbooks
│   ├── AI Product Manager Playbook ← Exists, needs expansion
│   ├── AI Designer Playbook ← Exists, needs expansion
│   └── AI Engineering Lead (future)
│
├── Technical Workshop: How-To Guides
│   ├── Context Engineering Library ← Exists
│   └── Coordination Workflows (6 guides) ← NEW
│       ├── Design→Code Workflows
│       ├── Prototyping & Validation
│       ├── Research Synthesis
│       ├── Design System Management
│       ├── Requirements Flow
│       └── Cross-Functional Coordination
│
├── Reference Library: Downloadable Artifacts
│   ├── Agents (Weekly Reviewer, etc.) ← Exists
│   ├── Templates (ROI Calculator, Evals) ← Exists
│   ├── System Instructions (Brand Voice) ← Exists
│   └── Skills (Design Review) ← Exists
│
└── Specialized Collections: Use Case Recipes
    ├── Product Management (30+ recipes) ← NEW
    ├── Design (20+ recipes) ← NEW
    └── Cross-Functional (30+ recipes) ← NEW
```

---

## 5 Content Types Agents Now Handle

### 1. Strategic Framework Content
**Purpose**: CPO-level decision models
**Template**: Concept → Model → Application → Examples → Considerations
**Examples**: Tooling Architecture, AI Strategy Framework
**Voice**: Strategic, decision-focused, C-level language

### 2. Role Playbook Content
**Purpose**: Practitioner transformation guides
**Template**: Evolution → Paths → Skills → Tools → Success Patterns
**Examples**: PM Playbook, Designer Playbook
**Voice**: Tactical, role-specific, actionable

### 3. How-To Guide Content
**Purpose**: Step-by-step implementation
**Template**: Problem → Approach → Steps → Tools → Outcomes → Troubleshooting
**Examples**: Context Engineering, Coordination Workflows
**Voice**: Technical, instructional, detailed

### 4. Downloadable Artifact Documentation
**Purpose**: Template/tool documentation
**Template**: What → Why → How → Setup → Customize → Measure
**Examples**: Weekly Reviewer, ROI Calculator, Design Review Skill
**Voice**: Practical, setup-focused, results-oriented

### 5. Use Case Recipe Content
**Purpose**: Specific AI implementations
**Template**: Pain → Workflow (3 levels) → Tools → Outcomes → Implementation
**Examples**: PRD Automation, Design System Audit
**Voice**: Specific, maturity-staged, operator-friendly

---

## Redesigned Agent Capabilities

### Writer Agent V2

**Now Writes**:
- All 5 content types (not just recipes)
- Adapts voice: Strategic → Tactical → Technical
- Creates cross-references across library
- Maintains resource format throughout

**Methods**:
- `write_strategic_framework()` - CPO-level decision models
- `write_role_playbook_section()` - PM/Designer guidance
- `write_how_to_guide()` - Implementation instructions
- `write_artifact_documentation()` - Template/tool docs
- `write_use_case_recipe()` - Specific implementations

**System Prompt**: 600+ lines covering all 5 content types with templates, quality standards, and cross-reference strategy

---

### Curator Agent V2 (TO DO)

**Now Researches**:
- CSV use case data (existing)
- Jon's work (Evissa, NYT, AI Agencies course)
- Industry sources (company blogs, talks, papers)
- Tool documentation
- Strategic patterns across sources

**Methods**:
- `research_strategic_patterns()` - Extract CPO-level insights
- `research_role_transformations()` - Analyze career/skills evolution
- `research_implementation_approaches()` - Find real-world examples
- `research_jon_work()` - Extract proof points from Jon's projects
- `batch_research()` - Multi-source synthesis

**Context Management**: Tracks entire library, not just recipes

---

### Reviewer Agent V2 (TO DO)

**Now Evaluates**:
- Strategic Value (30%) - Does this help leaders think strategically?
- Operator Utility (25%) - Can practitioners implement this?
- Specificity & Evidence (20%) - Real examples, metrics, citations?
- Resource Format (15%) - Clear, concise, elaborates on principles?
- Integration (10%) - Fits within library, cross-references present?

**Content Type Awareness**: Different standards for strategic vs tactical vs technical

---

### Content Strategy Agent V2 (TO DO)

**Now Plans**:
- Complete library IA (not just recipe organization)
- User journeys across content types
- Progressive disclosure strategy
- Cross-pollination architecture
- Full playbook coherence

**Methods**:
- `analyze_library_ia()` - Entire playbook structure
- `plan_user_journeys()` - CPO vs PM vs Designer paths
- `recommend_cross_references()` - Strategic ↔ Practical ↔ Technical links
- `validate_completeness()` - Are all angles covered?

**IA Linter**: Now checks library-level patterns, not just page-level

---

## Production Workflow (Redesigned)

### Phase 1: Strategic Layer
1. Curator researches strategic patterns (industry trends, company approaches)
2. Writer creates AI Strategy & Adoption Framework
3. Writer creates Tooling & Agent Architecture guide
4. Reviewer evaluates strategic value + integration
5. Content Strategy validates connection to existing Operating Model

### Phase 2: Coordination Layer
1. Curator researches coordination workflows (handoff patterns, tool integrations)
2. Writer creates 6 Coordination Workflow guides
3. Each workflow references relevant recipes (forward-looking)
4. Reviewer evaluates actionability + specificity
5. Content Strategy validates flow and cross-references

### Phase 3: Role Playbook Expansion
1. Curator researches additions (new workflows, tools, coordination aspects)
2. Writer expands PM/Designer playbooks with coordination sections
3. Writer links playbooks to new frameworks and workflows
4. Reviewer evaluates role relevance + utility
5. Content Strategy validates integration

### Phase 4: Use Case Recipes
1. Curator researches CSV use cases + real implementations
2. Writer creates 82 recipes (may use specialized sub-system)
3. Each recipe cross-references frameworks, playbooks, guides
4. Reviewer evaluates specificity + actionability
5. Content Strategy validates organization and findability

### Phase 5: Quality & Integration
1. Content Strategy analyzes complete library IA
2. Validates all cross-references work
3. Ensures progressive disclosure working
4. Confirms user journeys functional
5. Jon reviews and approves

---

## Key Design Principles

### 1. The Library Metaphor

Not a collection of isolated articles. A coherent research library where:
- Every section has a purpose in the whole
- Strategic content connects to tactical implementation
- Tactical content connects to technical execution
- Technical content references strategic frameworks
- Recipes demonstrate frameworks in action

### 2. Cross-Pollination Strategy

Every piece of content connects across the library:

**Strategic → Tactical → Technical → Specific**

Example flow:
- 4 C's Framework (Strategic) identifies Coordination as PRIMARY GAP
- → PM Playbook (Tactical) shows how PMs coordinate with Design/Eng
- → Design→Code Workflow Guide (Technical) provides implementation steps
- → PRD Automation Recipe (Specific) shows concrete example with tools

### 3. Progressive Disclosure

Users enter at different depths:

**10 min**: Strategic overview (frameworks only)
**30 min**: Role deep-dive (playbook for their role)
**1-2 hrs**: Implementation guide (how-to with tools)
**Ongoing**: Specialist reference (artifacts + recipes)

### 4. Operator Success

Can the user:
- Find entry point in <30 seconds?
- Navigate to specific content in <3 clicks?
- See actionable next steps?
- Download/implement something today?

---

## Files Created/Updated

### New Files
✅ `CONTENT_ARCHITECTURE.md` - Complete library structure
✅ `agents/writer_agent_v2.py` - Redesigned for all 5 content types (600+ lines)
✅ `AGENT_SYSTEM_REDESIGN.md` - This summary

### To Update
⏳ `agents/curator_agent.py` → `curator_agent_v2.py`
⏳ `agents/reviewer_agent.py` → `reviewer_agent_v2.py`
⏳ `agents/content_strategy_agent.py` → Update for full library IA
⏳ `agents/orchestrator.py` → Update for multi-content-type production

---

## Next Steps for Jon

### Option 1: Validate Redesign (30 min)
1. Review `CONTENT_ARCHITECTURE.md`
2. Review `agents/writer_agent_v2.py` system prompt
3. Confirm this is the right direction
4. Provide feedback on scope/priorities

### Option 2: Test Strategic Content (1 hour)
1. Complete Curator V2 + Reviewer V2 redesign
2. Produce one strategic framework (e.g., Tooling Architecture)
3. Review output quality
4. Refine before full production

### Option 3: Full Implementation (1 week)
**Days 1-2**: Complete agent redesigns + test each content type
**Days 3-4**: Produce strategic layer + coordination workflows
**Days 5-6**: Expand role playbooks + produce key recipes
**Day 7**: QA, integration, publish

---

## Bottom Line

**What Changed**: Agents now think holistically about the entire playbook, not just use case recipes.

**Why It Matters**: The playbook is a comprehensive strategic guide for CPOs. Use cases are just one specialized collection within the complete library.

**What's Ready**: Writer Agent V2 fully redesigned for all 5 content types.

**What's Next**: Complete Curator V2 + Reviewer V2, then test strategic content production.

**Recommendation**: Validate this direction before completing the redesign. Does this match your vision for the agents thinking about "the entire library"?
