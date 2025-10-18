#!/bin/bash
# Simple startup script for the Interactive Bedtime Story Builder

echo "🌙 Interactive Bedtime Story Builder"
echo "===================================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  No .env file found!"
    echo "Please create a .env file with your OpenAI API key:"
    echo "  OPENAI_API_KEY=your-key-here"
    echo ""
    exit 1
fi

# Change to script directory
cd "$(dirname "$0")"

echo "📁 Project directory: $(pwd)"
echo "🚀 Starting Streamlit app..."
echo ""

# Run streamlit
streamlit run src/app.py

