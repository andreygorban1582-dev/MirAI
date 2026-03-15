"""Orchestrator – routes user requests to the appropriate 7B specialist model.

The 2B Gemma model reads the incoming message, decides which specialist to
invoke, calls it, and merges the result back through the personality layer.
"""

from __future__ import annotations

from typing import Any


class Orchestrator:
    """2B model orchestrator that dispatches tasks to specialist models."""

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}
        self._models: dict[str, Any] = {}

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def route(self, message: str, context: list[dict] | None = None) -> str:
        """Determine which specialist should handle *message* and return its reply.

        Args:
            message: Raw user input.
            context: Optional rolling conversation context.

        Returns:
            Generated response string.
        """
        specialist = self._classify(message)
        model = self._get_model(specialist)
        return model.generate(message, context=context or [])

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _classify(self, message: str) -> str:
        """Use the 2B model to classify the request type.

        Returns one of: 'hacking', 'coding', 'roleplay', 'uncensored'.
        """
        # TODO: replace with actual 2B inference
        return "uncensored"

    def _get_model(self, specialist: str) -> Any:
        """Lazy-load and cache the requested specialist model."""
        if specialist not in self._models:
            from models.loader import ModelLoader
            self._models[specialist] = ModelLoader.load(specialist)
        return self._models[specialist]
