"""Test all search engines with Chrome"""
import logging
import time
from src.browser_automation.browser_manager import BrowserManager

logging.basicConfig(level=logging.INFO)

search_engines = ["google", "bing", "duckduckgo", "yahoo"]

print("Testing all search engines with Chrome...")
with BrowserManager() as browser:
    if browser.launch_browser("chrome"):
        print("✅ Chrome launched successfully\n")
        
        for engine in search_engines:
            print(f"Testing {engine}...")
            if browser.perform_search(engine, "climate change"):
                print(f"✅ {engine} search successful")
            else:
                print(f"❌ {engine} search failed")
            time.sleep(2)
    else:
        print("❌ Chrome launch failed")

print("\nAll search engine tests complete")
