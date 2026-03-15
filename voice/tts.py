"""Text-to-Speech engine.

Wraps the CSM-1B engine (primary) with a fallback to a lighter TTS backend
(e.g. Coqui TTS) when the CSM model is unavailable.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np


class TextToSpeech:
    """High-level TTS interface for MirAI."""

    SAMPLE_RATE = 24_000

    def __init__(self, backend: str = "csm", device: str = "cpu") -> None:
        self.backend = backend
        self.device = device
        self._engine: Any = None

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def load(self) -> None:
        """Initialise the selected TTS backend."""
        if self.backend == "csm":
            from voice.csm_engine import CSMEngine
            self._engine = CSMEngine(device=self.device)
            self._engine.load()
        else:
            # TODO: initialise fallback TTS (e.g. Coqui TTS)
            pass

    def speak(self, text: str, speaker_id: int = 0) -> np.ndarray:
        """Synthesise speech for *text*.

        Args:
            text: Input text.
            speaker_id: Speaker identity index (for CSM backend).

        Returns:
            Float32 numpy array of audio samples.
        """
        if self._engine is None:
            self.load()
        if self.backend == "csm":
            return self._engine.synthesise(text, speaker_id=speaker_id)
        # TODO: fallback synthesis
        return np.zeros(self.SAMPLE_RATE, dtype=np.float32)

    def save(self, audio: np.ndarray, path: Path | str) -> None:
        """Write *audio* samples to a WAV file.

        Args:
            audio: Float32 audio array at ``SAMPLE_RATE``.
            path: Destination file path.
        """
        import soundfile as sf
        sf.write(str(path), audio, self.SAMPLE_RATE)

    def unload(self) -> None:
        """Release engine resources."""
        if self._engine is not None:
            self._engine.unload()
            self._engine = None
