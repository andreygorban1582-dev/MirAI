"""FastAPI web dashboard – status, logs, and agent control panel."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from config.settings import settings

app = FastAPI(title="MirAI Dashboard", version="0.1.0")

# Mount static files
_static_dir = Path(__file__).resolve().parent / "static"
_static_dir.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=str(_static_dir)), name="static")


# ------------------------------------------------------------------
# Routes
# ------------------------------------------------------------------

@app.get("/")
async def root() -> dict[str, str]:
    """Dashboard root – health check."""
    return {"status": "ok", "message": "MirAI Dashboard is running."}


@app.get("/status")
async def status() -> dict[str, object]:
    """Return high-level system status."""
    return {
        "bot_running": True,
        "voice_enabled": settings.voice_enabled,
        "log_level": settings.log_level,
    }


@app.get("/agents")
async def list_agents() -> dict[str, list[str]]:
    """List all registered agents."""
    agent_names = [
        "HackingAgent",
        "CodingAgent",
        "ResearchAgent",
        "DarkwebAgent",
        "CodespacesAgent",
        "DeepseekAgent",
    ]
    return {"agents": agent_names}


@app.get("/tools")
async def list_tools() -> dict[str, list[str]]:
    """List all registered tools."""
    from agents.tool_registry import ToolRegistry
    return {"tools": ToolRegistry.list_tools()}


def run_dashboard() -> None:
    """Start the dashboard server (blocking)."""
    import uvicorn
    uvicorn.run(
        app,
        host=settings.dashboard_host,
        port=settings.dashboard_port,
    )


if __name__ == "__main__":
    run_dashboard()
