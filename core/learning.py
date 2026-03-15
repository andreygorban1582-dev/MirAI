"""Learning engine – persists conversation insights and adapts over time.

After each conversation the engine extracts key facts, preferred patterns,
and user corrections, then stores them so future sessions can benefit.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

from config.settings import settings


class LearningEngine:
    """Extracts and persists learnings from conversations."""

    def __init__(self, storage_dir: Path | None = None) -> None:
        self._dir = storage_dir or settings.data_dir / "learned"
        self._dir.mkdir(parents=True, exist_ok=True)
        self._facts: list[dict[str, Any]] = []
        self._load()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def record(self, user_message: str, assistant_reply: str) -> None:
        """Optionally extract a learnable insight from an exchange.

        Args:
            user_message: The user's input.
            assistant_reply: The assistant's response.
        """
        # TODO: use an LLM to extract structured facts/preferences.
        pass

    def add_fact(self, fact: str, source: str = "user") -> None:
        """Explicitly store a fact for future retrieval.

        Args:
            fact: Free-text fact string.
            source: Where the fact came from (e.g. ``'user'``, ``'inferred'``).
        """
        entry = {"fact": fact, "source": source, "timestamp": time.time()}
        self._facts.append(entry)
        self._save()

    def get_facts(self) -> list[dict[str, Any]]:
        """Return all stored facts."""
        return list(self._facts)

    def clear(self) -> None:
        """Remove all stored facts."""
        self._facts = []
        self._save()

    # ------------------------------------------------------------------
    # Persistence helpers
    # ------------------------------------------------------------------

    def _save(self) -> None:
        path = self._dir / "facts.json"
        with path.open("w", encoding="utf-8") as fh:
            json.dump(self._facts, fh, indent=2, ensure_ascii=False)

    def _load(self) -> None:
        path = self._dir / "facts.json"
        if path.exists():
            with path.open("r", encoding="utf-8") as fh:
                self._facts = json.load(fh)
