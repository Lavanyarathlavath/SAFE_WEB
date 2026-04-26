"""
SAFE-Web Project Configuration
Main configuration file for the browser safety testing tool
"""

import os
import sys
import platform
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent
SRC_DIR = PROJECT_ROOT / "src"
CONFIG_DIR = PROJECT_ROOT / "config"
RESULTS_DIR = PROJECT_ROOT / "results"
LOGS_DIR = RESULTS_DIR / "logs"

# Database configuration
DATABASE_PATH = RESULTS_DIR / "database" / "safe_web.db"

def detect_browser_path(browser_name):
    """Auto-detect browser executable path based on OS"""
    system = platform.system()
    
    paths = {
        "Darwin": {  # macOS
            "safari": "/Applications/Safari.app/Contents/MacOS/Safari",
            "edge": "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
            "opera": "/Applications/Opera.app/Contents/MacOS/Opera",
            "brave": "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
            "tor": "/Applications/Tor Browser.app/Contents/MacOS/firefox"
        },
        "Windows": {
            "edge": "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
            "opera": "C:\\Program Files\\Opera\\launcher.exe",
            "brave": "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
            "tor": "C:\\Users\\{}\\Desktop\\Tor Browser\\Browser\\firefox.exe".format(os.getenv("USERNAME", ""))
        },
        "Linux": {
            "opera": "/usr/bin/opera",
            "brave": "/usr/bin/brave-browser",
            "tor": "/usr/bin/tor-browser"
        }
    }
    
    browser_path = paths.get(system, {}).get(browser_name)
    
    # Check if path exists, return None if not
    if browser_path and os.path.exists(browser_path):
        return browser_path
    
    return None

# Browser configurations
BROWSERS = {
    "chrome": {
        "name": "Google Chrome",
        "executable_path": None,  # Auto-managed by webdriver-manager
        "driver_name": "chromedriver"
    },
    "firefox": {
        "name": "Mozilla Firefox", 
        "executable_path": None,  # Auto-managed by webdriver-manager
        "driver_name": "geckodriver"
    },
    "safari": {
        "name": "Safari",
        "executable_path": detect_browser_path("safari"),
        "driver_name": "safaridriver"
    },
    "edge": {
        "name": "Microsoft Edge",
        "executable_path": detect_browser_path("edge"),
        "driver_name": "msedgedriver"
    },
    "opera": {
        "name": "Opera",
        "executable_path": detect_browser_path("opera"),
        "driver_name": "operadriver"
    },
    "brave": {
        "name": "Brave Browser",
        "executable_path": detect_browser_path("brave"),
        "driver_name": "chromedriver"  # Brave uses Chromium
    },
    "tor": {
        "name": "Tor Browser",
        "executable_path": detect_browser_path("tor"),
        "driver_name": "geckodriver"
    }
}

# Search engines
SEARCH_ENGINES = {
    "google": {
        "name": "Google",
        "url": "https://www.google.com",
        "search_box_selector": "textarea[name='q']",
        "ai_indicators": ["AI-powered", "Generative AI", "AI Overview"]
    },
    "bing": {
        "name": "Bing",
        "url": "https://www.bing.com", 
        "search_box_selector": "#sb_form_q",
        "ai_indicators": ["Copilot", "AI-generated", "Chat"]
    },
    "duckduckgo": {
        "name": "DuckDuckGo",
        "url": "https://duckduckgo.com",
        "search_box_selector": "input[name='q']",
        "ai_indicators": ["DuckAssist", "AI Chat"]
    },
    "yahoo": {
        "name": "Yahoo",
        "url": "https://search.yahoo.com",
        "search_box_selector": "input[name='p']", 
        "ai_indicators": ["AI-powered"]
    }
}

# Test configuration - OPTIMIZED based on failure analysis
TEST_CONFIG = {
    "trials_per_combination": 5,   # Reduced from 25 for faster testing
    "monitoring_duration": 30,     # seconds
    "page_load_timeout": 60,       # Reduced from 120 (was causing 1-hour hangs)
    "retry_attempts": 1,           # Only retry once
    "retry_delay": 2.0,            # Fixed 2 second delay
    "skip_on_timeout": True,       # Don't retry timeout errors
    "delay_between_tests": 1       # seconds (minimal delay)
}

# Browser-specific timeouts (based on failure analysis)
BROWSER_TIMEOUTS = {
    "chrome": 60,      # Fast, reliable
    "firefox": 90,     # Slower rendering
    "safari": 60,      # Fast on macOS
    "edge": 60,        # Chromium-based, fast
    "opera": 60,       # Chromium-based, fast
    "brave": 60,       # Chromium-based, fast
    "tor": 180         # Slow by design, needs more time
}

# Search engine-specific timeouts
SEARCH_ENGINE_TIMEOUTS = {
    "google": 45,      # Fast, reliable
    "bing": 45,        # Fast, reliable
    "duckduckgo": 60,  # Sometimes slower
    "yahoo": 90        # CAPTCHA issues, needs more time
}

# Skip problematic combinations (based on 1,259 test analysis)
SKIP_COMBINATIONS = [
    ("tor", "yahoo"),  # Consistently times out (3,652s = 1 hour)
]

def get_timeout(browser: str, search_engine: str) -> int:
    """Get appropriate timeout for browser + search engine combination"""
    base_timeout = max(
        BROWSER_TIMEOUTS.get(browser, 60),
        SEARCH_ENGINE_TIMEOUTS.get(search_engine, 60)
    )
    
    # Special cases based on failure patterns
    if browser == "tor" and search_engine == "yahoo":
        return 240  # 4 minutes max (skip this combo anyway)
    
    if browser == "firefox" and search_engine == "yahoo":
        return 120  # 2 minutes max (was timing out at 26 min)
    
    return base_timeout

# Monitoring configuration
MONITORING_CONFIG = {
    "cpu_interval": 1.0,        # seconds
    "memory_interval": 1.0,     # seconds
    "network_interval": 1.0,    # seconds
    "energy_calculation": True
}

# Standard test queries
TEST_QUERIES = [
    "What is climate change",
    "How to cook pasta",
    "Python programming tutorial", 
    "Latest news today",
    "Weather forecast"
]

# Ensure directories exist
def ensure_directories():
    """Create necessary directories if they don't exist"""
    for directory in [RESULTS_DIR, LOGS_DIR, RESULTS_DIR / "database", 
                     RESULTS_DIR / "exports", RESULTS_DIR / "reports"]:
        directory.mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    ensure_directories()
    print("Project configuration loaded successfully")