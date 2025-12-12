#!/bin/bash
# Script to apply full Black and isort formatting to all Python files
# Requires: black and isort to be installed
# Install with: pip install black isort

set -e

echo "======================================================================"
echo "Python Code Formatting Script"
echo "======================================================================"
echo ""

# Check if black is installed
if ! command -v black &> /dev/null; then
    echo "❌ Error: Black is not installed"
    echo "   Install with: pip install black"
    exit 1
fi

# Check if isort is installed
if ! command -v isort &> /dev/null; then
    echo "❌ Error: isort is not installed"
    echo "   Install with: pip install isort"
    exit 1
fi

echo "✓ Black version: $(black --version)"
echo "✓ isort version: $(isort --version | head -1)"
echo ""

# Get the directory of this script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "Working directory: $SCRIPT_DIR"
echo "Configuration file: $SCRIPT_DIR/pyproject.toml"
echo ""

# Run isort first (import sorting should happen before code formatting)
echo "======================================================================"
echo "Step 1: Sorting imports with isort..."
echo "======================================================================"
echo ""

if isort --settings-path="$SCRIPT_DIR/pyproject.toml" "$SCRIPT_DIR"; then
    echo "✓ isort completed successfully"
else
    echo "❌ isort encountered errors"
    exit 1
fi

echo ""

# Run black
echo "======================================================================"
echo "Step 2: Formatting code with Black..."
echo "======================================================================"
echo ""

if black --config="$SCRIPT_DIR/pyproject.toml" "$SCRIPT_DIR"; then
    echo "✓ Black completed successfully"
else
    echo "❌ Black encountered errors"
    exit 1
fi

echo ""
echo "======================================================================"
echo "✓ Formatting Complete!"
echo "======================================================================"
echo ""
echo "All Python files have been formatted according to Black and isort"
echo "configurations specified in pyproject.toml"
echo ""
