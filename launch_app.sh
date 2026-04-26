#!/bin/bash

# Launch SAFE-Web Browser Comparison App

echo "🚀 Starting SAFE-Web Browser Comparison App..."
echo ""
echo "📊 Loading data from database..."
echo "🌐 Starting server at http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

cd "$(dirname "$0")"
source venv/bin/activate
python app.py
