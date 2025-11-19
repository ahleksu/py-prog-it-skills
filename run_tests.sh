#!/usr/bin/env bash

# IT Skills Olympics 2025 - Python Programming Test Runner
# Runs all pytest tests with clean output

echo "Running IT Skills Olympics 2025 - Python Programming Tests"
echo "=========================================================="
echo ""

pytest -q --disable-warnings --maxfail=1

echo ""
echo "=========================================================="
echo "Test run complete!"
