#!/bin/bash
# Script to check if Python files are formatted according to Black and isort
# This script does NOT modify files - it only checks them
# Useful for CI/CD pipelines
# Requires: black and isort to be installed

set -e

echo "======================================================================"
echo "Python Code Formatting Check"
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

HAS_ERRORS=0

# Check isort
echo "======================================================================"
echo "Checking import sorting with isort..."
echo "======================================================================"
echo ""

if isort --check-only --settings-path="$SCRIPT_DIR/pyproject.toml" "$SCRIPT_DIR"; then
    echo "✓ All imports are correctly sorted"
else
    echo "❌ Some imports need to be sorted"
    HAS_ERRORS=1
fi

echo ""

# Check black
echo "======================================================================"
echo "Checking code formatting with Black..."
echo "======================================================================"
echo ""

if black --check --config="$SCRIPT_DIR/pyproject.toml" "$SCRIPT_DIR"; then
    echo "✓ All code is correctly formatted"
else
    echo "❌ Some code needs to be formatted"
    HAS_ERRORS=1
fi

echo ""

if [ $HAS_ERRORS -eq 0 ]; then
    echo "======================================================================"
    echo "✓ All Checks Passed!"
    echo "======================================================================"
    echo ""
    echo "All Python files are properly formatted according to Black and isort"
    echo "configurations."
    echo ""
    exit 0
else
    echo "======================================================================"
    echo "❌ Formatting Issues Found"
    echo "======================================================================"
    echo ""
    echo "Some Python files are not properly formatted."
    echo "Run './apply_full_formatting.sh' to fix formatting issues."
    echo ""
    exit 1
fi
