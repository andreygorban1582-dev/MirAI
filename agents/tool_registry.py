"""Tool registry – central catalogue of all agent tools.

Register tools here so that any agent can discover and invoke them by name.
"""

from __future__ import annotations

import logging
from typing import Any, Callable

logger = logging.getLogger(__name__)

# Registry storage: tool_name -> callable
_REGISTRY: dict[str, Callable[..., Any]] = {}


class ToolRegistry:
    """Static registry for agent tools."""

    @classmethod
    def register(cls, name: str, fn: Callable[..., Any]) -> None:
        """Register a callable under *name*.

        Args:
            name: Unique tool identifier (e.g. ``'internet_search'``).
            fn: Callable implementing the tool.
        """
        if name in _REGISTRY:
            logger.warning("Tool '%s' is already registered – overwriting.", name)
        _REGISTRY[name] = fn
        logger.debug("Tool registered: %s", name)

    @classmethod
    def get(cls, name: str) -> Callable[..., Any] | None:
        """Return the callable for *name*, or ``None`` if not found."""
        return _REGISTRY.get(name)

    @classmethod
    def list_tools(cls) -> list[str]:
        """Return sorted list of registered tool names."""
        return sorted(_REGISTRY.keys())

    @classmethod
    def call(cls, name: str, **kwargs: Any) -> Any:
        """Invoke tool *name* with *kwargs*.

        Raises:
            ValueError: If *name* is not registered.
        """
        fn = cls.get(name)
        if fn is None:
            raise ValueError(f"Tool '{name}' is not registered. "
                             f"Available: {cls.list_tools()}")
        return fn(**kwargs)


def _register_default_tools() -> None:
    """Register all built-in tools at import time."""
    from tools.internet_search import search
    from tools.code_executor import execute_code
    from tools.file_system import read_file, write_file
    from tools.network_scanner import scan_ports
    from tools.recon_tools import whois_lookup, dns_lookup

    ToolRegistry.register("internet_search", search)
    ToolRegistry.register("execute_code", execute_code)
    ToolRegistry.register("read_file", read_file)
    ToolRegistry.register("write_file", write_file)
    ToolRegistry.register("scan_ports", scan_ports)
    ToolRegistry.register("whois_lookup", whois_lookup)
    ToolRegistry.register("dns_lookup", dns_lookup)


_register_default_tools()
