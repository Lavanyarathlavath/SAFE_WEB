"""
Comprehensive Test for Day 1-4 Tasks
Tests all completed tasks in order
"""
import os
import sys
import time
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format='%(message)s')

print("="*70)
print("SAFE-Web Project: Day 1-4 Comprehensive Test")
print("="*70)

results = []

# DAY 1-2: Environment and Basic Framework
print("\n" + "="*70)
print("DAY 1-2: Environment and Basic Framework")
print("="*70)

# Test 1: Chrome browser installed
print("\n1. Testing Chrome browser installation...", end=" ")
try:
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service as ChromeService
    from webdriver_manager.chrome import ChromeDriverManager
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.quit()
    print("✅")
    results.append(("Chrome installation", "PASS"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("Chrome installation", "FAIL"))

# Test 2: Firefox browser installed
print("2. Testing Firefox browser installation...", end=" ")
try:
    from selenium.webdriver.firefox.service import Service as FirefoxService
    from webdriver_manager.firefox import GeckoDriverManager
    service = FirefoxService(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service)
    driver.quit()
    print("✅")
    results.append(("Firefox installation", "PASS"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("Firefox installation", "FAIL"))

# Test 3: Python environment
print("3. Testing Python 3.9+ environment...", end=" ")
if sys.version_info >= (3, 9):
    print(f"✅ (Python {sys.version_info.major}.{sys.version_info.minor})")
    results.append(("Python 3.9+", "PASS"))
else:
    print(f"❌ (Python {sys.version_info.major}.{sys.version_info.minor})")
    results.append(("Python 3.9+", "FAIL"))

# Test 4: Selenium installed
print("4. Testing Selenium WebDriver...", end=" ")
try:
    import selenium
    print(f"✅ (v{selenium.__version__})")
    results.append(("Selenium", "PASS"))
except:
    print("❌")
    results.append(("Selenium", "FAIL"))

# Test 5: psutil installed
print("5. Testing psutil for monitoring...", end=" ")
try:
    import psutil
    print(f"✅ (v{psutil.__version__})")
    results.append(("psutil", "PASS"))
except:
    print("❌")
    results.append(("psutil", "FAIL"))

# Test 6: Database
print("6. Testing database...", end=" ")
try:
    from src.database.db_manager import DatabaseManager
    db = DatabaseManager()
    print("✅")
    results.append(("Database", "PASS"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("Database", "FAIL"))

# Test 7: Project structure
print("7. Testing project structure...", end=" ")
required_dirs = ['src', 'src/browser_automation', 'src/monitoring', 'src/database', 'results']
all_exist = all(Path(d).exists() for d in required_dirs)
if all_exist:
    print("✅")
    results.append(("Project structure", "PASS"))
else:
    print("❌")
    results.append(("Project structure", "FAIL"))

# Test 8: requirements.txt
print("8. Testing requirements.txt...", end=" ")
if Path('requirements.txt').exists():
    print("✅")
    results.append(("requirements.txt", "PASS"))
else:
    print("❌")
    results.append(("requirements.txt", "FAIL"))

# Test 9: CPU monitoring
print("9. Testing CPU monitoring...", end=" ")
try:
    from src.monitoring.system_monitor import SystemMonitor
    monitor = SystemMonitor()
    cpu = monitor.get_cpu_usage()
    cpu = monitor.get_cpu_usage()  # Call twice, first call returns 0
    if cpu >= 0:
        print(f"✅ ({cpu}%)")
        results.append(("CPU monitoring", "PASS"))
    else:
        print("❌")
        results.append(("CPU monitoring", "FAIL"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("CPU monitoring", "FAIL"))

# Test 10: Memory monitoring
print("10. Testing memory monitoring...", end=" ")
try:
    memory = monitor.get_memory_usage()
    if memory['percent'] > 0:
        print(f"✅ ({memory['percent']}%)")
        results.append(("Memory monitoring", "PASS"))
    else:
        print("❌")
        results.append(("Memory monitoring", "FAIL"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("Memory monitoring", "FAIL"))

# DAY 3-4: Core Browser Integration
print("\n" + "="*70)
print("DAY 3-4: Core Browser Integration")
print("="*70)

# Test 11: browser_manager.py module
print("\n11. Testing browser_manager.py module...", end=" ")
try:
    from src.browser_automation.browser_manager import BrowserManager
    print("✅")
    results.append(("browser_manager.py", "PASS"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("browser_manager.py", "FAIL"))

# Test 12: Chrome handler
print("12. Testing Chrome browser handler...", end=" ")
try:
    with BrowserManager() as browser:
        if browser.launch_browser("chrome"):
            print("✅")
            results.append(("Chrome handler", "PASS"))
        else:
            print("❌")
            results.append(("Chrome handler", "FAIL"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("Chrome handler", "FAIL"))

# Test 13: Firefox handler
print("13. Testing Firefox browser handler...", end=" ")
try:
    with BrowserManager() as browser:
        if browser.launch_browser("firefox"):
            print("✅")
            results.append(("Firefox handler", "PASS"))
        else:
            print("❌")
            results.append(("Firefox handler", "FAIL"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("Firefox handler", "FAIL"))

# Test 14: Safari handler
print("14. Testing Safari browser handler...", end=" ")
try:
    with BrowserManager() as browser:
        if browser.launch_browser("safari"):
            print("✅")
            results.append(("Safari handler", "PASS"))
        else:
            print("❌")
            results.append(("Safari handler", "FAIL"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("Safari handler", "FAIL"))

# Test 15: Configuration files
print("15. Testing browser configuration files...", end=" ")
try:
    from config import BROWSERS, SEARCH_ENGINES
    if len(BROWSERS) >= 7 and len(SEARCH_ENGINES) >= 4:
        print("✅")
        results.append(("Configuration files", "PASS"))
    else:
        print("❌")
        results.append(("Configuration files", "FAIL"))
except Exception as e:
    print(f"❌ {str(e)}")
    results.append(("Configuration files", "FAIL"))

# Test 16-19: Search engine tests
browsers_to_test = ["chrome", "firefox", "safari"]
search_engines = ["google", "bing", "duckduckgo", "yahoo"]

test_num = 16
for browser_name in browsers_to_test:
    print(f"\n{test_num}. Testing {browser_name.capitalize()} with all search engines...")
    try:
        with BrowserManager() as browser:
            if browser.launch_browser(browser_name):
                for engine in search_engines:
                    print(f"   - {engine}...", end=" ")
                    if browser.perform_search(engine, "test"):
                        print("✅")
                        results.append((f"{browser_name}-{engine}", "PASS"))
                    else:
                        print("❌")
                        results.append((f"{browser_name}-{engine}", "FAIL"))
                    time.sleep(1)
            else:
                print(f"   ❌ Failed to launch {browser_name}")
                for engine in search_engines:
                    results.append((f"{browser_name}-{engine}", "FAIL"))
    except Exception as e:
        print(f"   ❌ {str(e)}")
        for engine in search_engines:
            results.append((f"{browser_name}-{engine}", "FAIL"))
    test_num += 1

# SUMMARY
print("\n" + "="*70)
print("TEST SUMMARY")
print("="*70)
print(f"{'Test':<40} {'Result':<10}")
print("-"*70)
for test, result in results:
    print(f"{test:<40} {result:<10}")

passed = sum(1 for _, r in results if r == "PASS")
total = len(results)
print("\n" + "="*70)
print(f"Results: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
print("="*70)
