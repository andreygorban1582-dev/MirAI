"""Voice message handler – transcribes audio and routes through the orchestrator."""

from __future__ import annotations

import logging
import tempfile
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


async def handle_voice(update: Any, context: Any) -> None:
    """Process an incoming voice or audio message.

    1. Download the audio file from Telegram.
    2. Transcribe it with the STT engine.
    3. Route the transcript through the orchestrator.
    4. (Optionally) synthesise a voice reply with TTS.
    5. Reply to the user.

    Args:
        update: ``python-telegram-bot`` Update object.
        context: ``python-telegram-bot`` CallbackContext object.
    """
    message = update.message
    await message.reply_text("🎙️ Processing your voice message…")

    try:
        voice_file = await (message.voice or message.audio).get_file()
        with tempfile.TemporaryDirectory() as tmp_dir:
            audio_path = Path(tmp_dir) / "input.ogg"
            await voice_file.download_to_drive(str(audio_path))

            # Transcribe
            from voice.stt import SpeechToText
            stt = SpeechToText()
            transcript = stt.transcribe_file(audio_path)

            if not transcript.strip():
                await message.reply_text("⚠️ Could not transcribe the audio.")
                return

            # Route through orchestrator
            from core.orchestrator import Orchestrator
            orch = Orchestrator()
            reply = orch.route(transcript)

            await message.reply_text(reply)

    except Exception as exc:
        logger.exception("Error handling voice message: %s", exc)
        await message.reply_text("❌ An error occurred while processing your voice message.")
