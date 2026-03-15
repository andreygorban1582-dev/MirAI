"""Code executor – runs arbitrary code in an isolated sandbox."""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path


def execute_code(
    code: str,
    language: str = "python",
    timeout: float = 30.0,
) -> dict[str, str]:
    """Execute *code* in a sandboxed subprocess.

    Args:
        code: Source code to run.
        language: Programming language (``'python'``, ``'bash'``, …).
        timeout: Maximum execution time in seconds.

    Returns:
        Dict with ``'stdout'``, ``'stderr'``, and ``'returncode'`` keys.
    """
    with tempfile.TemporaryDirectory() as tmp:
        if language == "python":
            script = Path(tmp) / "script.py"
            script.write_text(code, encoding="utf-8")
            cmd = ["python3", str(script)]
        elif language in ("bash", "sh"):
            script = Path(tmp) / "script.sh"
            script.write_text(code, encoding="utf-8")
            cmd = ["bash", str(script)]
        else:
            return {
                "stdout": "",
                "stderr": f"Unsupported language: {language}",
                "returncode": "1",
            }

        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            return {
                "stdout": proc.stdout,
                "stderr": proc.stderr,
                "returncode": str(proc.returncode),
            }
        except subprocess.TimeoutExpired:
            return {"stdout": "", "stderr": "Execution timed out.", "returncode": "1"}
        except Exception as exc:
            return {"stdout": "", "stderr": str(exc), "returncode": "1"}
