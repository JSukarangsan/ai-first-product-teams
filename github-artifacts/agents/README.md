# Agent Definitions

Production agent configurations with tools, memory, and integration patterns.

## What's an Agent?

An agent is an AI system configured with:
- **Tools**: APIs and services it can access
- **Memory**: Context retention and retrieval
- **Instructions**: Behavioral guidelines
- **Triggers**: When and how it activates

## Agent Categories

### Product Agents
- Sprint Planning Agent
- Feature Spec Generator
- User Story Writer
- Backlog Prioritizer

### Design Agents
- Design Review Agent
- Design System Checker
- Accessibility Auditor
- UI Copy Editor

### Engineering Agents
- Code Reviewer
- Documentation Generator
- Test Case Writer
- Deployment Coordinator

### Cross-Functional Agents
- Meeting Summarizer
- Decision Logger
- Status Reporter
- Knowledge Base Curator

## Agent Definition Format

Each agent definition includes:
```yaml
name: Agent Name
purpose: What problem it solves
triggers:
  - When it should run
tools:
  - API or service it needs
memory:
  type: short-term | long-term | hybrid
  retention: Duration and scope
instructions: |
  System instructions for the agent
examples:
  - Sample inputs and outputs
```

*Content to be populated during Phase 3: Content Production*
