#!/bin/bash

# Intelligence Suite - Quick Demo Runner

echo "=========================================="
echo "  Intelligence Suite - Quick Demo"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import fastapi" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

echo ""
echo "Choose a demo:"
echo "  1) Comprehensive Demo (recommended)"
echo "  2) Interactive Mode"
echo "  3) DataDog Examples"
echo "  4) Postman Examples"
echo "  5) Repository Analysis"
echo ""
read -p "Enter choice (1-5): " choice

case $choice in
    1)
        echo ""
        echo "🚀 Running comprehensive demo..."
        python examples/intelligence_suite_demo.py
        ;;
    2)
        echo ""
        echo "🤖 Starting interactive mode..."
        python main.py --interactive
        ;;
    3)
        echo ""
        echo "📊 Running DataDog examples..."
        python examples/query_datadog.py
        ;;
    4)
        echo ""
        echo "🧪 Running Postman examples..."
        python examples/test_postman_api.py
        ;;
    5)
        echo ""
        echo "📁 Running repository analysis..."
        python examples/map_repository.py
        ;;
    *)
        echo "❌ Invalid choice!"
        exit 1
        ;;
esac

echo ""
echo "✅ Demo completed!"
