# Product Development

The product development cycle — shaping → prototyping → building → measuring — looks fundamentally different when you design it around AI from the start.

---

## The AI-native product lifecycle

Traditional Shape Up: 6-week cycles, shaped pitches, build teams.

AI-native adaptation: same phases, compressed timeline, AI handling the documentation and generation work at each stage.

**Shaping (compressed to days, not weeks):**
- Problem statement drafted with AI assistance, iterated quickly
- Feasibility assessment: AI surfaces relevant past decisions, technical constraints, similar past features
- Rough prototype to validate the concept — built in hours, not days
- Human judgment: does this solve the right problem?

**Prototyping (AI generates, human validates):**
- AI builds functional prototypes from the shaped pitch
- Designer iterates using the non-linear process
- PM reviews working prototype, not static wireframes
- Go/no-go based on real user interaction, not imagination

**Building (AI handles the routine):**
- Spec-to-ticket: requirements flow from the PRD into structured tickets automatically
- Code review: AI catches the issues that don't require human judgment
- Documentation: generated as a byproduct of building, not as a separate phase
- Human focus: architecture decisions, edge cases, integration complexity

**Measuring (continuous, not post-launch):**
- Instrumentation defined in the PRD, implemented automatically
- Dashboards generated for the success metrics defined during shaping
- Pattern detection: AI surfaces anomalies, human decides what they mean

---

## Worked example: PRD generation + review

The old workflow: PM writes PRD from scratch (4–8 hours), shares with team, gets async comments, resolves in a meeting.

The designed workflow:
1. PM uses AI to draft PRD from the shaped pitch — 30 minutes instead of 4 hours
2. AI validates the PRD against the design system, past similar features, and open technical constraints
3. Design and engineering agents review for feasibility and completeness in parallel
4. PM reviews the flagged gaps and resolves them
5. PRD published; ticket generation runs automatically

Human time: 1–2 hours. The PM's job shifts from writing to editing and deciding.

---

## The pattern library (gated)

- PRD generation + review workflow — full prompt chain with validation
- Spec-to-ticket pipeline — structured ticket creation from PRD sections
- Code review + documentation loop — automated review with human escalation path

<!-- [NEEDS: Jon to validate against NYT lifecycle doc and add real examples from client work. nyt-product/ai-native-lifecycle.md is the primary source.] -->
