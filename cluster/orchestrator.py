"""Cluster orchestrator – distributes tasks across SSH nodes."""

from __future__ import annotations

import logging
from typing import Any

from cluster.codespaces_manager import CodespacesManager

logger = logging.getLogger(__name__)


class ClusterOrchestrator:
    """Distributes agent tasks across a pool of Codespaces / SSH nodes."""

    def __init__(self, manager: CodespacesManager | None = None) -> None:
        self._manager = manager or CodespacesManager()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def submit(self, command: str, host: str | None = None) -> dict[str, Any]:
        """Submit *command* to a cluster node.

        Args:
            command: Shell command to execute.
            host: Specific host to target. If ``None``, selects automatically.

        Returns:
            Dict with ``'host'``, ``'stdout'``, ``'stderr'``, and ``'returncode'`` keys.
        """
        target = host or self._pick_host()
        if target is None:
            return {"host": None, "stdout": "", "stderr": "No hosts available.", "returncode": "1"}
        result = self._manager.run_command(target, command)
        return {"host": target, **result}

    def broadcast(self, command: str) -> list[dict[str, Any]]:
        """Run *command* on all registered cluster nodes.

        Returns:
            List of result dicts (one per host).
        """
        results = []
        for host in self._manager.hosts:
            result = self._manager.run_command(host, command)
            results.append({"host": host, **result})
        return results

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _pick_host(self) -> str | None:
        """Select the least-loaded available host.

        TODO: implement proper load balancing.
        """
        if self._manager.hosts:
            return self._manager.hosts[0]
        return None
