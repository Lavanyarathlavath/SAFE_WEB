"""
Integration Test for SAFE-Web Project
Tests all components working together
"""

import sys
import time
import logging
from pathlib import Path

# Add project paths
project_root = Path(__file__).parent
sys.path.append(str(project_root))
sys.path.append(str(project_root / "src" / "browser_automation"))
sys.path.append(str(project_root / "src" / "monitoring"))
sys.path.append(str(project_root / "src" / "database"))

from src.browser_automation.browser_manager import BrowserManager
from src.monitoring.system_monitor import SystemMonitor
from src.database.db_manager import DatabaseManager
from config import ensure_directories

def run_integration_test():
    """Run comprehensive integration test"""
    
    # Setup logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    logger = logging.getLogger(__name__)
    
    logger.info("Starting SAFE-Web Integration Test")
    
    # Ensure directories exist
    ensure_directories()
    logger.info("✓ Project directories verified")
    
    # Initialize components
    db = DatabaseManager()
    monitor = SystemMonitor(monitoring_interval=0.5)
    
    test_results = {
        'chrome_test': False,
        'firefox_test': False,
        'monitoring_test': False,
        'database_test': False,
        'integration_test': False
    }
    
    try:
        # Test 1: Chrome Browser Test
        logger.info("Testing Chrome browser automation...")
        with BrowserManager() as browser:
            if browser.launch_browser('chrome'):
                browser_info = browser.get_browser_info()
                logger.info(f"Chrome version: {browser_info.get('version', 'Unknown')}")
                
                # Start monitoring
                monitor.start_monitoring()
                
                # Create test run in database
                test_run_id = db.create_test_run(
                    browser_name='chrome',
                    search_engine='google',
                    ai_enabled=False,
                    query='integration test query',
                    browser_version=browser_info.get('version'),
                    os_info='macOS'
                )
                
                # Perform search
                start_time = time.time()
                search_success = browser.perform_search('google', 'integration test query')
                duration = time.time() - start_time
                
                # Stop monitoring
                time.sleep(2)  # Let it collect some data
                monitor.stop_monitoring()
                
                if search_success:
                    # Save results to database
                    db.update_test_run(
                        test_run_id,
                        status='completed',
                        duration_seconds=duration
                    )
                    
                    # Save monitoring data
                    stats = monitor.calculate_statistics()
                    if stats:
                        db.save_system_metrics(test_run_id, {
                            'cpu_mean': stats['cpu_stats']['mean'],
                            'memory_mean_mb': stats['memory_stats']['mean_mb'],
                            'network_total_bytes': stats['network_stats']['total_bytes']
                        })
                    
                    # Save energy calculation
                    energy = monitor.estimate_energy_consumption(duration)
                    if energy:
                        db.save_energy_calculation(test_run_id, energy)
                    
                    # Get browser process metrics
                    browser_metrics = monitor.get_browser_process_metrics('chrome')
                    if browser_metrics:
                        db.save_browser_metrics(test_run_id, browser_metrics)
                    
                    test_results['chrome_test'] = True
                    logger.info("✓ Chrome test completed successfully")
                else:
                    db.update_test_run(test_run_id, status='failed', error_message='Search failed')
                    logger.error("✗ Chrome search failed")
            else:
                logger.error("✗ Chrome launch failed")
        
        # Test 2: Firefox Browser Test
        logger.info("Testing Firefox browser automation...")
        with BrowserManager() as browser:
            if browser.launch_browser('firefox'):
                browser_info = browser.get_browser_info()
                logger.info(f"Firefox version: {browser_info.get('version', 'Unknown')}")
                
                # Create test run
                test_run_id = db.create_test_run(
                    browser_name='firefox',
                    search_engine='google',
                    ai_enabled=False,
                    query='firefox integration test',
                    browser_version=browser_info.get('version'),
                    os_info='macOS'
                )
                
                # Perform search
                start_time = time.time()
                search_success = browser.perform_search('google', 'firefox integration test')
                duration = time.time() - start_time
                
                if search_success:
                    db.update_test_run(
                        test_run_id,
                        status='completed',
                        duration_seconds=duration
                    )
                    test_results['firefox_test'] = True
                    logger.info("✓ Firefox test completed successfully")
                else:
                    db.update_test_run(test_run_id, status='failed', error_message='Search failed')
                    logger.error("✗ Firefox search failed")
            else:
                logger.error("✗ Firefox launch failed")
        
        # Test 3: Monitoring System Test
        logger.info("Testing monitoring system...")
        monitor_test = SystemMonitor(monitoring_interval=0.2)
        monitor_test.start_monitoring()
        time.sleep(2)
        monitor_test.stop_monitoring()
        
        stats = monitor_test.calculate_statistics()
        energy = monitor_test.estimate_energy_consumption(2.0)
        
        if stats and energy and len(monitor_test.metrics_history) > 0:
            test_results['monitoring_test'] = True
            logger.info(f"✓ Monitoring test completed: {len(monitor_test.metrics_history)} data points")
        else:
            logger.error("✗ Monitoring test failed")
        
        # Test 4: Database Operations Test
        logger.info("Testing database operations...")
        try:
            # Get statistics
            db_stats = db.get_statistics()
            
            # Get test results
            results = db.get_test_results()
            
            if db_stats and results:
                test_results['database_test'] = True
                logger.info(f"✓ Database test completed: {len(results)} test results found")
                logger.info(f"  Total tests in DB: {db_stats['total_tests']}")
            else:
                logger.error("✗ Database test failed")
                
        except Exception as e:
            logger.error(f"✗ Database test error: {e}")
        
        # Integration Test Summary
        individual_tests = ['chrome_test', 'firefox_test', 'monitoring_test', 'database_test']
        all_tests_passed = all(test_results[test] for test in individual_tests)
        test_results['integration_test'] = all_tests_passed
        
        if all_tests_passed:
            logger.info("🎉 ALL INTEGRATION TESTS PASSED!")
            logger.info("✓ Chrome browser automation working")
            logger.info("✓ Firefox browser automation working") 
            logger.info("✓ System monitoring working")
            logger.info("✓ Database operations working")
            logger.info("✓ End-to-end integration working")
        else:
            logger.error("❌ Some integration tests failed")
            for test_name, result in test_results.items():
                status = "✓" if result else "✗"
                logger.info(f"{status} {test_name}")
        
        return test_results
        
    except Exception as e:
        logger.error(f"Integration test error: {e}")
        return test_results

if __name__ == "__main__":
    results = run_integration_test()
    
    print("\n" + "="*50)
    print("INTEGRATION TEST RESULTS")
    print("="*50)
    
    for test_name, passed in results.items():
        status = "PASS" if passed else "FAIL"
        print(f"{test_name:20} : {status}")
    
    print("="*50)
    
    if results['integration_test']:
        print("🎉 SAFE-Web Day 1-2 Implementation: SUCCESS!")
        print("Ready to proceed to Day 3-4 tasks.")
    else:
        print("❌ Some components need attention before proceeding.")
    
    print("="*50)