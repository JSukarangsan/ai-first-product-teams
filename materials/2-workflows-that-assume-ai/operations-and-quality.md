# Operations & Quality

<!-- [CREATE: This section requires Jon's direct experience. The 8-agentic-patterns draft has structural patterns but no worked examples for product operations specifically. Write from real client experience.] -->

Operations and quality work is where AI-native teams reclaim the most time that currently disappears into coordination. Status updates, incident response, QA cycles, documentation — these are high-volume, pattern-driven tasks that AI handles well with the right infrastructure.

---

## Three patterns

**Documentation as byproduct.** The biggest waste in most product orgs: writing documentation as a separate step after the real work. In AI-native teams, documentation is generated as a byproduct of doing the work. PRDs generate tickets. Code commits generate changelogs. Design decisions generate handoff specs. The documentation exists because the workflow produces it, not because someone found time to write it.

**QA automation with human escalation.** AI runs the systematic checks — accessibility, component compliance, edge case coverage, regression testing. Human judgment handles the things that require it: "does this feel right," "does this match the intent," "does this solve the actual user problem." The escalation path is explicit: AI flags, human decides.

**Incident response coordination.** When something breaks, the time lost to coordination — who knows what, who needs to know, what's the current status — is often as large as the time lost to the fix itself. AI-native incident response: a single context document that all roles see simultaneously. Engineering sees errors. PM sees customer impact. Design sees UI contributions. Shared context, coordinated response, 40% faster resolution.

---

## What needs to exist first

These workflows require context infrastructure. The QA agent needs to know your component library to flag violations. The documentation workflow needs to know your team's format to generate useful output. The incident response system needs to know which role needs what information.

This is why operations workflows are built after the context foundation is in place, not before.

<!-- [NEEDS: Jon to write the worked example from real client experience. The evals framework from the AI for Agencies course (45-60 min/week QA process) is a good starting point — can Jon describe how that worked in practice?] -->

---

## The pattern library (gated)

- Incident response agent — shared context for multi-role coordination
- QA automation patterns — what AI checks, what humans check, the escalation rules
- Documentation-as-byproduct — the workflow triggers that generate docs automatically
