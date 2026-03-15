"""Network scanner – wraps common port/service scanning operations."""

from __future__ import annotations

import socket


def scan_ports(
    host: str,
    ports: list[int] | None = None,
    timeout: float = 1.0,
) -> dict[int, bool]:
    """Probe TCP ports on *host* and report which are open.

    Args:
        host: Target hostname or IP address.
        ports: List of port numbers to scan. Defaults to common ports.
        timeout: Connection timeout per port in seconds.

    Returns:
        Dict mapping port number to ``True`` (open) / ``False`` (closed).
    """
    if ports is None:
        ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 8080, 8443]

    results: dict[int, bool] = {}
    for port in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            try:
                s.connect((host, port))
                results[port] = True
            except (socket.timeout, ConnectionRefusedError, OSError):
                results[port] = False
    return results
