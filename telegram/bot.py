"""Main Telegram bot – wires together handlers and starts polling."""

from __future__ import annotations

import logging

from config.settings import settings

logger = logging.getLogger(__name__)


class MirAIBot:
    """Telegram bot wrapper for MirAI."""

    def __init__(self) -> None:
        self._app: object | None = None

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def build(self) -> None:
        """Build the Application and register all handlers."""
        from telegram.ext import Application  # type: ignore[import]
        from telegram.handlers import register_handlers

        self._app = (
            Application.builder()
            .token(settings.telegram_bot_token)
            .build()
        )
        register_handlers(self._app)
        logger.info("Telegram bot built – handlers registered.")

    def run(self) -> None:
        """Build (if not already) and start polling for updates."""
        if self._app is None:
            self.build()
        logger.info("Starting Telegram bot polling…")
        self._app.run_polling()  # type: ignore[union-attr]


def main() -> None:
    """Entry-point: start the bot."""
    logging.basicConfig(level=settings.log_level)
    bot = MirAIBot()
    bot.run()


if __name__ == "__main__":
    main()
