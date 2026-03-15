"""Hacking agent – autonomous cybersecurity task execution."""

from __future__ import annotations

import logging
from typing import Any

from agents.base_agent import BaseAgent

logger = logging.getLogger(__name__)


class HackingAgent(BaseAgent):
    """Agent specialised in cybersecurity research and CTF tasks."""

    name = "HackingAgent"
    description = "Performs recon, vulnerability analysis, and CTF challenge solving."

    def run(self, task: str, **kwargs: Any) -> Any:
        """Execute a cybersecurity task.

        Args:
            task: Natural-language task description (e.g. ``"Run a port scan on 10.0.0.1"``).

        Returns:
            Dict with ``status`` and ``output`` keys.
        """
        self._running = True
        logger.info("%s: starting task – %s", self.name, task)
        try:
            result = self._dispatch(task, **kwargs)
        except Exception as exc:
            logger.exception("%s: task failed – %s", self.name, exc)
            result = {"status": "error", "output": str(exc)}
        finally:
            self._running = False
        return result

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _dispatch(self, task: str, **kwargs: Any) -> dict[str, Any]:
        """Parse *task* and call the appropriate tool(s).

        TODO: replace with LLM-driven tool selection.
        """
        return {"status": "ok", "output": f"[HackingAgent] Task accepted: {task}"}
