#!/usr/bin/env python3
"""
Test all 28 browser-engine combinations with 2captcha
7 browsers × 4 search engines = 28 tests
"""

import os
import sys
import time
from src.browser_automation.browser_manager import BrowserManager

# Set API key
os.environ['TWOCAPTCHA_API_KEY'] = 'd0dc6e53acad7efa600b1b8a32a4abe7'

BROWSERS = ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor']
ENGINES = ['google', 'bing', 'duckduckgo', 'yahoo']
QUERY = "What are the health benefits of Mediterranean diet?"

def test_combination(browser, engine):
    """Test single browser-engine combination"""
    print(f"\n{'='*70}")
    print(f"🧪 Testing: {browser.upper()} + {engine.upper()}")
    print(f"Query: {QUERY}")
    print('='*70)
    
    manager = BrowserManager()
    
    try:
        # Launch browser
        print(f"  🚀 Launching {browser}...")
        driver = manager.launch_browser(browser)
        print(f"  ✅ {browser} launched")
        
        # Perform search
        print(f"  🔍 Searching on {engine}...")
        search_success = manager.perform_search(engine, QUERY)
        
        if search_success:
            print(f"  ✅ Search completed")
            
            # Check for CAPTCHA in final page
            page = manager.driver.page_source.lower()
            if 'captcha' in page or 'unusual traffic' in page:
                print(f"  ⚠️ CAPTCHA present (but search completed)")
            else:
                print(f"  ✅ No CAPTCHA")
            
            result = "PASS"
        else:
            print(f"  ❌ Search failed")
            result = "FAIL"
        
        # Close browser
        manager.close_browser()
        print(f"  ✅ Browser closed")
        
        time.sleep(3)  # Brief pause between tests
        return result
        
    except Exception as e:
        print(f"  ❌ ERROR: {str(e)[:100]}")
        try:
            manager.close_browser()
        except:
            pass
        return "ERROR"

def main():
    print("\n" + "="*70)
    print("🚀 TESTING ALL 28 BROWSER-ENGINE COMBINATIONS")
    print("="*70)
    print(f"Query: {QUERY}")
    print(f"2captcha API: {'✅ Configured' if os.environ.get('TWOCAPTCHA_API_KEY') else '❌ Not set'}")
    print("="*70)
    
    results = {}
    total = len(BROWSERS) * len(ENGINES)
    completed = 0
    passed = 0
    
    start_time = time.time()
    
    for browser in BROWSERS:
        for engine in ENGINES:
            completed += 1
            print(f"\n\n📊 Progress: {completed}/{total} ({(completed/total)*100:.1f}%)")
            
            result = test_combination(browser, engine)
            results[f"{browser}_{engine}"] = result
            
            if result == "PASS":
                passed += 1
    
    elapsed = time.time() - start_time
    
    # Summary
    print("\n\n" + "="*70)
    print("📊 FINAL RESULTS")
    print("="*70)
    print(f"Total Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")
    print(f"Success Rate: {(passed/total)*100:.1f}%")
    print(f"Time Elapsed: {elapsed/60:.1f} minutes")
    
    print("\n📋 DETAILED RESULTS:")
    for combo, result in results.items():
        emoji = "✅" if result == "PASS" else "❌"
        print(f"  {emoji} {combo}: {result}")
    
    print("\n" + "="*70)
    if passed == total:
        print("✅ ALL 28 COMBINATIONS PASSED - READY FOR 1,400 TESTS!")
        return 0
    else:
        print(f"⚠️ {total - passed} COMBINATIONS FAILED - Review before 1,400 tests")
        return 1

if __name__ == "__main__":
    sys.exit(main())
