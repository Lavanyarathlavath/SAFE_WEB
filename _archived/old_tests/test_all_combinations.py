"""Test all browser-search engine combinations"""
import logging
import time
from src.browser_automation.browser_manager import BrowserManager

logging.basicConfig(level=logging.INFO, format='%(message)s')

browsers = ["chrome", "firefox"]
search_engines = ["google", "bing", "duckduckgo", "yahoo"]
test_query = "climate change"

print("=" * 60)
print("SAFE-Web Browser-Search Engine Combination Test")
print("=" * 60)

results = []
for browser_name in browsers:
    print(f"\n{'='*60}")
    print(f"Testing {browser_name.upper()}")
    print(f"{'='*60}")
    
    with BrowserManager() as browser:
        if not browser.launch_browser(browser_name):
            print(f"❌ Failed to launch {browser_name}")
            continue
        
        print(f"✅ {browser_name} launched successfully\n")
        
        for engine in search_engines:
            print(f"  Testing {engine}...", end=" ")
            if browser.perform_search(engine, test_query):
                print(f"✅")
                results.append((browser_name, engine, "PASS"))
            else:
                print(f"❌")
                results.append((browser_name, engine, "FAIL"))
            time.sleep(1)

print(f"\n{'='*60}")
print("TEST SUMMARY")
print(f"{'='*60}")
print(f"{'Browser':<15} {'Search Engine':<15} {'Status':<10}")
print("-" * 60)
for browser_name, engine, status in results:
    print(f"{browser_name:<15} {engine:<15} {status:<10}")

passed = sum(1 for _, _, status in results if status == "PASS")
total = len(results)
print(f"\n{'='*60}")
print(f"Results: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
print(f"{'='*60}")
