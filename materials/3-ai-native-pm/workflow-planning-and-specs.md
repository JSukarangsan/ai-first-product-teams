# Workflow: Planning and Specs

The PRD is the PM's primary output — the document that translates strategic direction into something an engineering team can build. It's also historically one of the most time-consuming parts of the job, requiring the PM to simultaneously hold user needs, technical constraints, business goals, and UX principles in mind while producing a clear, unambiguous specification.

AI doesn't replace the judgment. It eliminates the typing.

---

## Shape → prompt → first draft → judgment pass

The AI-native planning workflow has four stages. Understanding the sequence matters because the failure mode is usually collapsing two stages into one.

**Stage 1: Shape**

Shaping happens before any spec is written — AI-assisted or otherwise. The PM defines the problem, establishes the appetite (how much is this problem worth solving?), and rough-sketches the solution space. This is the most human-intensive part of the workflow.

Good shaping produces a brief that contains: the problem statement (specific, user-grounded), the appetite, the solution sketch (rough, not final), what's explicitly out of scope, and the open questions. This brief is the input to the AI — not a list of features, but a structured problem definition.

A weak shaping brief produces a weak PRD no matter how good the AI is. The PRD reflects the quality of the brief.

**Stage 2: Prompt**

The PM writes a generation prompt that includes:
- The shaped brief (full text)
- Relevant context from the context library (similar past features, prior decisions, design system constraints)
- The target PRD format (headings, required sections, what each section should contain)
- What the AI should specifically not do (don't invent technical implementation details, don't add features not in the brief, don't speculate about edge cases not identified in research)

This step takes 30-60 minutes. It feels like setup, but it's actually the PM's highest-leverage input into the PRD quality. PMs who skip to "write me a PRD for X" and then complain about the output quality are producing the outcome they set up.

**Stage 3: First draft**

Claude produces a complete PRD draft. The output includes all sections: problem statement, user stories, success metrics, functional requirements, edge cases, open questions, out of scope. Complete first drafts take 20-40 minutes to generate. The PM does not touch the keyboard during this time.

**Stage 4: Judgment pass**

This is the PM's job. The judgment pass is not editing for style — it's reviewing for substance. The PM is looking for:

- **Missing strategic context:** What does the AI not know about why we're doing this? What decisions were made in the room that didn't make it into the brief?
- **Wrong assumptions:** Where did the AI fill in gaps with plausible-sounding but incorrect assumptions about the user or the business?
- **Scope drift:** Features or requirements the AI added that weren't in the brief
- **Missing constraints:** Technical or legal or business constraints the AI doesn't know about
- **Wrong success metrics:** Metrics that sound reasonable but don't actually measure whether the feature succeeded

The judgment pass typically takes 1-2 hours and produces 20-40% of the PRD's final content. The AI wrote the structure; the PM wrote the meaning.

---

## PRD as executable context (not just a human document)

The AI-native PRD serves two audiences simultaneously: the human team and the AI systems that will operate on it downstream.

In a traditional workflow, the PRD is a communication document. Engineers read it, internalize it, ask clarifying questions. The PRD's job is to convey intent to humans who will interpret it.

In an AI-native workflow, the PRD also gets processed by AI systems — ticket generation workflows, documentation generators, QA test generators. The PRD needs to be structured in a way that these systems can work with it reliably.

**Practical implications:**

- User stories should be atomic and consistently formatted (AI ticket generators need consistent structure to produce good output)
- Acceptance criteria should be specific and binary where possible ("user can filter by date range" vs. "user can manage dates")
- Edge cases should be enumerated, not gestured at ("behavior when user has zero items" not "handle empty states")
- Decisions and their rationale should be explicit in the document, not implied by what's missing

The PRD template in the artifacts section is structured for both audiences. The habits that make PRDs machine-readable also make them better human communication — clearer, more specific, fewer assumptions.

---

## Multi-perspective PRD review (specialized reviewer agents)

One of the highest-ROI patterns from the ccforpms framework: run specialized reviewer agents on the PRD draft before sharing with stakeholders.

**How it works:**

After the PM's judgment pass, run the PRD through three concurrent reviewers:

1. **The engineer reviewer:** "Read this PRD as a senior software engineer. What's technically ambiguous? Where will you need to make architectural decisions that should be the PM's decision? What's missing that you'll need to build this?"

2. **The design reviewer:** "Read this PRD as a senior product designer. What interaction patterns are assumed but not specified? What edge cases have design implications? What does 'success' look like visually — and is that specified?"

3. **The user reviewer:** "Read this PRD as a skeptical user who will use this feature. Where does the proposed solution not actually solve the stated problem? Where might it create new friction? What will users misunderstand?"

Each reviewer returns a set of specific questions and gaps. The PM decides which to address in the PRD, which to discuss in the kickoff, and which to defer.

This takes an additional 1-2 hours total. It routinely catches gaps that would have become blocking questions mid-sprint or, worse, shipped wrong.

---

## Ticket generation from PRD — how it actually works

The workflow from PRD to tickets is the one teams get most excited about and most disappointed by. Setting expectations correctly matters.

**What works well:**

Structured, complete PRDs with atomic user stories and clear acceptance criteria produce good ticket drafts. The AI breaks user stories into tasks, assigns rough complexity labels, and identifies dependencies. A PM with a well-formed PRD can go from spec to full sprint ticket queue in 30-45 minutes, down from a half-day of manual ticket writing.

**What doesn't work:**

PRDs with fuzzy requirements, implied scope, or missing edge cases produce ticket drafts that look complete but will generate blocking questions in sprint planning. Ticket generation doesn't improve a bad PRD — it exposes it.

Tickets also inherit the PRD's assumptions. If the PRD says "user can export as CSV" without specifying what fields are included, the ticket will say the same thing. The engineer will figure it out — and what they figure out may not be what the PM intended.

**The PM's role in ticket review:**

After ticket generation, the PM does a pass focused on context, not structure. Are the acceptance criteria specific enough to be testable? Does each ticket have enough context that an engineer who didn't write the PRD can implement it without a question? Is there anything the AI added that shouldn't be there?

This review takes 30-45 minutes. Skipping it is how teams ship something technically correct that doesn't do what the PM actually wanted.

---

## Competitive strategy workflow

Competitive analysis is another high-frequency PM task that compresses dramatically with AI.

**Weekly competitive brief (automated):**

Set up a weekly agent that pulls competitor release notes, pricing page changes, G2/Capterra review sentiment shifts, and relevant news. Synthesize into a 1-page brief: what changed, what it signals, what the PM should do with the information (or not).

**Strategic competitive analysis (quarterly, AI-assisted):**

For deep competitive analysis, the workflow is: gather materials (competitor pricing pages, feature lists, user reviews, company blog posts, job postings for competitive signal), feed to Claude with a strategic prompt, produce first draft of competitive landscape. PM's judgment pass adds: what this means for the roadmap, where the gaps represent opportunity, where the PM recommends not competing directly.

The AI produces the fact-gathering and pattern recognition. The PM provides the strategic interpretation. Combined, this takes one day instead of one week.

<!-- [NEEDS JON: Specific competitive intelligence setup from client work — any specific prompt patterns that worked especially well for the competitive analysis workflow? Any tools beyond Perplexity that have been reliable?] -->

---

## The PM's edit pass: what AI misses every time

After enough PRDs, patterns emerge in what AI consistently gets wrong. Knowing these saves review time.

**Strategic context it can't infer:** The AI knows the brief. It doesn't know that this feature is a commitment to an enterprise customer, or that there's a regulatory constraint coming in Q3, or that the VP of Engineering already reviewed a similar proposal last year and rejected it for architectural reasons. These contexts change the spec, and only the PM knows them.

**The "why now":** The AI will write a perfectly reasonable problem statement. It won't capture why this problem is worth solving *this quarter* versus deprioritizing it. The "why now" argument is strategic context that belongs in the PRD and only the PM can write.

**What we're not building:** The AI, given a brief, will add features. It's trying to be helpful. The PM's judgment pass always includes a scan for scope creep — requirements the AI added that sound reasonable but weren't decided. The "out of scope" section is where the PM's judgment most clearly shows.

**Tradeoffs and their rationale:** The AI can identify tradeoffs. It can't make them. When there's a tension between user experience and implementation complexity, the AI will present both sides. The PM decides — and the PRD should reflect the decision and its reasoning, not just present the options.
