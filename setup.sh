#!/bin/bash

# Setup script for Soccer Player Injury Scraper
# This script will install dependencies and verify the setup

echo "========================================"
echo "Soccer Player Injury Scraper - Setup"
echo "========================================"
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1)
if [ $? -eq 0 ]; then
    echo "✅ $python_version"
else
    echo "❌ Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

# Check if pip is available
echo ""
echo "Checking pip..."
pip3 --version > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✅ pip is available"
else
    echo "❌ pip not found. Please install pip."
    exit 1
fi

# Check if Chrome is installed
echo ""
echo "Checking Google Chrome..."
if [ -d "/Applications/Google Chrome.app" ]; then
    echo "✅ Google Chrome is installed"
else
    echo "⚠️  Google Chrome not found at standard location"
    echo "   Please ensure Chrome is installed for Selenium to work"
fi

# Install dependencies
echo ""
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Error installing dependencies"
    exit 1
fi

# Create output directory
echo ""
echo "Creating output directory..."
mkdir -p output
echo "✅ Output directory created"

echo ""
echo "========================================"
echo "✅ Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Run the scraper: python3 injury_scraper.py"
echo "2. Or try examples: python3 example_usage.py"
echo "3. Read QUICKSTART.md for quick guide"
echo "4. Read README.md for full documentation"
echo ""
echo "Happy scraping! 🚀"
