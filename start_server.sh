#!/bin/bash
# Start the Selenium → Playwright Converter Server

echo "=" | awk '{for(i=1;i<=60;i++)printf "="; print ""}'
echo "Selenium → Playwright Converter"
echo "=" | awk '{for(i=1;i<=60;i++)printf "="; print ""}'

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies if needed
if ! python -c "import flask" 2>/dev/null; then
    echo "📥 Installing dependencies..."
    pip install -q flask flask-cors
    echo "✅ Dependencies installed"
fi

# Start server
echo ""
echo "🚀 Starting server..."
echo ""
python server.py
