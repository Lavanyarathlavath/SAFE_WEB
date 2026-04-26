#!/usr/bin/env python3
"""
Minimal integration test to verify test_runner works
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.testing.test_runner import TestRunner

def test_single_execution():
    """Test single test execution"""
    runner = TestRunner()
    
    # Create single test config
    test_config = {
        'browser': 'chrome',
        'search_engine': 'google',
        'query': 'weather today',
        'trial': 1,
        'test_type': 'regular',
        'test_id': 'chrome_google_regular_1'
    }
    
    print("🧪 Testing single test execution...")
    result = runner.execute_single_test(test_config)
    
    print(f"Result: {result}")
    return result['success']

if __name__ == "__main__":
    success = test_single_execution()
    print(f"✅ Test {'PASSED' if success else 'FAILED'}")