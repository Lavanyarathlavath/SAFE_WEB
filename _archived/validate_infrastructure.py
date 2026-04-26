#!/usr/bin/env python3
"""
Enterprise-Grade Infrastructure Validation
Tests all browsers and search engines with realistic queries before 1,400 test run
"""

import sys
import time
from src.browser_automation.browser_manager import BrowserManager
from src.database.db_manager import DatabaseManager
import sqlite3

# Realistic user queries
REALISTIC_QUERIES = [
    "What are the health benefits of Mediterranean diet?",
    "How does climate change affect ocean temperatures?",
    "Explain quantum computing in simple terms"
]

BROWSERS = ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor']
SEARCH_ENGINES = ['google', 'bing', 'duckduckgo', 'yahoo']

def validate_browser_engine_combo(browser, engine, query):
    """Test single browser-engine combination"""
    print(f"\n{'='*60}")
    print(f"Testing: {browser.upper()} + {engine.upper()}")
    print(f"Query: {query}")
    print('='*60)
    
    manager = BrowserManager()
    
    try:
        # Launch browser
        print(f"  🚀 Launching {browser}...")
        driver = manager.launch_browser(browser)
        print(f"  ✅ {browser} launched")
        
        # Navigate to search engine
        print(f"  🌐 Navigating to {engine}...")
        nav_success = manager.navigate_to_url(f'https://www.{engine}.com')
        if not nav_success:
            print(f"  ❌ Navigation failed")
            return False
        print(f"  ✅ Navigation successful")
        
        # Perform search
        print(f"  🔍 Searching: {query[:50]}...")
        search_success = manager.perform_search(engine, query)
        if not search_success:
            print(f"  ❌ Search failed")
            return False
        print(f"  ✅ Search completed")
        
        # Check for CAPTCHA
        page_source = manager.driver.page_source.lower()
        if 'captcha' in page_source or 'unusual traffic' in page_source:
            print(f"  ⚠️ CAPTCHA detected")
            return False
        print(f"  ✅ No CAPTCHA")
        
        # Check AI detection (for Google/Bing)
        if engine in ['google', 'bing']:
            ai_detected = 'ai overview' in page_source or 'copilot' in page_source
            if ai_detected:
                print(f"  🤖 AI features detected")
            else:
                print(f"  📄 Regular results (no AI)")
        
        # Close browser
        manager.close_browser()
        print(f"  ✅ {browser} closed cleanly")
        
        time.sleep(2)  # Brief pause between tests
        return True
        
    except Exception as e:
        print(f"  ❌ ERROR: {str(e)[:100]}")
        try:
            manager.close_browser()
        except:
            pass
        return False

def main():
    print("\n" + "="*60)
    print("ENTERPRISE-GRADE INFRASTRUCTURE VALIDATION")
    print("="*60)
    
    results = {}
    total_tests = 0
    passed_tests = 0
    
    # Test each browser with one query
    print("\n\n📋 PHASE 1: BROWSER VALIDATION")
    print("Testing all 7 browsers with realistic query\n")
    
    query = REALISTIC_QUERIES[0]
    for browser in BROWSERS:
        total_tests += 1
        success = validate_browser_engine_combo(browser, 'google', query)
        results[f"{browser}_google"] = success
        if success:
            passed_tests += 1
    
    # Test each search engine with Chrome
    print("\n\n📋 PHASE 2: SEARCH ENGINE VALIDATION")
    print("Testing all 4 search engines with Chrome\n")
    
    query = REALISTIC_QUERIES[1]
    for engine in SEARCH_ENGINES:
        if engine == 'google':
            continue  # Already tested
        total_tests += 1
        success = validate_browser_engine_combo('chrome', engine, query)
        results[f"chrome_{engine}"] = success
        if success:
            passed_tests += 1
    
    # Test AI detection
    print("\n\n📋 PHASE 3: AI DETECTION VALIDATION")
    print("Testing AI feature detection\n")
    
    query = REALISTIC_QUERIES[2]
    for engine in ['google', 'bing']:
        total_tests += 1
        success = validate_browser_engine_combo('firefox', engine, query)
        results[f"firefox_{engine}_ai"] = success
        if success:
            passed_tests += 1
    
    # Summary
    print("\n\n" + "="*60)
    print("VALIDATION SUMMARY")
    print("="*60)
    
    print(f"\nTotal Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")
    print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
    
    print("\n📊 DETAILED RESULTS:")
    for combo, success in results.items():
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"  {status} - {combo}")
    
    # Check database
    print("\n\n📋 DATABASE VALIDATION")
    try:
        conn = sqlite3.connect('results/database/safe_web.db')
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM test_runs")
        count = cursor.fetchone()[0]
        print(f"  ✅ Database accessible")
        print(f"  📊 Current test count: {count}")
        conn.close()
    except Exception as e:
        print(f"  ❌ Database error: {e}")
    
    # Final verdict
    print("\n" + "="*60)
    if passed_tests == total_tests:
        print("✅ ALL TESTS PASSED - READY FOR 1,400 TEST RUN")
        print("="*60)
        return 0
    else:
        print("❌ SOME TESTS FAILED - DO NOT RUN 1,400 TESTS")
        print("="*60)
        return 1

if __name__ == "__main__":
    sys.exit(main())
