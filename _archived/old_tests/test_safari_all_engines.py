"""Test all search engines with Safari"""
import logging
import time
from src.browser_automation.browser_manager import BrowserManager

logging.basicConfig(level=logging.INFO, format='%(message)s')

search_engines = ["google", "bing", "duckduckgo", "yahoo"]

print("Testing all search engines with Safari...")
with BrowserManager() as browser:
    if browser.launch_browser("safari"):
        print("✅ Safari launched successfully\n")
        
        for engine in search_engines:
            print(f"Testing {engine}...", end=" ")
            if browser.perform_search(engine, "climate change"):
                print(f"✅")
            else:
                print(f"❌")
            time.sleep(2)
    else:
        print("❌ Safari launch failed")

print("\nSafari search engine tests complete")
