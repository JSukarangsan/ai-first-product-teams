"""
Base Agent class for content production system
"""

import os
from typing import Dict, Any, Optional
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


class BaseAgent:
    """
    Base class for all specialized agents
    Handles Claude API interaction and common functionality
    """

    def __init__(self, agent_name: str, model: str = "claude-sonnet-4-5-20250929"):
        self.agent_name = agent_name
        self.model = model
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.conversation_history = []

    def create_message(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        max_tokens: int = 4096,
        temperature: float = 1.0
    ) -> str:
        """
        Send message to Claude and get response

        Args:
            prompt: User message content
            system_prompt: System prompt (agent instructions)
            max_tokens: Maximum response length
            temperature: Sampling temperature

        Returns:
            str: Agent's response
        """
        messages = [{"role": "user", "content": prompt}]

        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system_prompt if system_prompt else self._get_system_prompt(),
            messages=messages
        )

        # Extract text from response
        response_text = ""
        for block in response.content:
            if block.type == "text":
                response_text += block.text

        # Store in conversation history
        self.conversation_history.append({
            "prompt": prompt,
            "response": response_text,
            "model": self.model
        })

        return response_text

    def _get_system_prompt(self) -> str:
        """
        Override in subclasses to provide agent-specific system prompt
        """
        raise NotImplementedError("Subclasses must implement _get_system_prompt()")

    def get_conversation_history(self) -> list:
        """Return full conversation history for this agent"""
        return self.conversation_history

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
