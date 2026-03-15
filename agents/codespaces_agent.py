"""Codespaces / SSH cluster agent.

Connects to remote GitHub Codespaces (or any SSH host) to run distributed
tasks across the cluster.
"""

from __future__ import annotations

import logging
from typing import Any

from agents.base_agent import BaseAgent

logger = logging.getLogger(__name__)


class CodespacesAgent(BaseAgent):
    """Agent that manages and delegates tasks to remote Codespaces nodes."""

    name = "CodespacesAgent"
    description = "SSH cluster manager for distributed task execution across Codespaces."

    def run(self, task: str, **kwargs: Any) -> Any:
        """Dispatch *task* to the cluster.

        Args:
            task: Shell command or high-level task description.
            **kwargs: Optional ``host`` override.

        Returns:
            Dict with ``status``, ``host``, and ``output`` keys.
        """
        self._running = True
        logger.info("%s: starting task – %s", self.name, task)
        try:
            result = self._dispatch(task, **kwargs)
        except Exception as exc:
            logger.exception("%s: task failed – %s", self.name, exc)
            result = {"status": "error", "host": None, "output": str(exc)}
        finally:
            self._running = False
        return result

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _dispatch(self, task: str, **kwargs: Any) -> dict[str, Any]:
        """Select a node and execute the task via SSH.

        TODO: integrate with cluster.codespaces_manager.
        """
        return {"status": "ok", "host": None, "output": f"[CodespacesAgent] Task dispatched: {task}"}
