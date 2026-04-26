"""Day 5: Challenging Browser Integration Test"""
import logging
from src.browser_automation.browser_manager import BrowserManager

logging.basicConfig(level=logging.INFO, format='%(message)s')

print("="*70)
print("DAY 5: Challenging Browser Integration")
print("="*70)

results = []

# Test all 7 browsers
browsers = ["chrome", "firefox", "safari", "edge", "opera", "brave", "tor"]

for browser_name in browsers:
    print(f"\nTesting {browser_name.upper()}...")
    try:
        with BrowserManager() as browser:
            # Test launch
            if browser.launch_browser(browser_name):
                print(f"  ✅ Launch successful")
                results.append((f"{browser_name}-launch", "PASS"))
                
                # Test navigation (skip for Tor due to security prompts)
                if browser_name != "tor":
                    if browser.navigate_to_url("https://www.google.com"):
                        print(f"  ✅ Navigation successful")
                        results.append((f"{browser_name}-navigate", "PASS"))
                    else:
                        print(f"  ❌ Navigation failed")
                        results.append((f"{browser_name}-navigate", "FAIL"))
                else:
                    print(f"  ⚠️  Navigation skipped (Tor security prompts)")
                    results.append((f"{browser_name}-navigate", "SKIP"))
            else:
                print(f"  ❌ Launch failed")
                results.append((f"{browser_name}-launch", "FAIL"))
                results.append((f"{browser_name}-navigate", "FAIL"))
    except Exception as e:
        print(f"  ❌ Error: {str(e)[:50]}")
        results.append((f"{browser_name}-launch", "FAIL"))
        results.append((f"{browser_name}-navigate", "FAIL"))

print("\n" + "="*70)
print("TEST SUMMARY")
print("="*70)
print(f"{'Test':<30} {'Result':<10}")
print("-"*70)
for test, result in results:
    print(f"{test:<30} {result:<10}")

passed = sum(1 for _, r in results if r == "PASS")
skipped = sum(1 for _, r in results if r == "SKIP")
total = len(results)
print("\n" + "="*70)
print(f"Results: {passed}/{total} passed, {skipped} skipped")
print("="*70)
