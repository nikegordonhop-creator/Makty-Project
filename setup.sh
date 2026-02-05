#!/bin/bash

# Makty Setup Script
# Automated installation for Makty OSINT Tool

echo "╔═══════════════════════════════════════════╗"
echo "║      Makty OSINT Tool - Setup Script     ║"
echo "╚═══════════════════════════════════════════╝"
echo ""

# Check Python version
echo "[*] Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "[!] Python 3 not found. Installing..."
    sudo apt update
    sudo apt install -y python3 python3-pip
else
    echo "[✓] Python 3 found"
fi

# Check pip
echo "[*] Checking pip..."
if ! command -v pip3 &> /dev/null; then
    echo "[!] pip3 not found. Installing..."
    sudo apt install -y python3-pip
else
    echo "[✓] pip3 found"
fi

# Install dependencies
echo "[*] Installing dependencies..."
pip3 install -r requirements.txt --break-system-packages 2>/dev/null || pip3 install -r requirements.txt

# Make executable
echo "[*] Making makty.py executable..."
chmod +x makty.py

# Create reports directory
echo "[*] Creating reports directory..."
mkdir -p ~/makty_reports

# Test installation
echo "[*] Testing installation..."
python3 -c "import requests, bs4, dns.resolver" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "[✓] All dependencies installed successfully!"
else
    echo "[!] Some dependencies failed to install"
    exit 1
fi

echo ""
echo "╔═══════════════════════════════════════════╗"
echo "║         Installation Complete! 🎉         ║"
echo "╚═══════════════════════════════════════════╝"
echo ""
echo "Run Makty with: python3 makty.py"
echo "Reports saved to: ~/makty_reports/"
echo ""
