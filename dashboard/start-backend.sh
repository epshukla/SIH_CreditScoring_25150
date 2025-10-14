#!/bin/bash

echo "==================================="
echo "Starting Flask Backend"
echo "==================================="

cd backend

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Creating..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Check if requirements are installed
if ! python -c "import flask" 2>/dev/null; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Start Flask server
echo ""
echo "Starting Flask server on http://localhost:5010"
echo "Press Ctrl+C to stop"
echo ""

python run.py
