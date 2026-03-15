"""Codespaces SSH manager – connects to and manages remote Codespaces nodes."""

from __future__ import annotations

import logging
from typing import Any

from config.settings import settings

logger = logging.getLogger(__name__)


class CodespacesManager:
    """Manages SSH connections to GitHub Codespaces cluster nodes."""

    def __init__(
        self,
        hosts: list[str] | None = None,
        ssh_key: str | None = None,
    ) -> None:
        self.hosts: list[str] = hosts or settings.codespaces_hosts
        self.ssh_key: str = ssh_key or settings.codespaces_ssh_key
        self._connections: dict[str, Any] = {}

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def connect(self, host: str) -> None:
        """Establish an SSH connection to *host*.

        Args:
            host: Hostname or ``user@hostname`` string.
        """
        if host in self._connections:
            logger.debug("Already connected to %s", host)
            return
        # TODO: implement with paramiko
        # import paramiko
        # client = paramiko.SSHClient()
        # client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        # client.connect(host, key_filename=self.ssh_key)
        # self._connections[host] = client
        logger.info("SSH connection to %s established (stub).", host)

    def run_command(self, host: str, command: str) -> dict[str, str]:
        """Execute *command* on *host* via SSH.

        Args:
            host: Target host.
            command: Shell command to run.

        Returns:
            Dict with ``'stdout'``, ``'stderr'``, and ``'returncode'`` keys.
        """
        self.connect(host)
        # TODO: implement via paramiko channel
        return {"stdout": "", "stderr": "", "returncode": "0"}

    def disconnect(self, host: str) -> None:
        """Close the SSH connection to *host*."""
        conn = self._connections.pop(host, None)
        if conn is not None:
            conn.close()
        logger.info("Disconnected from %s.", host)

    def disconnect_all(self) -> None:
        """Close all active SSH connections."""
        for host in list(self._connections.keys()):
            self.disconnect(host)
