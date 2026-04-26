"""Test Brave browser"""
import logging
import time
from src.browser_automation.browser_manager import BrowserManager

logging.basicConfig(level=logging.INFO, format='%(message)s')

print("Testing Brave browser...")
try:
    with BrowserManager() as browser:
        if browser.launch_browser("brave"):
            print("✅ Brave launched successfully")
            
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
            print("❌ Brave launch failed")
except Exception as e:
    print(f"❌ Error: {str(e)}")

print("Brave test complete")
