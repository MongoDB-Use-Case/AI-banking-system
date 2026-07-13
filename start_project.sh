#!/bin/bash
 
echo "=========================================="
echo "Starting AI Banking Platform..."
echo "=========================================="
 
# Go to project root
cd "$(dirname "$0")"
 
echo ""
echo "Starting Ollama..."
 
gnome-terminal --title="Ollama" -- bash -c "
ollama serve
exec bash
"
 
sleep 5
 
echo ""
echo "Starting Backend..."
 
gnome-terminal --title="Backend" -- bash -c "
cd \"$(pwd)\"
source venv/bin/activate
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
exec bash
"
 
sleep 3
 
echo ""
echo "Starting Frontend..."
 
gnome-terminal --title="Frontend" -- bash -c "
cd \"$(pwd)/frontend\"
npm install
npm run dev
exec bash
"
 
echo ""
echo "=========================================="
echo "Backend  : http://127.0.0.1:8000/docs"
echo "Frontend : http://localhost:5173"
echo "=========================================="
 
read -p "Press Enter to exit..."
