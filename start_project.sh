#!/bin/bash

echo "=========================================="
echo "Starting AI Banking Platform..."
echo "=========================================="

cd "$(dirname "$0")"

echo ""
echo "Starting Ollama..."

nohup ollama serve > logs/ollama.log 2>&1 &
sleep 5

echo ""
echo "Starting Backend..."

source venv/bin/activate
nohup uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload > logs/backend.log 2>&1 &

sleep 3

echo ""
echo "Starting Frontend..."

cd frontend
nohup npm run dev > ../logs/frontend.log 2>&1 &
cd ..

echo ""
echo "=========================================="
echo "Backend  : http://<SERVER-IP>:8000/docs"
echo "Frontend : http://<SERVER-IP>:5173"
echo "=========================================="

echo "AI Banking Platform started successfully."
