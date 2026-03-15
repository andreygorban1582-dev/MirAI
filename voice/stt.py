"""Speech-to-Text engine.

Transcribes audio input (from microphone or file) using OpenAI Whisper or
a compatible alternative.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np


class SpeechToText:
    """Whisper-based speech recognition wrapper."""

    DEFAULT_MODEL = "base"

    def __init__(self, model_size: str = DEFAULT_MODEL, device: str = "cpu") -> None:
        self.model_size = model_size
        self.device = device
        self._model: Any = None

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def load(self) -> None:
        """Load the Whisper model."""
        # TODO: implement Whisper loading
        # import whisper
        # self._model = whisper.load_model(self.model_size, device=self.device)
        pass

    def transcribe_file(self, audio_path: Path | str) -> str:
        """Transcribe an audio file.

        Args:
            audio_path: Path to a WAV / MP3 / OGG file.

        Returns:
            Transcribed text string.
        """
        if self._model is None:
            self.load()
        # TODO: implement actual transcription
        # result = self._model.transcribe(str(audio_path))
        # return result["text"]
        return ""

    def transcribe_array(self, audio: np.ndarray, sample_rate: int = 16_000) -> str:
        """Transcribe a raw audio numpy array.

        Args:
            audio: Float32 audio samples.
            sample_rate: Sampling rate of *audio*.

        Returns:
            Transcribed text string.
        """
        if self._model is None:
            self.load()
        # TODO: implement actual transcription
        return ""

    def unload(self) -> None:
        """Release model resources."""
        self._model = None
