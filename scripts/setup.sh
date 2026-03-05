#!/usr/bin/env bash
set -euo pipefail

echo "=== FlowCI Setup ==="

# Backend
echo "[1/3] Setting up Python backend..."
python -m pip install -r requirements.txt

# Frontend
echo "[2/3] Setting up React frontend..."
cd frontend && npm install && cd ..

# Database
echo "[3/3] Database will be auto-created on first run (SQLite dev mode)"

echo ""
echo "Setup complete! Run the app:"
echo "  Backend:  uvicorn backend.main:app --reload"
echo "  Frontend: cd frontend && npm run dev"
echo "  Docker:   docker compose up --build"
