"""File system helpers – safe read / write wrappers for agent use."""

from __future__ import annotations

from pathlib import Path


def read_file(path: str | Path, encoding: str = "utf-8") -> str:
    """Read and return the contents of a file.

    Args:
        path: File path to read.
        encoding: Text encoding (default ``'utf-8'``).

    Returns:
        File contents as a string.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    return Path(path).read_text(encoding=encoding)


def write_file(path: str | Path, content: str, encoding: str = "utf-8") -> None:
    """Write *content* to a file, creating parent directories as needed.

    Args:
        path: Destination file path.
        content: Text to write.
        encoding: Text encoding (default ``'utf-8'``).
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding=encoding)


def list_directory(path: str | Path) -> list[str]:
    """Return a sorted list of filenames in *path*.

    Args:
        path: Directory to list.

    Returns:
        Sorted list of file / sub-directory names.
    """
    return sorted(p.name for p in Path(path).iterdir())
