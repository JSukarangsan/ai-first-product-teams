# The Context Stack

Context isn't one thing. It's four layers, each serving a different function. Understanding the stack is what separates teams that get marginal AI gains from teams that get compounding ones.

---

## Memory: What Persists

Memory is the information that carries forward across sessions. Without it, every interaction starts from scratch. With it, the AI knows your project, your decisions, your constraints — and every new session builds on what came before.

**Persistent memory** spans projects and time: your organization's design system, your codebase patterns, your team's ways of working. This lives in CLAUDE.md files, project context, MCP-accessible knowledge bases.

**Session memory** is what you build within a conversation: the brief you've written, the directions you've explored, the decisions you've made. This is why the brief is the first prompt — it's the starting memory for everything that follows.

The practical question: what needs to carry forward and where does it live? Teams that answer this question deliberately build compounding context. Teams that don't rebuild it every session.

---

## Retrieval: What Gets Surfaced

Retrieval is what gets pulled into context at the moment of work. RAG (retrieval-augmented generation) is the technical mechanism — when you ask a question, the system surfaces relevant documents, decisions, and patterns before answering.

Without retrieval infrastructure, context is only what you manually include in the prompt. With it, the AI can surface:
- Past decisions that are relevant to the current problem
- Design patterns that match the current component
- Customer feedback that relates to the current feature
- Technical constraints from the codebase

The shift: from "let me remember to include the relevant context" to "the system surfaces relevant context automatically."

---

## Tools: What AI Can Access and Act On

Tools extend what the model can do. MCPs (Model Context Protocol servers) connect AI to live systems: Figma, GitHub, Notion, databases, APIs. The model doesn't just know about your design system — it can read it directly. Doesn't just know about your tickets — it can see their current state.

This is the difference between AI that knows things and AI that can act on them. A well-tooled AI can:
- Read a Figma file and extract component structures
- Check a GitHub repo and see current code patterns
- Pull customer feedback from Notion
- Generate and run code directly

Tools are where context becomes capability.

---

## Instructions: System-Level Policy

Instructions are the standing context that shapes every interaction — not project-specific, but behavioral. CLAUDE.md files at the repo, team, or project level encode:
- How we write code here (language, patterns, conventions)
- What our design system expects
- Our quality standards
- What the AI should and shouldn't do

Instructions are the "what to remember always" layer. They're set once and inherited by every session. Update once, everyone gets the update.

The pattern for teams: a shared CLAUDE.md at the organization level encoding team standards, plus project-level CLAUDE.md files with project-specific context. Everyone working in the same repo gets the same institutional knowledge loaded automatically.

---

## The Stack Together

| Layer | Function | Where It Lives |
|---|---|---|
| Memory | What persists across sessions | CLAUDE.md files, project briefs, decisions logs |
| Retrieval | What gets surfaced at the moment of work | RAG systems, knowledge bases, MCP-accessible docs |
| Tools | What AI can access and act on | MCP servers, API integrations |
| Instructions | Standing behavioral policy | CLAUDE.md (team + project level) |

The stack is cumulative. Instructions shape behavior. Memory provides history. Tools provide live access. Retrieval surfaces what's relevant. A team that has all four layers working is operating on a fundamentally different plane than one working from scratch each session.

<!-- [NEEDS: Jon to add a concrete example of what the stack looks like for one of his client projects or for Summer Friday itself] -->
