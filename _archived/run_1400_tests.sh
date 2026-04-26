#!/bin/bash
# Master script to run 1,400 tests with all configurations

echo "🚀 STARTING 1,400 TEST RUN"
echo "========================================"

# Set 2captcha API key
export TWOCAPTCHA_API_KEY="d0dc6e53acad7efa600b1b8a32a4abe7"

# Activate virtual environment
cd ~/Desktop/safe_web_project
source venv/bin/activate

# Verify setup
echo "✅ API Key set"
echo "✅ Virtual environment activated"

# Run tests
echo ""
echo "🧪 Starting test execution..."
echo "Expected: 1,400 tests"
echo "Estimated time: 12-14 hours"
echo "========================================"
echo ""

python3 src/testing/test_runner.py

echo ""
echo "✅ Test run completed!"
