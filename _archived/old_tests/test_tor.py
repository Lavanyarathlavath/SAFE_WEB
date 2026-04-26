"""Test Tor browser"""
import logging
import time
from src.browser_automation.browser_manager import BrowserManager

logging.basicConfig(level=logging.INFO, format='%(message)s')

print("Testing Tor browser...")
print("Note: Tor is slow due to anonymity network")
try:
    with BrowserManager() as browser:
        if browser.launch_browser("tor"):
            print("✅ Tor launched successfully")
            
            if browser.navigate_to_url("https://www.duckduckgo.com"):
                print("✅ Navigation successful")
                time.sleep(5)
                
                if browser.perform_search("duckduckgo", "test query"):
                    print("✅ Search successful")
                    time.sleep(3)
                else:
                    print("❌ Search failed")
            else:
                print("❌ Navigation failed")
        else:
            print("❌ Tor launch failed")
except Exception as e:
    print(f"❌ Error: {str(e)}")

print("Tor test complete")
