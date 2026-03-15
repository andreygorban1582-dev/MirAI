"""Research agent – autonomous web research and information gathering."""

from __future__ import annotations

import logging
from typing import Any

from agents.base_agent import BaseAgent

logger = logging.getLogger(__name__)


class ResearchAgent(BaseAgent):
    """Agent that searches the web and synthesises information."""

    name = "ResearchAgent"
    description = "Performs internet research, summarises findings, and stores results."

    def run(self, task: str, **kwargs: Any) -> Any:
        """Execute a research task.

        Args:
            task: Natural-language research question or topic.

        Returns:
            Dict with ``status`` and ``summary`` keys.
        """
        self._running = True
        logger.info("%s: starting task – %s", self.name, task)
        try:
            result = self._dispatch(task, **kwargs)
        except Exception as exc:
            logger.exception("%s: task failed – %s", self.name, exc)
            result = {"status": "error", "summary": str(exc)}
        finally:
            self._running = False
        return result

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _dispatch(self, task: str, **kwargs: Any) -> dict[str, Any]:
        """Search the web and synthesise an answer.

        TODO: integrate with internet_search and browser_automation tools.
        """
        return {"status": "ok", "summary": f"[ResearchAgent] Research initiated: {task}"}
