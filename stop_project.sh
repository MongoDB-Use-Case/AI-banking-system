#!/bin/bash

echo "Stopping AI Banking Platform..."

pkill -f "ollama serve"
pkill -f "uvicorn"
pkill -f "vite"
pkill -f "npm"

echo "All services stopped."
