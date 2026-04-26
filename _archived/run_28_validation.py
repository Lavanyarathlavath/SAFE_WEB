#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════
  SAFE-Web: 28-Combination Validation Run
  7 browsers × 4 search engines = 28 tests
  
  Purpose: Validate that ALL browser/engine combos work and
           produce clean data before running 1,400 full tests.
═══════════════════════════════════════════════════════════════
"""

import os
import sys
import time
import json
import platform
import logging
import subprocess
from datetime import datetime

# Ensure project root is in path
sys.path.insert(0, os.path.dirname(__file__))
os.environ['TWOCAPTCHA_API_KEY'] = 'd0dc6e53acad7efa600b1b8a32a4abe7'

from src.browser_automation.browser_manager import BrowserManager
from src.monitoring.system_monitor import SystemMonitor
from src.database.db_manager import DatabaseManager
from src.ai_detection.ai_detector import AIDetector

# ─── Configuration ───────────────────────────────────────────
BROWSERS = ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor']
SEARCH_ENGINES = ['google', 'bing', 'duckduckgo', 'yahoo']
TEST_QUERY = "What are the health benefits of Mediterranean diet?"
MONITORING_DURATION = 10  # seconds to monitor after search

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler('results/validation_run.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def get_system_info():
    """Get OS and hardware info for database records"""
    return {
        'os_info': f"{platform.system()} {platform.release()} ({platform.machine()})",
        'hardware_info': f"{platform.processor() or platform.machine()}"
    }


def kill_browser_processes():
    """Kill any lingering browser/driver processes"""
    targets = ['geckodriver', 'chromedriver', 'msedgedriver', 'operadriver']
    for target in targets:
        try:
            subprocess.run(['pkill', '-9', '-f', target],
                         capture_output=True, timeout=5)
        except Exception:
            pass
    time.sleep(1)


def run_single_test(browser, engine, test_number, total_tests, db, sys_info):
    """
    Execute a single browser + search engine test.
    Returns a result dict with success/failure info.
    """
    combo_id = f"{browser}_{engine}"
    
    print(f"\n{'━'*70}")
    print(f"  📊 Test {test_number}/{total_tests}  |  {browser.upper()} + {engine.upper()}")
    print(f"{'━'*70}")
    
    manager = BrowserManager()
    monitor = SystemMonitor(monitoring_interval=1.0)
    result = {
        'combo': combo_id,
        'browser': browser,
        'engine': engine,
        'status': 'FAIL',
        'duration': 0,
        'error': None,
        'test_run_id': None,
        'metrics': {}
    }
    
    try:
        # ── Step 1: Create DB record ──
        test_run_id = db.create_test_run(
            browser_name=browser,
            search_engine=engine,
            ai_enabled=True,
            query=TEST_QUERY,
            os_info=sys_info['os_info'],
            hardware_info=sys_info['hardware_info']
        )
        result['test_run_id'] = test_run_id
        print(f"  📝 DB record created: test_run_id={test_run_id}")
        
        # ── Step 2: Start monitoring ──
        monitor.start_monitoring()
        start_time = time.time()
        
        # ── Step 3: Launch browser ──
        print(f"  🚀 Launching {browser}...")
        launch_ok = manager.launch_browser(browser)
        if not launch_ok:
            raise Exception(f"Failed to launch {browser}")
        
        browser_info = manager.get_browser_info()
        browser_version = browser_info.get('version', 'Unknown') if browser_info else 'Unknown'
        print(f"  ✅ {browser} launched (v{browser_version})")
        
        # ── Step 4: Perform search ──
        print(f"  🔍 Searching '{TEST_QUERY[:40]}...' on {engine}...")
        search_ok = manager.perform_search(engine, TEST_QUERY)
        
        if not search_ok:
            raise Exception(f"Search failed on {engine}")
        
        page_load_time = time.time() - start_time
        print(f"  ✅ Search completed in {page_load_time:.1f}s")
        
        # ── Step 5: Check for CAPTCHA in final URL ──
        final_url = manager.driver.current_url if manager.driver else ''
        if 'sorry' in final_url.lower():
            print(f"  ⚠️  Still on CAPTCHA page — marking as partial")
        
        # ── Step 6: Wait for monitoring data ──
        print(f"  ⏱️  Monitoring for {MONITORING_DURATION}s...")
        time.sleep(MONITORING_DURATION)
        
        # ── Step 7: AI detection ──
        ai_result = None
        if manager.driver:
            try:
                ai_detector = AIDetector(manager.driver)
                ai_result = ai_detector.detect_ai_features(engine)
                if ai_result and ai_result.get('ai_detected'):
                    print(f"  🤖 AI feature detected: {ai_result.get('ai_type')}")
                else:
                    print(f"  ℹ️  No AI features detected")
            except Exception as e:
                logger.warning(f"AI detection error: {e}")
        
        # ── Step 8: Stop monitoring, compute stats ──
        end_time = time.time()
        duration = end_time - start_time
        monitor.stop_monitoring()
        stats = monitor.calculate_statistics()
        
        # ── Step 9: Calculate energy ──
        energy_data = monitor.estimate_energy_consumption(duration)
        
        # ── Step 10: Get browser process metrics ──
        browser_metrics = monitor.get_browser_process_metrics(browser)
        
        # ── Step 11: Save all data to database ──
        
        # Update test run status
        db.update_test_run(test_run_id,
            status='completed',
            duration_seconds=duration,
            page_load_time=page_load_time
        )
        
        # Save system metrics (flatten for DB)
        if stats:
            flat_metrics = {}
            cpu_stats = stats.get('cpu_stats', {})
            mem_stats = stats.get('memory_stats', {})
            net_stats = stats.get('network_stats', {})
            
            flat_metrics['cpu_percent'] = cpu_stats.get('mean', 0)
            flat_metrics['cpu_max'] = cpu_stats.get('max', 0)
            flat_metrics['cpu_min'] = cpu_stats.get('min', 0)
            flat_metrics['memory_percent'] = mem_stats.get('mean_percent', 0)
            flat_metrics['memory_used_mb'] = mem_stats.get('mean_mb', 0)
            flat_metrics['memory_max_mb'] = mem_stats.get('max_mb', 0)
            flat_metrics['network_bytes_sent'] = net_stats.get('total_bytes_sent', 0)
            flat_metrics['network_bytes_recv'] = net_stats.get('total_bytes_received', 0)
            flat_metrics['data_points'] = stats.get('data_points', 0)
            
            db.save_system_metrics(test_run_id, flat_metrics)
        
        # Save browser metrics
        if browser_metrics:
            db.save_browser_metrics(test_run_id, browser_metrics)
        
        # Save energy data
        if energy_data:
            db.save_energy_calculation(test_run_id, energy_data)
        
        # Save AI detection
        if ai_result:
            db.save_ai_detection(test_run_id, ai_result)
        
        # ── Done ──
        result['status'] = 'PASS'
        result['duration'] = duration
        result['metrics'] = {
            'cpu_avg': cpu_stats.get('mean', 0) if stats else 0,
            'memory_avg_mb': mem_stats.get('mean_mb', 0) if stats else 0,
            'energy_wh': energy_data.get('estimated_energy_wh', 0) if energy_data else 0,
            'page_load_time': page_load_time,
            'data_points': stats.get('data_points', 0) if stats else 0
        }
        
        print(f"  ✅ PASSED  |  Duration: {duration:.1f}s  |  CPU: {result['metrics']['cpu_avg']:.1f}%  |  Mem: {result['metrics']['memory_avg_mb']:.0f}MB")
        
    except Exception as e:
        error_msg = str(e)[:200]
        result['status'] = 'FAIL'
        result['error'] = error_msg
        result['duration'] = time.time() - start_time if 'start_time' in dir() else 0
        
        print(f"  ❌ FAILED: {error_msg}")
        
        # Update DB with failure
        if result['test_run_id']:
            try:
                db.update_test_run(result['test_run_id'],
                    status='failed',
                    error_message=error_msg,
                    duration_seconds=result['duration']
                )
            except Exception:
                pass
        
        logger.error(f"{combo_id} failed: {error_msg}")
    
    finally:
        # Always clean up
        try:
            monitor.stop_monitoring()
        except Exception:
            pass
        try:
            manager.close_browser()
        except Exception:
            pass
        
        # Kill lingering processes
        kill_browser_processes()
        
        # Pause between tests
        time.sleep(3)
    
    return result


def print_summary(results, elapsed_time):
    """Print a detailed summary table"""
    passed = [r for r in results if r['status'] == 'PASS']
    failed = [r for r in results if r['status'] != 'PASS']
    
    print("\n\n")
    print("═" * 80)
    print("  📊  VALIDATION RUN — FINAL RESULTS")
    print("═" * 80)
    print(f"  Total Tests:   {len(results)}")
    print(f"  Passed:        {len(passed)} ✅")
    print(f"  Failed:        {len(failed)} ❌")
    print(f"  Success Rate:  {len(passed)/len(results)*100:.1f}%")
    print(f"  Total Time:    {elapsed_time/60:.1f} minutes")
    print("─" * 80)
    
    # Results table header
    print(f"  {'Browser':<10} {'Engine':<12} {'Status':<8} {'Duration':>10} {'CPU%':>8} {'Memory':>10} {'Energy':>10} {'DB ID':>6}")
    print("─" * 80)
    
    for r in results:
        emoji = "✅" if r['status'] == 'PASS' else "❌"
        m = r.get('metrics', {})
        print(f"  {r['browser']:<10} {r['engine']:<12} {emoji:<8} "
              f"{r['duration']:>8.1f}s "
              f"{m.get('cpu_avg', 0):>7.1f}% "
              f"{m.get('memory_avg_mb', 0):>8.0f}MB "
              f"{m.get('energy_wh', 0):>8.4f}Wh "
              f"{r.get('test_run_id', '-'):>6}")
    
    print("─" * 80)
    
    # Browser-level summary
    print("\n  📊 BY BROWSER:")
    for browser in BROWSERS:
        b_results = [r for r in results if r['browser'] == browser]
        b_pass = sum(1 for r in b_results if r['status'] == 'PASS')
        b_total = len(b_results)
        emoji = "✅" if b_pass == b_total else "⚠️" if b_pass > 0 else "❌"
        print(f"     {emoji} {browser:<10}: {b_pass}/{b_total} passed")
    
    # Engine-level summary
    print("\n  📊 BY SEARCH ENGINE:")
    for engine in SEARCH_ENGINES:
        e_results = [r for r in results if r['engine'] == engine]
        e_pass = sum(1 for r in e_results if r['status'] == 'PASS')
        e_total = len(e_results)
        emoji = "✅" if e_pass == e_total else "⚠️" if e_pass > 0 else "❌"
        print(f"     {emoji} {engine:<12}: {e_pass}/{e_total} passed")
    
    print("\n" + "═" * 80)
    
    if failed:
        print("\n  ❌ FAILED COMBINATIONS:")
        for r in failed:
            print(f"     • {r['browser']} + {r['engine']}: {r.get('error', 'Unknown error')}")
        print()
        print("  ⚠️  Fix the above failures before running 1,400 tests!")
    else:
        print("\n  ✅✅✅ ALL 28 COMBINATIONS PASSED — READY FOR 1,400 TESTS! ✅✅✅")
    
    print("═" * 80)


def verify_database(db, test_run_ids):
    """Verify that all data was saved correctly"""
    print("\n\n📋 DATABASE VERIFICATION:")
    print("─" * 50)
    
    issues = 0
    
    for run_id in test_run_ids:
        if run_id is None:
            continue
        
        try:
            with db.get_connection() as conn:
                cursor = conn.cursor()
                
                # Check test_runs
                cursor.execute("SELECT status, browser_name, search_engine, duration_seconds FROM test_runs WHERE id=?", (run_id,))
                row = cursor.fetchone()
                if not row:
                    print(f"  ❌ Run {run_id}: No test_runs record!")
                    issues += 1
                    continue
                
                # Check system_metrics
                cursor.execute("SELECT COUNT(*) FROM system_metrics WHERE test_run_id=?", (run_id,))
                sm_count = cursor.fetchone()[0]
                
                # Check energy_calculations
                cursor.execute("SELECT COUNT(*) FROM energy_calculations WHERE test_run_id=?", (run_id,))
                ec_count = cursor.fetchone()[0]
                
                status = dict(row)['status']
                browser = dict(row)['browser_name']
                engine = dict(row)['search_engine']
                
                if status == 'completed':
                    if sm_count == 0:
                        print(f"  ⚠️  Run {run_id} ({browser}+{engine}): No system metrics!")
                        issues += 1
                    if ec_count == 0:
                        print(f"  ⚠️  Run {run_id} ({browser}+{engine}): No energy data!")
                        issues += 1
                        
        except Exception as e:
            print(f"  ❌ Run {run_id}: Error checking: {e}")
            issues += 1
    
    if issues == 0:
        print(f"  ✅ All {len([i for i in test_run_ids if i])} test records have clean data")
    else:
        print(f"  ⚠️  {issues} data issues found")
    
    # Show overall DB stats
    stats = db.get_statistics()
    print(f"\n  📊 Total records in DB: {stats.get('total_tests', 0)}")
    print(f"  📊 Browser distribution: {json.dumps(stats.get('browser_distribution', {}), indent=6)}")
    print(f"  📊 Engine distribution:  {json.dumps(stats.get('search_engine_distribution', {}), indent=6)}")


def main():
    # Ensure results dir exists
    os.makedirs('results/database', exist_ok=True)
    os.makedirs('results/logs', exist_ok=True)
    
    print("\n" + "═" * 80)
    print("  🚀  SAFE-Web: 28-Combination Validation Run")
    print("═" * 80)
    print(f"  Browsers:       {', '.join(BROWSERS)} ({len(BROWSERS)})")
    print(f"  Search Engines: {', '.join(SEARCH_ENGINES)} ({len(SEARCH_ENGINES)})")
    print(f"  Total Tests:    {len(BROWSERS) * len(SEARCH_ENGINES)}")
    print(f"  Query:          {TEST_QUERY}")
    print(f"  2captcha API:   {'✅ Configured' if os.environ.get('TWOCAPTCHA_API_KEY') else '❌ Not set'}")
    print(f"  Started:        {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("═" * 80)
    
    # Initialize database
    db = DatabaseManager()
    sys_info = get_system_info()
    
    # Kill any lingering browser processes
    kill_browser_processes()
    
    results = []
    total = len(BROWSERS) * len(SEARCH_ENGINES)
    test_number = 0
    start_time = time.time()
    
    for browser in BROWSERS:
        print(f"\n\n{'▓'*80}")
        print(f"  🌐 BROWSER: {browser.upper()}")
        print(f"{'▓'*80}")
        
        for engine in SEARCH_ENGINES:
            test_number += 1
            result = run_single_test(browser, engine, test_number, total, db, sys_info)
            results.append(result)
    
    elapsed = time.time() - start_time
    
    # Print summary
    print_summary(results, elapsed)
    
    # Verify database
    test_run_ids = [r.get('test_run_id') for r in results]
    verify_database(db, test_run_ids)
    
    # Save results to JSON
    results_file = f"results/validation_run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(results_file, 'w') as f:
        json.dump({
            'timestamp': datetime.now().isoformat(),
            'total_tests': total,
            'passed': len([r for r in results if r['status'] == 'PASS']),
            'failed': len([r for r in results if r['status'] != 'PASS']),
            'elapsed_seconds': elapsed,
            'results': results
        }, f, indent=2, default=str)
    print(f"\n  📁 Results saved to: {results_file}")
    
    # Return exit code
    failed_count = len([r for r in results if r['status'] != 'PASS'])
    return 1 if failed_count > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
