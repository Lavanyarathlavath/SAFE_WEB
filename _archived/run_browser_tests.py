#!/usr/bin/env python3
"""
Browser Testing with 50 DISTINCT Queries
- 25 distinct AI queries (complex)
- 25 distinct Non-AI queries (simple)
- Bing checkbox verification handling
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
        logging.FileHandler('results/logs/browser_tests.log'),
        logging.StreamHandler()
    ]
)

# 25 DISTINCT AI QUERIES
AI_QUERIES = [
    "What are the environmental impacts of climate change on ocean ecosystems?",
    "How does artificial intelligence affect job markets and employment trends?",
    "What are the health benefits of renewable energy compared to fossil fuels?",
    "Explain quantum computing applications in healthcare and medical research",
    "What are sustainable transportation solutions for urban cities?",
    "How does blockchain technology impact financial security and privacy?",
    "What are the ethical implications of gene editing in humans?",
    "How does social media influence mental health in teenagers?",
    "What are the economic effects of universal basic income?",
    "How does deforestation contribute to global biodiversity loss?",
    "What are the benefits and risks of nuclear energy?",
    "How does remote work affect productivity and work-life balance?",
    "What are the psychological effects of virtual reality on human behavior?",
    "How does income inequality impact social mobility?",
    "What are the environmental consequences of fast fashion industry?",
    "How does artificial intelligence bias affect decision-making systems?",
    "What are the health impacts of microplastics in food and water?",
    "How does urbanization affect wildlife habitats and migration patterns?",
    "What are the cognitive benefits of bilingualism in children?",
    "How does cryptocurrency mining impact energy consumption?",
    "What are the long-term effects of screen time on child development?",
    "How does ocean acidification affect marine food chains?",
    "What are the societal impacts of autonomous vehicles?",
    "How does air pollution affect respiratory health in urban areas?",
    "What are the economic benefits of investing in space exploration?"
]

# 25 DISTINCT NON-AI QUERIES
NON_AI_QUERIES = [
    "weather today",
    "news headlines",
    "stock market today",
    "sports scores",
    "movie times near me",
    "pizza delivery",
    "gas prices",
    "time in New York",
    "currency converter",
    "flight status",
    "restaurant reservations",
    "hotel booking",
    "traffic update",
    "lottery numbers",
    "sunrise time",
    "tide schedule",
    "pollen count",
    "earthquake today",
    "power outage map",
    "school closings",
    "library hours",
    "post office hours",
    "pharmacy near me",
    "ATM locations",
    "bus schedule"
]

def calculate_remote_energy(search_engine, ai_enabled):
    """Calculate remote server energy"""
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
                    browser, search_engine, ai_enabled, query, trial_num):
    """Run single test with ALL metrics"""
    
    try:
        system_monitor.start_monitoring()
        start_time = time.time()
        
        browser_manager.launch_browser(browser)
        browser_instance = browser_manager.driver
        
        if not browser_instance:
            raise Exception(f"Failed to launch {browser}")
        
        search_success = browser_manager.perform_search(search_engine, query)
        if not search_success:
            raise Exception(f"Search failed on {search_engine}")
        
        time.sleep(2)
        
        ai_result = None
        if ai_enabled:
            try:
                ai_detector = AIDetector(browser_instance)
                ai_result = ai_detector.detect_ai_features(search_engine)
            except:
                pass
        
        end_time = time.time()
        system_monitor.stop_monitoring()
        
        metrics = system_monitor.calculate_statistics()
        duration = end_time - start_time
        
        cpu_mean = metrics.get('cpu_stats', {}).get('mean', 0)
        memory_mean = metrics.get('memory_stats', {}).get('mean_percent', 0)
        local_energy = (cpu_mean * 0.1 + memory_mean * 0.05) * duration
        remote_energy = calculate_remote_energy(search_engine, ai_enabled)
        
        test_run_id = db_manager.create_test_run(
            browser_name=browser,
            search_engine=search_engine,
            ai_enabled=ai_enabled,
            query=query
        )
        
        db_manager.save_system_metrics(test_run_id, metrics)
        
        db_manager.save_energy_calculation(test_run_id, {
            'estimated_energy_wh': local_energy,
            'cpu_power_watts': cpu_mean * 0.1,
            'memory_power_watts': memory_mean * 0.05,
            'base_power_watts': 5.0,
            'calculation_method': 'measured_cpu_memory'
        })
        
        db_manager.save_energy_calculation(test_run_id, {
            'estimated_energy_wh': remote_energy,
            'calculation_method': 'remote_server_energy'
        })
        
        if ai_result:
            db_manager.save_ai_detection(test_run_id, ai_result)
        
        db_manager.update_test_run(test_run_id, status='completed')
        
        browser_manager.close_browser()
        
        return {
            'success': True,
            'test_id': test_run_id,
            'duration': duration,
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

def main(browser_name):
    """Run tests for specified browser with 50 distinct queries"""
    
    SEARCH_ENGINES = ['google', 'bing', 'duckduckgo', 'yahoo']
    
    # Skip Yahoo for Tor
    if browser_name == 'tor':
        SEARCH_ENGINES = ['google', 'bing', 'duckduckgo']
    
    print("\n" + "="*80)
    print(f"{browser_name.upper()} BROWSER TESTING - 50 DISTINCT QUERIES")
    print("="*80)
    print(f"Browser: {browser_name.upper()}")
    print(f"Search Engines: {', '.join(SEARCH_ENGINES)}")
    print(f"AI Queries: 25 distinct")
    print(f"Non-AI Queries: 25 distinct")
    print(f"Total Tests: {len(SEARCH_ENGINES) * 50} tests")
    print("="*80 + "\n")
    
    browser_manager = BrowserManager()
    system_monitor = SystemMonitor()
    db_manager = DatabaseManager()
    
    completed = 0
    failed = 0
    start_time = time.time()
    
    for search_engine in SEARCH_ENGINES:
        for ai_enabled in [True, False]:
            mode = "AI" if ai_enabled else "Non-AI"
            queries = AI_QUERIES if ai_enabled else NON_AI_QUERIES
            
            print(f"\n{'='*80}")
            print(f"Testing: {browser_name.upper()} + {search_engine.upper()} + {mode}")
            print(f"{'='*80}")
            
            for trial in range(1, 26):
                query = queries[trial - 1]  # Use distinct query for each trial
                
                result = run_single_test(
                    browser_manager, system_monitor, db_manager,
                    browser_name, search_engine, ai_enabled, query, trial
                )
                
                if result['success']:
                    completed += 1
                    print(f"  ✅ Trial {trial}/25: {result['local_energy']:.1f}Wh local | Query: {query[:50]}...")
                else:
                    failed += 1
                    print(f"  ❌ Trial {trial}/25: Failed | Query: {query[:50]}...")
                
                if (completed + failed) % 10 == 0:
                    elapsed = (time.time() - start_time) / 60
                    total = completed + failed
                    print(f"\n  Progress: {total} tests | ✅ {completed} | ❌ {failed} | {elapsed:.1f} min\n")
    
    elapsed_time = (time.time() - start_time) / 60
    
    print(f"\n{'='*80}")
    print(f"{browser_name.upper()} TESTING COMPLETE")
    print(f"{'='*80}")
    print(f"Completed: {completed}")
    print(f"Failed: {failed}")
    print(f"Success Rate: {completed/(completed+failed)*100:.1f}%")
    print(f"Time: {elapsed_time:.1f} minutes")
    print(f"{'='*80}\n")
    
    return completed, failed

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 run_browser_tests.py <browser_name>")
        print("Browsers: firefox, safari, edge, opera, brave, tor")
        sys.exit(1)
    
    browser = sys.argv[1].lower()
    completed, failed = main(browser)
