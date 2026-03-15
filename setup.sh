#!/usr/bin/env bash
# MirAI setup script for Linux / macOS

set -e

echo "[MirAI] Creating Python virtual environment..."
python3 -m venv .venv
source .venv/bin/activate

echo "[MirAI] Upgrading pip..."
pip install --upgrade pip

echo "[MirAI] Installing dependencies..."
pip install -r requirements.txt

echo "[MirAI] Installing Playwright browsers..."
playwright install chromium

echo "[MirAI] Creating data directories..."
mkdir -p data/conversations data/learned data/models_cache data/agent_outputs

echo "[MirAI] Copying .env.example -> .env (if not present)..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "[MirAI] Please edit .env and fill in your credentials."
fi

echo "[MirAI] Setup complete. Activate the environment with: source .venv/bin/activate"
