#!/bin/bash

echo "🔧 Installing Nova IP Tracker..."

pkg install python -y || sudo apt install python3 -y
pip install --upgrade pip

pip install requests rich

chmod +x iptracker.py

echo "✅ Installation Complete!"
echo "▶ Run using: python iptracker.py"
