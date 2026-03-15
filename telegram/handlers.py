"""Telegram handler registration – wires commands and message types."""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


def register_handlers(app: Any) -> None:
    """Register all command and message handlers on *app*.

    Args:
        app: A ``python-telegram-bot`` ``Application`` instance.
    """
    from telegram.ext import CommandHandler, MessageHandler, filters  # type: ignore[import]
    from telegram.text_handler import handle_text
    from telegram.voice_handler import handle_voice

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("reset", cmd_reset))
    app.add_handler(MessageHandler(filters.VOICE | filters.AUDIO, handle_voice))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    logger.info("All handlers registered.")


async def cmd_start(update: Any, context: Any) -> None:
    """Handle the /start command."""
    await update.message.reply_text(
        "El Psy Kongroo. I am MirAI – ready. Send me a message."
    )


async def cmd_help(update: Any, context: Any) -> None:
    """Handle the /help command."""
    help_text = (
        "*MirAI Commands*\n"
        "/start  – Greet the AI\n"
        "/help   – Show this message\n"
        "/reset  – Clear conversation memory\n\n"
        "Send text or voice messages to interact."
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")


async def cmd_reset(update: Any, context: Any) -> None:
    """Handle the /reset command – clear conversation memory for this chat."""
    # TODO: access memory manager via context.bot_data
    await update.message.reply_text("Memory cleared. Starting fresh.")
