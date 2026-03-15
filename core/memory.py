"""Memory manager – rolling context window with automatic summarisation.

Keeps the last N message pairs in full and summarises older turns so that
the conversation history fits inside the model's context window.
"""

from __future__ import annotations

from collections import deque
from typing import Any


class MemoryManager:
    """Manages conversation history with rolling summarisation."""

    def __init__(self, max_turns: int = 20, summary_threshold: int = 40) -> None:
        self.max_turns = max_turns
        self.summary_threshold = summary_threshold
        self._history: deque[dict[str, str]] = deque(maxlen=max_turns)
        self._summary: str = ""

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def add(self, role: str, content: str) -> None:
        """Append a new message to the history.

        Args:
            role: Either ``'user'`` or ``'assistant'``.
            content: Message text.
        """
        self._history.append({"role": role, "content": content})
        if len(self._history) >= self.summary_threshold:
            self._summarise()

    def get_context(self) -> list[dict[str, str]]:
        """Return the current context window (summary + recent messages)."""
        context: list[dict[str, str]] = []
        if self._summary:
            context.append({"role": "system", "content": f"[Summary of earlier conversation]: {self._summary}"})
        context.extend(list(self._history))
        return context

    def clear(self) -> None:
        """Wipe all history and summary."""
        self._history.clear()
        self._summary = ""

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _summarise(self) -> None:
        """Compress the oldest half of the history into a summary string.

        TODO: replace with actual model-based summarisation.
        """
        half = len(self._history) // 2
        to_summarise = [self._history.popleft() for _ in range(half)]
        new_summary_parts = [f"{m['role']}: {m['content']}" for m in to_summarise]
        combined = " | ".join(new_summary_parts)
        self._summary = (self._summary + " " + combined).strip()

    def load(self, data: dict[str, Any]) -> None:
        """Restore state from a serialised dict (e.g. loaded from disk)."""
        self._summary = data.get("summary", "")
        self._history = deque(data.get("history", []), maxlen=self.max_turns)

    def dump(self) -> dict[str, Any]:
        """Serialise the current state to a plain dict."""
        return {"summary": self._summary, "history": list(self._history)}
