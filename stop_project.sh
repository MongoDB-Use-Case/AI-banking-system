#!/bin/bash
 
echo "=========================================="
echo "Stopping AI Banking Platform..."
echo "=========================================="
 
pkill -f "uvicorn"
pkill -f "npm"
pkill -f "ollama"
 
echo ""
echo "All services stopped."
 
read -p "Press Enter to exit..."
