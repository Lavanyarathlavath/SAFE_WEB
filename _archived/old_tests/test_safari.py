"""Test Safari browser integration"""
import logging
import time
from src.browser_automation.browser_manager import BrowserManager

logging.basicConfig(level=logging.INFO)

print("Testing Safari browser...")
with BrowserManager() as browser:
    if browser.launch_browser("safari"):
        print("✅ Safari launched successfully")
        
        if browser.navigate_to_url("https://www.google.com"):
            print("✅ Navigation successful")
            time.sleep(2)
            
            if browser.perform_search("google", "test query"):
                print("✅ Search successful")
                time.sleep(2)
            else:
                print("❌ Search failed")
        else:
            print("❌ Navigation failed")
    else:
        print("❌ Safari launch failed")

print("Safari test complete")
