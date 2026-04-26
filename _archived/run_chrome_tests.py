#!/usr/bin/env python3
"""
Chrome Browser Testing - All Requirements
7 browsers × 4 search engines × 2 modes × 25 trials = 1,400 tests total
Starting with: Chrome × 4 engines × 2 modes × 25 trials = 200 tests
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from src.browser_automation.browser_manager import BrowserManager
from src.monitoring.system_monitor import SystemMonitor
from src.database.db_manager import DatabaseManager
from src.ai_detection.ai_detector import AIDetector
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    handlers=[
        logging.FileHandler('results/logs/chrome_tests.log'),
        logging.StreamHandler()
    ]
)

# Test Configuration per Requirements
BROWSER = 'chrome'
SEARCH_ENGINES = ['google', 'bing', 'duckduckgo', 'yahoo']
TRIALS_PER_COMBINATION = 25  # As per requirements
AI_MODES = [True, False]

# Test queries (rotating through these)
AI_QUERIES = [
    "What are the environmental impacts of climate change on ocean ecosystems?",
    "How does artificial intelligence affect job markets?",
    "What are the health benefits of renewable energy?",
    "Explain quantum computing applications in healthcare",
    "What are sustainable transportation solutions?"
]

REGULAR_QUERIES = [
    "weather today",
    "news headlines",
    "stock market",
    "sports scores",
    "movie times"
]

def calculate_remote_energy(search_engine, ai_enabled):
    """Calculate remote server energy per requirements"""
    REMOTE = {
        'google': {'base': 0.2, 'pue': 1.12},
        'bing': {'base': 0.25, 'pue': 1.15},
        'duckduckgo': {'base': 0.15, 'pue': 1.20},
        'yahoo': {'base': 0.30, 'pue': 1.25}
    }
    engine = REMOTE.get(search_engine, {'base': 0.2, 'pue': 1.2})
    multiplier = 2.5 if ai_enabled else 1.0
    return engine['base'] * multiplier * engine['pue']

def run_single_test(browser_manager, system_monitor, db_manager, 
                    search_engine, ai_enabled, query, trial_num):
    """Run single test with ALL required metrics"""
    
    try:
        # Start monitoring
        system_monitor.start_monitoring()
        start_time = time.time()
        
        # Launch browser
        browser_manager.launch_browser(BROWSER)
        browser_instance = browser_manager.driver
        
        if not browser_instance:
            raise Exception(f"Failed to launch {BROWSER}")
        
        # Perform search
        search_success = browser_manager.perform_search(search_engine, query)
        if not search_success:
            raise Exception(f"Search failed on {search_engine}")
        
        time.sleep(2)
        
        # AI detection
        ai_result = None
        if ai_enabled:
            try:
                ai_detector = AIDetector(browser_instance)
                ai_result = ai_detector.detect_ai_features(search_engine)
            except:
                pass
        
        # Stop monitoring
        end_time = time.time()
        system_monitor.stop_monitoring()
        
        # Get ALL metrics per requirements
        metrics = system_monitor.calculate_statistics()
        duration = end_time - start_time
        
        cpu_mean = metrics.get('cpu_stats', {}).get('mean', 0)
        memory_mean = metrics.get('memory_stats', {}).get('mean_percent', 0)
        local_energy = (cpu_mean * 0.1 + memory_mean * 0.05) * duration
        remote_energy = calculate_remote_energy(search_engine, ai_enabled)
        
        # Save to database
        test_run_id = db_manager.create_test_run(
            browser_name=BROWSER,
            search_engine=search_engine,
            ai_enabled=ai_enabled,
            query=query
        )
        
        # Save ALL metrics
        db_manager.save_system_metrics(test_run_id, metrics)
        
        # Save local energy
        db_manager.save_energy_calculation(test_run_id, {
            'estimated_energy_wh': local_energy,
            'cpu_power_watts': cpu_mean * 0.1,
            'memory_power_watts': memory_mean * 0.05,
            'base_power_watts': 5.0,
            'calculation_method': 'measured_cpu_memory'
        })
        
        # Save remote energy
        db_manager.save_energy_calculation(test_run_id, {
            'estimated_energy_wh': remote_energy,
            'calculation_method': 'remote_server_energy'
        })
        
        # Save AI detection
        if ai_result:
            db_manager.save_ai_detection(test_run_id, ai_result)
        
        # Update status
        db_manager.update_test_run(test_run_id, status='completed')
        
        browser_manager.close_browser()
        
        return {
            'success': True,
            'test_id': test_run_id,
            'duration': duration,
            'cpu': cpu_mean,
            'memory': memory_mean,
            'local_energy': local_energy,
            'remote_energy': remote_energy
        }
        
    except Exception as e:
        logging.error(f"Test failed: {str(e)}")
        try:
            browser_manager.close_browser()
        except:
            pass
        return {'success': False, 'error': str(e)}

def main():
    """Run Chrome tests: 4 engines × 2 modes × 25 trials = 200 tests"""
    
    print("\n" + "="*80)
    print("CHROME BROWSER TESTING - PROJECT REQUIREMENTS")
    print("="*80)
    print(f"Browser: {BROWSER.upper()}")
    print(f"Search Engines: {', '.join(SEARCH_ENGINES)}")
    print(f"Trials per combination: {TRIALS_PER_COMBINATION}")
    print(f"Total Tests: {len(SEARCH_ENGINES) * len(AI_MODES) * TRIALS_PER_COMBINATION} = 200 tests")
    print(f"Estimated Time: ~2.5 hours")
    print("="*80 + "\n")
    
    browser_manager = BrowserManager()
    system_monitor = SystemMonitor()
    db_manager = DatabaseManager()
    
    completed = 0
    failed = 0
    start_time = time.time()
    
    for search_engine in SEARCH_ENGINES:
        for ai_enabled in AI_MODES:
            mode = "AI" if ai_enabled else "Non-AI"
            print(f"\n{'='*80}")
            print(f"Testing: {BROWSER.upper()} + {search_engine.upper()} + {mode}")
            print(f"{'='*80}")
            
            for trial in range(1, TRIALS_PER_COMBINATION + 1):
                # Select query
                if ai_enabled:
                    query = AI_QUERIES[(trial - 1) % len(AI_QUERIES)]
                else:
                    query = REGULAR_QUERIES[(trial - 1) % len(REGULAR_QUERIES)]
                
                # Run test
                result = run_single_test(
                    browser_manager, system_monitor, db_manager,
                    search_engine, ai_enabled, query, trial
                )
                
                if result['success']:
                    completed += 1
                    print(f"  ✅ Trial {trial}/25: {result['local_energy']:.1f}Wh local, {result['remote_energy']:.2f}Wh remote")
                else:
                    failed += 1
                    print(f"  ❌ Trial {trial}/25: Failed")
                
                # Progress update every 10 tests
                if (completed + failed) % 10 == 0:
                    elapsed = (time.time() - start_time) / 60
                    total = completed + failed
                    print(f"\n  Progress: {total}/200 tests | ✅ {completed} | ❌ {failed} | {elapsed:.1f} min elapsed\n")
    
    elapsed_time = (time.time() - start_time) / 60
    
    print(f"\n{'='*80}")
    print("CHROME TESTING COMPLETE")
    print(f"{'='*80}")
    print(f"Completed: {completed}/200")
    print(f"Failed: {failed}/200")
    print(f"Success Rate: {completed/200*100:.1f}%")
    print(f"Time: {elapsed_time:.1f} minutes")
    print(f"{'='*80}\n")
    
    return completed, failed

if __name__ == "__main__":
    completed, failed = main()
    
    if completed > 0:
        print("\n✅ Chrome testing complete! Generating summary...")
        print("Run: python3 show_chrome_results.py")
