# MirAI setup script for Windows (PowerShell)

$ErrorActionPreference = "Stop"

Write-Host "[MirAI] Creating Python virtual environment..."
python -m venv .venv
.\.venv\Scripts\Activate.ps1

Write-Host "[MirAI] Upgrading pip..."
pip install --upgrade pip

Write-Host "[MirAI] Installing dependencies..."
pip install -r requirements.txt

Write-Host "[MirAI] Installing Playwright browsers..."
playwright install chromium

Write-Host "[MirAI] Creating data directories..."
New-Item -ItemType Directory -Force -Path data/conversations, data/learned, data/models_cache, data/agent_outputs | Out-Null

Write-Host "[MirAI] Copying .env.example -> .env (if not present)..."
if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "[MirAI] Please edit .env and fill in your credentials."
}

Write-Host "[MirAI] Setup complete. Activate the environment with: .\.venv\Scripts\Activate.ps1"
