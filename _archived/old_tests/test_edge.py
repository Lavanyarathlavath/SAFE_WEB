"""Test Edge browser integration"""
import logging
import time
from src.browser_automation.browser_manager import BrowserManager

logging.basicConfig(level=logging.INFO)

print("Testing Edge browser...")
with BrowserManager() as browser:
    if browser.launch_browser("edge"):
        print("✅ Edge launched successfully")
        
        if browser.navigate_to_url("https://www.bing.com"):
            print("✅ Navigation successful")
            time.sleep(2)
            
            if browser.perform_search("bing", "test query"):
                print("✅ Search successful")
                time.sleep(2)
            else:
                print("❌ Search failed")
        else:
            print("❌ Navigation failed")
    else:
        print("❌ Edge launch failed")

print("Edge test complete")
