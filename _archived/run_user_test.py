#!/usr/bin/env python3
"""
User Test Runner - Allows users to run tests on their own machine
Usage: python run_user_test.py --browser chrome --engine google --ai true
"""

import argparse
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from run_browser_tests import run_single_test
import json

def main():
    parser = argparse.ArgumentParser(description='Run browser test on your machine')
    parser.add_argument('--browser', required=True, 
                       choices=['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor'],
                       help='Browser to test')
    parser.add_argument('--engine', required=True,
                       choices=['google', 'bing', 'duckduckgo', 'yahoo'],
                       help='Search engine to use')
    parser.add_argument('--ai', required=True,
                       choices=['true', 'false'],
                       help='Enable AI search features')
    parser.add_argument('--query', default='weather today',
                       help='Search query (optional)')
    
    args = parser.parse_args()
    
    # Convert ai string to boolean
    ai_enabled = args.ai.lower() == 'true'
    
    print(f"\n🚀 Starting test on YOUR machine...")
    print(f"   Browser: {args.browser}")
    print(f"   Search Engine: {args.engine}")
    print(f"   AI Mode: {'Enabled' if ai_enabled else 'Disabled'}")
    print(f"   Query: {args.query}\n")
    
    try:
        # Run the test using existing infrastructure
        result = run_single_test(
            browser_name=args.browser,
            search_engine=args.engine,
            ai_enabled=ai_enabled,
            query=args.query,
            trial=1
        )
        
        if result:
            print("\n✅ Test completed successfully!")
            print(f"\n📊 Your Results:")
            print(f"   CPU Usage: {result.get('cpu_mean', 0):.2f}%")
            print(f"   Memory: {result.get('memory_mean_mb', 0):.2f} MB")
            print(f"   Network: {result.get('network_total_bytes', 0)/1024/1024:.2f} MB")
            print(f"   Energy: {result.get('total_energy', 0):.2f} Wh")
            print(f"   Duration: {result.get('duration', 0):.2f} seconds")
            
            # Output JSON for dashboard
            print(f"\n📋 JSON Output:")
            print(json.dumps(result, indent=2))
            
            return 0
        else:
            print("\n❌ Test failed")
            return 1
            
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return 1

if __name__ == '__main__':
    sys.exit(main())
