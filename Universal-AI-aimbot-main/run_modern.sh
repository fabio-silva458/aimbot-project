#!/bin/bash

echo "🚀 Starting Modern Universal AI Aimbot..."
echo ""
echo "📋 Controls:"
echo "  • Right Mouse Button: Toggle aimbot"
echo "  • 'q' Key: Quit"
echo ""
echo "⚠️  Make sure to run with appropriate permissions"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Please install Python 3.9+"
    exit 1
fi

# Check if modern_script.py exists
if [ ! -f "modern_script.py" ]; then
    echo "❌ modern_script.py not found. Please run from the correct directory."
    exit 1
fi

# Run the modern aimbot
python3 modern_script.py

