"""Text message handler – routes plain text through the orchestrator."""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


async def handle_text(update: Any, context: Any) -> None:
    """Process an incoming text message.

    1. Retrieve (or create) the conversation memory for this chat.
    2. Add the user message to memory.
    3. Route through the orchestrator.
    4. Add the assistant reply to memory.
    5. Reply to the user.

    Args:
        update: ``python-telegram-bot`` Update object.
        context: ``python-telegram-bot`` CallbackContext object.
    """
    message = update.message
    user_text = message.text or ""
    chat_id = message.chat_id

    try:
        # Retrieve or create per-chat memory
        if "memory" not in context.chat_data:
            from core.memory import MemoryManager
            context.chat_data["memory"] = MemoryManager()
        memory: Any = context.chat_data["memory"]

        # Build context and route
        memory.add("user", user_text)
        conv_context = memory.get_context()

        from core.orchestrator import Orchestrator
        orch = Orchestrator()
        reply = orch.route(user_text, context=conv_context)

        memory.add("assistant", reply)

        await message.reply_text(reply)

    except Exception as exc:
        logger.exception("Error handling text message (chat_id=%s): %s", chat_id, exc)
        await message.reply_text("❌ An error occurred. Please try again.")
