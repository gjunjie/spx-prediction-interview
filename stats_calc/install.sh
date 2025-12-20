#!/bin/bash

# SPX Prediction Interview Project - Installation Script
# This script sets up the project environment and installs dependencies

set -e  # Exit on any error

echo "🚀 SPX Prediction Interview Project - Installation Script"
echo "=================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "✓ Python $PYTHON_VERSION detected"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3 first."
    exit 1
fi

echo "✓ pip3 detected"

# Create virtual environment (optional)
read -p "Do you want to create a virtual environment? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✓ Virtual environment created and activated"
    echo "  To activate in the future, run: source venv/bin/activate"
fi

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip3 install --upgrade pip

# Install requirements
echo "📥 Installing project dependencies..."
pip3 install -r requirements.txt

# Install the project in development mode
echo "🔧 Installing project in development mode..."
pip3 install -e .

echo ""
echo "✅ Installation completed successfully!"
echo ""
echo "Next steps:"
echo "1. Test the setup: python test_setup.py"
echo "2. Run examples: python example_usage.py"
echo "3. Run the main project: python main.py"
echo ""
echo "For more information, see README.md"
echo ""

# Test if everything works
echo "🧪 Running quick test..."
if python3 -c "import pandas, numpy, tqdm; print('✓ All packages imported successfully')" 2>/dev/null; then
    echo "✅ Quick test passed!"
else
    echo "❌ Quick test failed. Please check the installation."
    exit 1
fi

echo ""
echo "🎉 Setup complete! The project is ready to use."
