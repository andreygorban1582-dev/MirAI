"""Base agent – abstract foundation for all MirAI agents."""

from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from typing import Any

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """Abstract base class that all MirAI agents inherit from."""

    #: Human-readable name displayed in logs and the dashboard.
    name: str = "BaseAgent"
    #: Short description of what this agent does.
    description: str = ""

    def __init__(self, tools: list[Any] | None = None) -> None:
        self.tools: list[Any] = tools or []
        self._running: bool = False

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    @abstractmethod
    def run(self, task: str, **kwargs: Any) -> Any:
        """Execute the given *task*.

        Args:
            task: Natural-language task description.
            **kwargs: Agent-specific keyword arguments.

        Returns:
            Task result (format depends on the agent subclass).
        """

    def stop(self) -> None:
        """Signal the agent to stop any ongoing work."""
        self._running = False
        logger.info("%s: stop requested.", self.name)

    def status(self) -> dict[str, Any]:
        """Return a status snapshot of the agent."""
        return {"name": self.name, "running": self._running}

    # ------------------------------------------------------------------
    # Tool helpers
    # ------------------------------------------------------------------

    def use_tool(self, tool_name: str, **kwargs: Any) -> Any:
        """Invoke a registered tool by name.

        Args:
            tool_name: Name of the tool to call.
            **kwargs: Arguments forwarded to the tool.

        Returns:
            Tool output.
        """
        from agents.tool_registry import ToolRegistry
        tool = ToolRegistry.get(tool_name)
        if tool is None:
            raise ValueError(f"Tool '{tool_name}' is not registered.")
        return tool(**kwargs)
