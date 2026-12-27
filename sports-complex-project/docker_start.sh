#!/usr/bin/env bash
set -e

echo "======================================================================"
echo "   SPORTS COMPLEX MANAGEMENT SYSTEM - DOCKER RUNNER"
echo "======================================================================"

if ! docker info > /dev/null 2>&1; then
    echo "[ERROR] Docker is not running. Please start Docker and retry."
    exit 1
fi

echo "[*] Building and starting Docker containers..."
docker compose up --build -d

echo ""
echo "======================================================================"
echo "  [SUCCESS] System is live and portable in Docker containers!"
echo "======================================================================"
echo "  Frontend (Web App)     : http://localhost:5173"
echo "  Backend (REST API)     : http://localhost:8000/api/"
echo "  Django Administration  : http://localhost:8000/admin/"
echo "  SQL Database Visualizer: http://localhost:8080"
echo "======================================================================"
