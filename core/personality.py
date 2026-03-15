"""Personality engine – fuses Okabe / Makise / L / Kira into a single voice.

The engine applies a weighted blend of personality traits and speech-style
patterns to model-generated text before it is returned to the user.
"""

from __future__ import annotations

import yaml
from pathlib import Path
from typing import Any


_CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "personalities.yaml"


class PersonalityEngine:
    """Applies the MirAI personality fusion to raw model output."""

    def __init__(self, config_path: Path | None = None) -> None:
        path = config_path or _CONFIG_PATH
        with path.open("r", encoding="utf-8") as fh:
            self._cfg: dict[str, Any] = yaml.safe_load(fh)

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    @property
    def personalities(self) -> dict[str, Any]:
        """Raw personality definitions from the YAML config."""
        return self._cfg.get("personalities", {})

    @property
    def fusion_weights(self) -> dict[str, float]:
        """Blending weights for each personality."""
        return self._cfg.get("fusion", {}).get("weights", {})

    def apply(self, text: str) -> str:
        """Post-process *text* to reflect the fused personality.

        Args:
            text: Raw text produced by the language model.

        Returns:
            Personality-adjusted text.
        """
        # TODO: implement proper style-transfer / prompt injection based on
        #       fusion weights and dominant trait.
        return text

    def get_system_prompt(self) -> str:
        """Build a system-prompt snippet that describes the fused personality."""
        lines = [
            "You are MirAI – a fusion of the following personalities:",
        ]
        for key, weight in self.fusion_weights.items():
            p = self.personalities.get(key, {})
            name = p.get("name", key)
            traits = ", ".join(p.get("traits", []))
            lines.append(f"  • {name} ({weight*100:.0f}%): {traits}")
        lines.append("Blend these traits naturally in all responses.")
        return "\n".join(lines)
