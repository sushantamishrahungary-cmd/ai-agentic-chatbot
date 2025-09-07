#!/bin/bash

# Name of the virtual environment directory
VENV_DIR="venv"

echo "🔧 Creating virtual environment in ./$VENV_DIR ..."
python3 -m venv $VENV_DIR || { echo "❌ Failed to create virtual environment"; exit 1; }

echo "✅ Virtual environment created."

echo "🔄 To activate it, run:"
echo "   source $VENV_DIR/bin/activate"
source "$VENV_DIR/bin/activate"