"""Application settings loaded from environment variables / .env file."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env if present
load_dotenv()


class Settings:
    """Central configuration object."""

    # Telegram
    telegram_bot_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    telegram_allowed_users: list[int] = [
        int(uid)
        for uid in os.getenv("TELEGRAM_ALLOWED_USERS", "").split(",")
        if uid.strip().isdigit()
    ]

    # Directories
    base_dir: Path = Path(__file__).resolve().parent.parent
    data_dir: Path = Path(os.getenv("DATA_DIR", str(base_dir / "data")))
    models_dir: Path = Path(os.getenv("MODELS_DIR", str(data_dir / "models_cache")))

    # Models
    orchestrator_model: str = os.getenv("ORCHESTRATOR_MODEL", "gemma-2b")
    default_7b_model: str = os.getenv("DEFAULT_7B_MODEL", "mistral-7b-instruct")

    # Redis
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")

    # Voice
    voice_enabled: bool = os.getenv("VOICE_ENABLED", "true").lower() == "true"
    csm_model_path: Path = Path(
        os.getenv("CSM_MODEL_PATH", str(data_dir / "models_cache" / "csm-1b"))
    )

    # Web dashboard
    dashboard_host: str = os.getenv("DASHBOARD_HOST", "0.0.0.0")
    dashboard_port: int = int(os.getenv("DASHBOARD_PORT", "8000"))
    dashboard_secret: str = os.getenv("DASHBOARD_SECRET", "change_me")

    # Cluster
    codespaces_ssh_key: str = os.getenv("CODESPACES_SSH_KEY", "~/.ssh/id_rsa")
    codespaces_hosts: list[str] = [
        h.strip()
        for h in os.getenv("CODESPACES_HOSTS", "").split(",")
        if h.strip()
    ]

    # Logging
    log_level: str = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()
