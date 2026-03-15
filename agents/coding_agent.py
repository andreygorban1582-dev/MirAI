"""Coding agent – autonomous code generation and execution."""

from __future__ import annotations

import logging
from typing import Any

from agents.base_agent import BaseAgent

logger = logging.getLogger(__name__)


class CodingAgent(BaseAgent):
    """Agent specialised in writing, running, and debugging code."""

    name = "CodingAgent"
    description = "Generates code, executes it in a sandbox, and returns results."

    def run(self, task: str, **kwargs: Any) -> Any:
        """Execute a coding task.

        Args:
            task: Natural-language task description (e.g. ``"Write a Python web scraper"``).

        Returns:
            Dict with ``status``, ``code``, and ``output`` keys.
        """
        self._running = True
        logger.info("%s: starting task – %s", self.name, task)
        try:
            result = self._dispatch(task, **kwargs)
        except Exception as exc:
            logger.exception("%s: task failed – %s", self.name, exc)
            result = {"status": "error", "code": "", "output": str(exc)}
        finally:
            self._running = False
        return result

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _dispatch(self, task: str, **kwargs: Any) -> dict[str, Any]:
        """Parse *task*, generate code, and optionally execute it.

        TODO: integrate with CodingModel and code_executor tool.
        """
        return {"status": "ok", "code": "", "output": f"[CodingAgent] Task accepted: {task}"}
