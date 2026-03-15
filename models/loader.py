"""Dynamic model loader – instantiates the correct specialist on demand."""

from __future__ import annotations

from typing import Any

import yaml
from pathlib import Path


_MODELS_CONFIG = Path(__file__).resolve().parent.parent / "config" / "models.yaml"

_SPECIALIST_MAP: dict[str, str] = {
    "hacking": "models.hacking_7b.HackingModel",
    "coding": "models.coding_7b.CodingModel",
    "roleplay": "models.roleplay_7b.RoleplayModel",
    "uncensored": "models.uncensored_7b.UncensoredModel",
    "orchestrator": "models.orchestrator_2b.OrchestratorModel",
}


def _import_class(dotted_path: str) -> type:
    module_path, _, class_name = dotted_path.rpartition(".")
    import importlib
    module = importlib.import_module(module_path)
    return getattr(module, class_name)


class ModelLoader:
    """Factory that loads and caches specialist model instances."""

    _cache: dict[str, Any] = {}

    @classmethod
    def load(cls, specialist: str) -> Any:
        """Return (possibly cached) instance of the requested specialist.

        Args:
            specialist: One of ``'hacking'``, ``'coding'``, ``'roleplay'``,
                ``'uncensored'``, ``'orchestrator'``.

        Returns:
            An instantiated model wrapper.

        Raises:
            ValueError: If *specialist* is not recognised.
        """
        if specialist in cls._cache:
            return cls._cache[specialist]

        if specialist not in _SPECIALIST_MAP:
            raise ValueError(f"Unknown specialist '{specialist}'. "
                             f"Valid options: {list(_SPECIALIST_MAP)}")

        with _MODELS_CONFIG.open("r", encoding="utf-8") as fh:
            cfg = yaml.safe_load(fh)

        model_cfg = cfg.get("specialists", {}).get(f"{specialist}_7b", {})
        klass = _import_class(_SPECIALIST_MAP[specialist])
        instance = klass(model_cfg)
        cls._cache[specialist] = instance
        return instance

    @classmethod
    def unload(cls, specialist: str) -> None:
        """Remove a cached model to free memory."""
        cls._cache.pop(specialist, None)
