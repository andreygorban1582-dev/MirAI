"""DeepSeek agent – accesses DeepSeek AI models via browser automation.

Uses Playwright to interact with the DeepSeek web interface, enabling free
access to their hosted models without requiring an API key.
"""

from __future__ import annotations

import logging
from typing import Any

from agents.base_agent import BaseAgent

logger = logging.getLogger(__name__)


class DeepseekAgent(BaseAgent):
    """Agent that queries DeepSeek via browser automation."""

    name = "DeepseekAgent"
    description = "Accesses DeepSeek AI models through browser automation."

    def run(self, task: str, **kwargs: Any) -> Any:
        """Send *task* to DeepSeek and return the response.

        Args:
            task: Prompt / question to send to DeepSeek.

        Returns:
            Dict with ``status`` and ``response`` keys.
        """
        self._running = True
        logger.info("%s: starting task – %s", self.name, task)
        try:
            result = self._dispatch(task, **kwargs)
        except Exception as exc:
            logger.exception("%s: task failed – %s", self.name, exc)
            result = {"status": "error", "response": str(exc)}
        finally:
            self._running = False
        return result

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _dispatch(self, task: str, **kwargs: Any) -> dict[str, Any]:
        """Open DeepSeek in a headless browser and extract the reply.

        TODO: implement with Playwright browser_automation tool.
        """
        return {"status": "ok", "response": f"[DeepseekAgent] Task queued: {task}"}
