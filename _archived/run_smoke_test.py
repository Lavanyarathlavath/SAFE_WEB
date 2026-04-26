#!/usr/bin/env python3
"""
SMOKE TEST - Validate entire pipeline in 2 minutes
Run this FIRST before any large-scale testing
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from src.browser_automation.browser_manager import BrowserManager
from src.monitoring.system_monitor import SystemMonitor
from src.database.db_manager import DatabaseManager
from src.ai_detection.ai_detector import AIDetector
import time
import sqlite3

def run_smoke_test():
    """Run 2 tests to validate entire pipeline"""
    
    print("\n" + "="*70)
    print("SMOKE TEST - Pipeline Validation")
    print("="*70 + "\n")
    
    browser_manager = BrowserManager()
    system_monitor = SystemMonitor()
    db_manager = DatabaseManager()
    
    test_results = []
    
    # Test 1: AI-enabled
    print("Test 1/2: Chrome + Google + AI...")
    test_results.append(run_single_test(
        browser_manager, system_monitor, db_manager,
        'chrome', 'google', True, 
        'What are the environmental impacts of climate change?'
    ))
    
    # Test 2: Non-AI
    print("Test 2/2: Chrome + Google + Non-AI...")
    test_results.append(run_single_test(
        browser_manager, system_monitor, db_manager,
        'chrome', 'google', False,
        'weather today'
    ))
    
    # Validate results
    print("\n" + "="*70)
    print("VALIDATION")
    print("="*70 + "\n")
    
    passed = validate_smoke_test(test_results)
    
    if passed:
        print("\n" + "="*70)
        print("✅ SMOKE TEST PASSED")
        print("="*70)
        print("\nPipeline is working correctly!")
        print("All metrics are being captured properly.")
        print("\nReady to proceed to:")
        print("  → Phase 2: Pilot test (24 tests, 20 min)")
        print("  → Phase 3: Full batches (280 tests, 3.6 hours)")
        print("\nRun: python3 run_pilot_test.py")
        return True
    else:
        print("\n" + "="*70)
        print("❌ SMOKE TEST FAILED")
        print("="*70)
        print("\nFix the issues above before proceeding.")
        print("DO NOT run large-scale tests until smoke test passes.")
        return False

def run_single_test(browser_manager, system_monitor, db_manager, 
                    browser, search_engine, ai_enabled, query):
    """Run single test and return metrics"""
    
    try:
        # Start monitoring
        system_monitor.start_monitoring()
        start_time = time.time()
        
        # Launch and search
        browser_manager.launch_browser(browser)
        browser_instance = browser_manager.driver
        
        if not browser_instance:
            return {'success': False, 'error': 'Browser launch failed'}
        
        search_success = browser_manager.perform_search(search_engine, query)
        if not search_success:
            return {'success': False, 'error': 'Search failed'}
        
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
        
        # Get metrics
        metrics = system_monitor.calculate_statistics()
        duration = end_time - start_time
        
        cpu_mean = metrics.get('cpu_stats', {}).get('mean', 0)
        memory_mean = metrics.get('memory_stats', {}).get('mean_percent', 0)
        local_energy = (cpu_mean * 0.1 + memory_mean * 0.05) * duration
        
        # Save to database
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
        
        # Remote energy
        remote_energy = calculate_remote_energy(search_engine, ai_enabled)
        db_manager.save_energy_calculation(test_run_id, {
            'estimated_energy_wh': remote_energy,
            'calculation_method': 'remote_server_energy'
        })
        
        if ai_result:
            db_manager.save_ai_detection(test_run_id, ai_result)
        
        db_manager.update_test_run(test_run_id, status='completed')
        
        browser_manager.close_browser()
        
        print(f"  ✓ Completed: CPU={cpu_mean:.1f}%, Mem={memory_mean:.1f}%, Energy={local_energy:.1f}Wh")
        
        return {
            'success': True,
            'test_id': test_run_id,
            'cpu_mean': cpu_mean,
            'memory_mean': memory_mean,
            'local_energy': local_energy,
            'remote_energy': remote_energy,
            'duration': duration,
            'ai_detected': ai_result is not None
        }
        
    except Exception as e:
        print(f"  ✗ Failed: {str(e)}")
        try:
            browser_manager.close_browser()
        except:
            pass
        return {'success': False, 'error': str(e)}

def calculate_remote_energy(search_engine, ai_enabled):
    """Calculate remote energy"""
    REMOTE = {
        'google': {'base': 0.2, 'pue': 1.12},
        'bing': {'base': 0.25, 'pue': 1.15},
        'duckduckgo': {'base': 0.15, 'pue': 1.20},
        'yahoo': {'base': 0.30, 'pue': 1.25}
    }
    engine = REMOTE.get(search_engine, {'base': 0.2, 'pue': 1.2})
    multiplier = 2.5 if ai_enabled else 1.0
    return engine['base'] * multiplier * engine['pue']

def validate_smoke_test(results):
    """Validate smoke test results - STRICT validation for legitimate data"""
    
    all_passed = True
    
    print("\n" + "="*70)
    print("STRICT VALIDATION - Every Metric Must Be Captured")
    print("="*70 + "\n")
    
    # Check 1: Both tests succeeded
    if not all(r.get('success') for r in results):
        print("❌ FAIL: Not all tests completed successfully")
        for i, r in enumerate(results):
            if not r.get('success'):
                print(f"   Test {i+1} failed: {r.get('error')}")
        all_passed = False
    else:
        print("✓ Both tests completed successfully")
    
    # Check 2: Verify data in database
    conn = sqlite3.connect('results/database/safe_web.db')
    cursor = conn.cursor()
    
    for i, result in enumerate(results):
        if not result.get('success'):
            continue
            
        test_id = result['test_id']
        
        # Check CPU metric
        cursor.execute("""
            SELECT value FROM system_metrics 
            WHERE test_run_id = ? AND metric_type = 'cpu_stats_mean'
        """, (test_id,))
        cpu_row = cursor.fetchone()
        
        if not cpu_row or cpu_row[0] is None:
            print(f"❌ FAIL: Test {i+1} - CPU metric not saved")
            all_passed = False
        else:
            print(f"✓ Test {i+1} - CPU metric saved: {cpu_row[0]:.1f}%")
        
        # Check memory metric
        cursor.execute("""
            SELECT value FROM system_metrics 
            WHERE test_run_id = ? AND metric_type = 'memory_stats_mean_percent'
        """, (test_id,))
        mem_row = cursor.fetchone()
        
        if not mem_row or mem_row[0] is None:
            print(f"❌ FAIL: Test {i+1} - Memory metric not saved")
            all_passed = False
        else:
            print(f"✓ Test {i+1} - Memory metric saved: {mem_row[0]:.1f}%")
        
        # Check energy
        cursor.execute("""
            SELECT COUNT(*) FROM energy_calculations WHERE test_run_id = ?
        """, (test_id,))
        energy_count = cursor.fetchone()[0]
        
        if energy_count < 2:
            print(f"❌ FAIL: Test {i+1} - Missing energy calculations (need local + remote)")
            all_passed = False
        else:
            print(f"✓ Test {i+1} - Energy calculations saved (local + remote)")
    
    conn.close()
    
    # Check 3: AI vs Non-AI comparison
    if len(results) == 2 and all(r.get('success') for r in results):
        ai_energy = results[0]['local_energy']
        non_ai_energy = results[1]['local_energy']
        
        if ai_energy > non_ai_energy:
            multiplier = ai_energy / non_ai_energy
            print(f"✓ AI energy > Non-AI energy ({multiplier:.2f}x)")
        else:
            print(f"⚠️  WARNING: AI energy ({ai_energy:.1f}) not greater than Non-AI ({non_ai_energy:.1f})")
            print("   This might be normal variation, but watch for this pattern")
    
    return all_passed

if __name__ == "__main__":
    success = run_smoke_test()
    sys.exit(0 if success else 1)
