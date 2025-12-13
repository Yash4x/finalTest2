#!/bin/bash

# FastAPI Calculator - Start Script

echo "🧮 Starting FastAPI Calculator Application..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Creating one..."
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
    playwright install chromium
else
    source venv/bin/activate
fi

# Export PYTHONPATH
export PYTHONPATH=src

# Start the application
echo "✅ Virtual environment activated"
echo "🚀 Starting server on http://localhost:8000"
echo ""
echo "Available endpoints:"
echo "  - Web Interface: http://localhost:8000"
echo "  - API Docs: http://localhost:8000/docs"
echo "  - Health Check: http://localhost:8000/health"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

cd src && python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
