"""Voice cloning utilities.

Extracts a speaker embedding from a reference audio clip and uses it to
condition the CSM-1B model so that synthesised speech matches the target voice.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np


class VoiceCloner:
    """Clone a target voice from a short reference recording."""

    def __init__(self, csm_engine: Any | None = None) -> None:
        self._csm = csm_engine

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def clone_from_file(
        self,
        reference_audio: Path | str,
        reference_text: str,
    ) -> Any:
        """Create a voice context from *reference_audio*.

        Args:
            reference_audio: Path to the reference WAV / MP3 clip.
            reference_text: The transcript of the reference audio
                            (required by CSM for conditioning).

        Returns:
            A CSM ``Segment`` object that can be passed to ``CSMEngine.synthesise``.
        """
        # TODO: load reference audio, resample to 24 kHz, build CSM Segment
        # import torchaudio, torch
        # from csm import Segment
        # waveform, sr = torchaudio.load(str(reference_audio))
        # if sr != 24000:
        #     waveform = torchaudio.functional.resample(waveform, sr, 24000)
        # return Segment(text=reference_text, speaker=0, audio=waveform.squeeze(0))
        return None

    def synthesise_with_voice(
        self,
        text: str,
        voice_context: Any,
        speaker_id: int = 0,
    ) -> np.ndarray:
        """Synthesise *text* using the cloned voice context.

        Args:
            text: Text to speak.
            voice_context: CSM Segment returned by :meth:`clone_from_file`.
            speaker_id: Speaker identity index.

        Returns:
            Float32 numpy array of synthesised audio at 24 kHz.
        """
        if self._csm is None:
            from voice.csm_engine import CSMEngine
            self._csm = CSMEngine()
            self._csm.load()
        context = [voice_context] if voice_context is not None else []
        return self._csm.synthesise(text, speaker_id=speaker_id, context=context)
