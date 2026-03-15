"""Credential manager – secure storage and retrieval of secrets.

Credentials are stored encrypted using the system keyring (via the
``keyring`` library) and never written to disk in plaintext.
"""

from __future__ import annotations

import os


_SERVICE_NAME = "mirai"


def store_credential(key: str, value: str) -> None:
    """Save *value* under *key* in the system keyring.

    Args:
        key: Credential identifier (e.g. ``'telegram_token'``).
        value: Secret value to store.
    """
    # TODO: implement with keyring library
    # import keyring
    # keyring.set_password(_SERVICE_NAME, key, value)
    pass


def get_credential(key: str, fallback_env: str | None = None) -> str | None:
    """Retrieve the credential for *key*.

    Falls back to an environment variable if the keyring lookup fails.

    Args:
        key: Credential identifier.
        fallback_env: Name of an environment variable to use as a fallback.

    Returns:
        Credential value or ``None`` if not found.
    """
    # TODO: implement with keyring library
    # import keyring
    # value = keyring.get_password(_SERVICE_NAME, key)
    # if value is not None:
    #     return value
    if fallback_env:
        return os.getenv(fallback_env)
    return None


def delete_credential(key: str) -> None:
    """Remove a stored credential.

    Args:
        key: Credential identifier to delete.
    """
    # TODO: implement with keyring library
    pass
