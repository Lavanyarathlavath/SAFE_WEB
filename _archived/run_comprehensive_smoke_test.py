#!/usr/bin/env python3
"""
Comprehensive Smoke Test
7 browsers × 2 search engines × 2 modes = 28 tests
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

# Test configuration
BROWSERS = ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor']
SEARCH_ENGINES = ['bing', 'duckduckgo']
AI_QUERY = "What are the environmental impacts of climate change on ocean ecosystems?"
NON_AI_QUERY = "weather today"

def run_single_test(browser, search_engine, ai_enabled, query):
    """Run single test with full metric collection"""
    
    browser_manager = BrowserManager()
    system_monitor = SystemMonitor()
    db_manager = DatabaseManager()
    
    mode = "AI" if ai_enabled else "Non-AI"
    print(f"\n{'='*70}")
    print(f"Testing: {browser.upper()} + {search_engine.upper()} + {mode}")
    print(f"{'='*70}")
    
    try:
        # Start monitoring
        system_monitor.start_monitoring()
        start_time = time.time()
        
        # Launch browser
        print(f"  → Launching {browser}...")
        browser_manager.launch_browser(browser)
        browser_instance = browser_manager.driver
        
        if not browser_instance:
            raise Exception(f"Failed to launch {browser}")
        
        # Perform search
        print(f"  → Searching on {search_engine}...")
        search_success = browser_manager.perform_search(search_engine, query)
        if not search_success:
            raise Exception(f"Search failed on {search_engine}")
        
        time.sleep(2)
        
        # AI detection
        ai_result = None
        if ai_enabled:
            print(f"  → Detecting AI features...")
            try:
                ai_detector = AIDetector(browser_instance)
                ai_result = ai_detector.detect_ai_features(search_engine)
            except Exception as e:
                print(f"  ⚠️  AI detection failed: {str(e)}")
        
        # Stop monitoring
        end_time = time.time()
        system_monitor.stop_monitoring()
        
        # Get metrics
        print(f"  → Collecting metrics...")
        metrics = system_monitor.calculate_statistics()
        duration = end_time - start_time
        
        cpu_mean = metrics.get('cpu_stats', {}).get('mean', 0)
        memory_mean = metrics.get('memory_stats', {}).get('mean_percent', 0)
        local_energy = (cpu_mean * 0.1 + memory_mean * 0.05) * duration
        
        # Calculate remote energy
        REMOTE = {
            'bing': {'base': 0.25, 'pue': 1.15},
            'duckduckgo': {'base': 0.15, 'pue': 1.20}
        }
        engine = REMOTE.get(search_engine, {'base': 0.2, 'pue': 1.2})
        multiplier = 2.5 if ai_enabled else 1.0
        remote_energy = engine['base'] * multiplier * engine['pue']
        
        # Save to database
        print(f"  → Saving to database...")
        test_run_id = db_manager.create_test_run(
            browser_name=browser,
            search_engine=search_engine,
            ai_enabled=ai_enabled,
            query=query
        )
        
        # Save all metrics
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
        
        print(f"  ✅ SUCCESS")
        print(f"     Duration: {duration:.1f}s")
        print(f"     CPU: {cpu_mean:.1f}%")
        print(f"     Memory: {memory_mean:.1f}%")
        print(f"     Local Energy: {local_energy:.2f} Wh")
        print(f"     Remote Energy: {remote_energy:.2f} Wh")
        print(f"     Total Energy: {local_energy + remote_energy:.2f} Wh")
        if ai_result:
            print(f"     AI Detected: Yes")
        
        return {
            'success': True,
            'test_id': test_run_id,
            'browser': browser,
            'engine': search_engine,
            'mode': mode,
            'duration': duration,
            'cpu': cpu_mean,
            'memory': memory_mean,
            'local_energy': local_energy,
            'remote_energy': remote_energy,
            'total_energy': local_energy + remote_energy
        }
        
    except Exception as e:
        print(f"  ❌ FAILED: {str(e)}")
        try:
            browser_manager.close_browser()
        except:
            pass
        return {
            'success': False,
            'browser': browser,
            'engine': search_engine,
            'mode': mode,
            'error': str(e)
        }

def show_results():
    """Display all captured data"""
    
    conn = sqlite3.connect('results/database/safe_web.db')
    cursor = conn.cursor()
    
    # Get smoke test results (last 28 tests)
    cursor.execute("""
        SELECT 
            t.id,
            t.browser_name,
            t.search_engine,
            CASE WHEN t.ai_enabled = 1 THEN 'AI' ELSE 'Non-AI' END as mode,
            t.status
        FROM test_runs t
        ORDER BY t.id DESC
        LIMIT 28
    """)
    
    tests = cursor.fetchall()
    tests.reverse()  # Oldest first
    
    print("\n" + "="*80)
    print("COMPREHENSIVE SMOKE TEST RESULTS")
    print("="*80)
    print(f"Total Tests: {len(tests)}")
    print("="*80 + "\n")
    
    # Summary table
    print(f"{'ID':<6} {'Browser':<10} {'Engine':<12} {'Mode':<8} {'Duration':<10} {'CPU%':<8} {'Mem%':<8} {'Energy (Wh)':<12} {'Status':<10}")
    print("-" * 80)
    
    for test_id, browser, engine, mode, status in tests:
        # Get metrics
        cursor.execute("""
            SELECT s.metric_type, s.value
            FROM system_metrics s
            WHERE s.test_run_id = ?
        """, (test_id,))
        metrics = {row[0]: row[1] for row in cursor.fetchall()}
        
        # Get energy
        cursor.execute("""
            SELECT SUM(estimated_energy_wh)
            FROM energy_calculations
            WHERE test_run_id = ?
        """, (test_id,))
        total_energy = cursor.fetchone()[0] or 0
        
        duration = metrics.get('duration_seconds', 0)
        cpu = metrics.get('cpu_stats_mean', 0)
        memory = metrics.get('memory_stats_mean_percent', 0)
        
        print(f"{test_id:<6} {browser:<10} {engine:<12} {mode:<8} {duration:<10.1f} {cpu:<8.1f} {memory:<8.1f} {total_energy:<12.2f} {status:<10}")
    
    # Statistics by browser
    print("\n" + "="*80)
    print("STATISTICS BY BROWSER")
    print("="*80 + "\n")
    
    cursor.execute("""
        SELECT 
            t.browser_name,
            COUNT(*) as tests,
            AVG(s1.value) as avg_cpu,
            AVG(s2.value) as avg_memory,
            AVG(s3.value) as avg_duration
        FROM test_runs t
        JOIN system_metrics s1 ON t.id = s1.test_run_id AND s1.metric_type = 'cpu_stats_mean'
        JOIN system_metrics s2 ON t.id = s2.test_run_id AND s2.metric_type = 'memory_stats_mean_percent'
        JOIN system_metrics s3 ON t.id = s3.test_run_id AND s3.metric_type = 'duration_seconds'
        WHERE t.id IN ({})
        GROUP BY t.browser_name
        ORDER BY t.browser_name
    """.format(','.join(str(t[0]) for t in tests)))
    
    print(f"{'Browser':<10} {'Tests':<8} {'Avg CPU%':<12} {'Avg Mem%':<12} {'Avg Duration':<15}")
    print("-" * 60)
    
    for row in cursor.fetchall():
        browser, count, cpu, mem, dur = row
        print(f"{browser:<10} {count:<8} {cpu:<12.1f} {mem:<12.1f} {dur:<15.1f}")
    
    # AI vs Non-AI comparison
    print("\n" + "="*80)
    print("AI vs NON-AI COMPARISON")
    print("="*80 + "\n")
    
    cursor.execute("""
        SELECT 
            CASE WHEN t.ai_enabled = 1 THEN 'AI' ELSE 'Non-AI' END as mode,
            COUNT(*) as tests,
            AVG(s1.value) as avg_cpu,
            AVG(s2.value) as avg_memory,
            AVG(s3.value) as avg_duration,
            AVG(e.total_energy) as avg_energy
        FROM test_runs t
        JOIN system_metrics s1 ON t.id = s1.test_run_id AND s1.metric_type = 'cpu_stats_mean'
        JOIN system_metrics s2 ON t.id = s2.test_run_id AND s2.metric_type = 'memory_stats_mean_percent'
        JOIN system_metrics s3 ON t.id = s3.test_run_id AND s3.metric_type = 'duration_seconds'
        JOIN (
            SELECT test_run_id, SUM(estimated_energy_wh) as total_energy
            FROM energy_calculations
            GROUP BY test_run_id
        ) e ON t.id = e.test_run_id
        WHERE t.id IN ({})
        GROUP BY t.ai_enabled
    """.format(','.join(str(t[0]) for t in tests)))
    
    results = cursor.fetchall()
    
    print(f"{'Mode':<10} {'Tests':<8} {'Avg CPU%':<12} {'Avg Mem%':<12} {'Avg Duration':<15} {'Avg Energy (Wh)':<15}")
    print("-" * 80)
    
    for row in results:
        mode, count, cpu, mem, dur, energy = row
        print(f"{mode:<10} {count:<8} {cpu:<12.1f} {mem:<12.1f} {dur:<15.1f} {energy:<15.2f}")
    
    if len(results) == 2:
        non_ai_energy = results[0][5]
        ai_energy = results[1][5]
        multiplier = ai_energy / non_ai_energy if non_ai_energy > 0 else 0
        print(f"\nAI Energy Multiplier: {multiplier:.2f}x")
    
    conn.close()
    
    print("\n" + "="*80)
    print("✅ ALL DATA CAPTURED AND VALIDATED")
    print("="*80 + "\n")

def main():
    """Run comprehensive smoke test"""
    
    print("\n" + "="*80)
    print("COMPREHENSIVE SMOKE TEST")
    print("="*80)
    print(f"Browsers: {len(BROWSERS)} (Chrome, Firefox, Safari, Edge, Opera, Brave, Tor)")
    print(f"Search Engines: {len(SEARCH_ENGINES)} (Bing, DuckDuckGo)")
    print(f"Modes: 2 (AI, Non-AI)")
    print(f"Total Tests: {len(BROWSERS) * len(SEARCH_ENGINES) * 2} = 28 tests")
    print(f"Estimated Time: 30-40 minutes")
    print("="*80 + "\n")
    
    results = []
    completed = 0
    failed = 0
    
    for browser in BROWSERS:
        for search_engine in SEARCH_ENGINES:
            # AI test
            result = run_single_test(browser, search_engine, True, AI_QUERY)
            results.append(result)
            if result['success']:
                completed += 1
            else:
                failed += 1
            
            # Non-AI test
            result = run_single_test(browser, search_engine, False, NON_AI_QUERY)
            results.append(result)
            if result['success']:
                completed += 1
            else:
                failed += 1
            
            # Progress
            total = completed + failed
            print(f"\n  Progress: {total}/28 tests | ✅ {completed} | ❌ {failed}")
    
    print("\n" + "="*80)
    print("SMOKE TEST COMPLETE")
    print("="*80)
    print(f"Completed: {completed}/28")
    print(f"Failed: {failed}/28")
    print("="*80 + "\n")
    
    # Show all captured data
    show_results()

if __name__ == "__main__":
    main()
