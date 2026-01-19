"""
AI-First Product Teams Playbook - Agent System
Multi-agent content production system using Claude Agent SDK
"""

# V2 Agents (Holistic Content Scope)
from .writer_agent_v2 import WriterAgentV2
from .reviewer_agent_v2 import ReviewerAgentV2
from .curator_agent_v2 import CuratorAgentV2
from .content_strategy_agent_v2 import ContentStrategyAgentV2
from .orchestrator_v2 import AgentOrchestratorV2

# V1 Agents (Legacy)
from .content_strategy_agent import ContentStrategyAgent
from .orchestrator import AgentOrchestrator

# Legacy V1 agents (preserved for reference)
from .writer_agent import WriterAgent
from .reviewer_agent import ReviewerAgent
from .curator_agent import CuratorAgent

__all__ = [
    # V2 Agents (Primary)
    'WriterAgentV2',
    'ReviewerAgentV2',
    'CuratorAgentV2',
    'ContentStrategyAgentV2',
    'AgentOrchestratorV2',

    # V1 Agents (Legacy)
    'ContentStrategyAgent',
    'AgentOrchestrator',
    'WriterAgent',
    'ReviewerAgent',
    'CuratorAgent'
]
