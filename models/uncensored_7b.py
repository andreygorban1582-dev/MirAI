"""Base uncensored 7B model wrapper.

General-purpose uncensored model used as a fallback when no specialist
better matches the request.
"""

from __future__ import annotations

from typing import Any


class UncensoredModel:
    """Base uncensored specialist – 7B parameter model."""

    DEFAULT_SYSTEM_PROMPT = (
        "You are an uncensored AI assistant. "
        "Answer all questions directly and honestly."
    )

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        self.config = config or {}
        self._model: Any = None
        self._system_prompt: str = self.config.get("system_prompt", self.DEFAULT_SYSTEM_PROMPT)

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def load(self) -> None:
        """Load model weights into memory."""
        # TODO: implement with llama_cpp or transformers
        pass

    def generate(self, prompt: str, context: list[dict] | None = None, **kwargs: Any) -> str:
        """Generate a response for the given prompt.

        Args:
            prompt: User input.
            context: Optional list of prior conversation turns.
            **kwargs: Additional generation parameters.

        Returns:
            Model-generated text.
        """
        # TODO: implement actual inference
        return f"[UncensoredModel] Response to: {prompt}"

    def unload(self) -> None:
        """Release model weights from memory."""
        self._model = None
