#!/bin/bash

echo "==================================="
echo "Starting React Frontend"
echo "==================================="

cd frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "node_modules not found. Installing dependencies..."
    npm install
fi

# Start development server
echo ""
echo "Starting React dev server on http://localhost:3000"
echo "Press Ctrl+C to stop"
echo ""

npm run dev
