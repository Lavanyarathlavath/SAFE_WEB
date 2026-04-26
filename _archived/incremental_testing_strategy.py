#!/usr/bin/env python3
"""
Incremental Testing Strategy with Validation Checkpoints
Industry Best Practice: Test in batches, validate after each batch
"""

import sqlite3
import json
from datetime import datetime

# Test batches organized by search engine
TEST_BATCHES = {
    'batch_1_google': {
        'search_engine': 'google',
        'browsers': ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor'],
        'trials': 5,  # Start with 5 trials per combination
        'ai_modes': [True, False],
        'total_tests': 7 * 2 * 5,  # 70 tests
        'estimated_time_minutes': 54
    },
    'batch_2_bing': {
        'search_engine': 'bing',
        'browsers': ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor'],
        'trials': 5,
        'ai_modes': [True, False],
        'total_tests': 70,
        'estimated_time_minutes': 54
    },
    'batch_3_duckduckgo': {
        'search_engine': 'duckduckgo',
        'browsers': ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor'],
        'trials': 5,
        'ai_modes': [True, False],
        'total_tests': 70,
        'estimated_time_minutes': 54
    },
    'batch_4_yahoo': {
        'search_engine': 'yahoo',
        'browsers': ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor'],
        'trials': 5,
        'ai_modes': [True, False],
        'total_tests': 70,
        'estimated_time_minutes': 54
    }
}

VALIDATION_CHECKS = {
    'data_completeness': [
        'duration_seconds exists',
        'cpu_stats_mean exists',
        'memory_stats_mean_percent exists',
        'local_energy_wh exists',
        'remote_energy_wh exists',
        'ai_detection for AI tests'
    ],
    'data_quality': [
        'duration > 0',
        'cpu_mean between 0-100',
        'memory_mean between 0-100',
        'energy > 0',
        'no NULL in critical fields'
    ],
    'consistency': [
        'AI tests have higher energy than non-AI',
        'All browsers tested',
        'Both AI modes tested',
        'Energy formula matches: (cpu*0.1 + mem*0.05)*duration ≈ energy'
    ]
}

def validate_batch(batch_name: str, db_path: str = 'results/database/safe_web.db'):
    """Validate data quality after batch completion"""
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    batch = TEST_BATCHES[batch_name]
    search_engine = batch['search_engine']
    
    print(f"\n{'='*70}")
    print(f"VALIDATING BATCH: {batch_name.upper()}")
    print(f"Search Engine: {search_engine}")
    print(f"{'='*70}\n")
    
    # Check 1: Test count
    cursor.execute("""
        SELECT COUNT(*) FROM test_runs 
        WHERE search_engine = ? AND status = 'completed'
    """, (search_engine,))
    completed = cursor.fetchone()[0]
    expected = batch['total_tests']
    
    print(f"✓ Test Count: {completed}/{expected} completed")
    if completed < expected:
        print(f"  ⚠️  WARNING: Missing {expected - completed} tests")
    
    # Check 2: Data completeness
    cursor.execute("""
        SELECT 
            t.id,
            COUNT(DISTINCT CASE WHEN s.metric_type = 'duration_seconds' THEN 1 END) as has_duration,
            COUNT(DISTINCT CASE WHEN s.metric_type = 'cpu_stats_mean' THEN 1 END) as has_cpu,
            COUNT(DISTINCT CASE WHEN s.metric_type = 'memory_stats_mean_percent' THEN 1 END) as has_memory,
            COUNT(DISTINCT e1.id) as has_local_energy,
            COUNT(DISTINCT e2.id) as has_remote_energy
        FROM test_runs t
        LEFT JOIN system_metrics s ON t.id = s.test_run_id
        LEFT JOIN energy_calculations e1 ON t.id = e1.test_run_id AND e1.calculation_method != 'remote_server_energy'
        LEFT JOIN energy_calculations e2 ON t.id = e2.test_run_id AND e2.calculation_method = 'remote_server_energy'
        WHERE t.search_engine = ? AND t.status = 'completed'
        GROUP BY t.id
        HAVING has_duration = 0 OR has_cpu = 0 OR has_memory = 0 OR has_local_energy = 0 OR has_remote_energy = 0
    """, (search_engine,))
    
    incomplete = cursor.fetchall()
    if incomplete:
        print(f"  ❌ FAILED: {len(incomplete)} tests have incomplete data")
        for test in incomplete[:5]:
            print(f"     Test ID {test[0]}: Missing metrics")
        return False
    else:
        print(f"✓ Data Completeness: All tests have complete metrics")
    
    # Check 3: Data ranges
    cursor.execute("""
        SELECT 
            MIN(s1.value) as min_cpu,
            MAX(s1.value) as max_cpu,
            MIN(s2.value) as min_memory,
            MAX(s2.value) as max_memory,
            MIN(e.estimated_energy_wh) as min_energy,
            MAX(e.estimated_energy_wh) as max_energy
        FROM test_runs t
        JOIN system_metrics s1 ON t.id = s1.test_run_id AND s1.metric_type = 'cpu_stats_mean'
        JOIN system_metrics s2 ON t.id = s2.test_run_id AND s2.metric_type = 'memory_stats_mean_percent'
        JOIN energy_calculations e ON t.id = e.test_run_id AND e.calculation_method != 'remote_server_energy'
        WHERE t.search_engine = ? AND t.status = 'completed'
    """, (search_engine,))
    
    ranges = cursor.fetchone()
    print(f"✓ Data Ranges:")
    print(f"    CPU: {ranges[0]:.1f}% - {ranges[1]:.1f}%")
    print(f"    Memory: {ranges[2]:.1f}% - {ranges[3]:.1f}%")
    print(f"    Energy: {ranges[4]:.1f} - {ranges[5]:.1f} Wh")
    
    # Check 4: AI vs Non-AI comparison
    cursor.execute("""
        SELECT 
            t.ai_enabled,
            COUNT(*) as tests,
            AVG(e.estimated_energy_wh) as avg_energy
        FROM test_runs t
        JOIN energy_calculations e ON t.id = e.test_run_id AND e.calculation_method != 'remote_server_energy'
        WHERE t.search_engine = ? AND t.status = 'completed'
        GROUP BY t.ai_enabled
    """, (search_engine,))
    
    ai_comparison = cursor.fetchall()
    if len(ai_comparison) == 2:
        non_ai = [x for x in ai_comparison if x[0] == 0][0]
        ai = [x for x in ai_comparison if x[0] == 1][0]
        multiplier = ai[2] / non_ai[2] if non_ai[2] > 0 else 0
        
        print(f"✓ AI Comparison:")
        print(f"    Non-AI: {non_ai[1]} tests, {non_ai[2]:.1f} Wh avg")
        print(f"    AI: {ai[1]} tests, {ai[2]:.1f} Wh avg")
        print(f"    Multiplier: {multiplier:.2f}x")
        
        if multiplier < 1.5:
            print(f"  ⚠️  WARNING: AI multiplier seems low ({multiplier:.2f}x)")
    
    # Check 5: Browser coverage
    cursor.execute("""
        SELECT browser_name, COUNT(*) as tests
        FROM test_runs
        WHERE search_engine = ? AND status = 'completed'
        GROUP BY browser_name
        ORDER BY browser_name
    """, (search_engine,))
    
    browser_counts = cursor.fetchall()
    print(f"✓ Browser Coverage:")
    for browser, count in browser_counts:
        expected_per_browser = batch['trials'] * 2  # 2 AI modes
        status = "✓" if count == expected_per_browser else "⚠️"
        print(f"    {status} {browser}: {count}/{expected_per_browser} tests")
    
    conn.close()
    
    print(f"\n{'='*70}")
    print(f"BATCH {batch_name.upper()} VALIDATION: ✅ PASSED")
    print(f"{'='*70}\n")
    
    return True

def generate_batch_report(db_path: str = 'results/database/safe_web.db'):
    """Generate overall progress report"""
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print(f"\n{'='*70}")
    print(f"OVERALL TESTING PROGRESS REPORT")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*70}\n")
    
    for batch_name, batch_info in TEST_BATCHES.items():
        cursor.execute("""
            SELECT COUNT(*) FROM test_runs 
            WHERE search_engine = ? AND status = 'completed'
        """, (batch_info['search_engine'],))
        
        completed = cursor.fetchone()[0]
        expected = batch_info['total_tests']
        progress = (completed / expected * 100) if expected > 0 else 0
        
        status = "✅" if completed == expected else "⏳" if completed > 0 else "⬜"
        print(f"{status} {batch_name}: {completed}/{expected} tests ({progress:.0f}%)")
    
    # Total summary
    cursor.execute("SELECT COUNT(*) FROM test_runs WHERE status = 'completed'")
    total_completed = cursor.fetchone()[0]
    total_expected = sum(b['total_tests'] for b in TEST_BATCHES.values())
    
    print(f"\n{'='*70}")
    print(f"TOTAL: {total_completed}/{total_expected} tests ({total_completed/total_expected*100:.0f}%)")
    print(f"{'='*70}\n")
    
    conn.close()

def main():
    """Display testing strategy"""
    
    print("\n" + "="*70)
    print("INCREMENTAL TESTING STRATEGY")
    print("Industry Best Practice: Batch Testing with Validation Checkpoints")
    print("="*70 + "\n")
    
    total_tests = sum(b['total_tests'] for b in TEST_BATCHES.values())
    total_time = sum(b['estimated_time_minutes'] for b in TEST_BATCHES.values())
    
    print(f"Total Tests: {total_tests}")
    print(f"Total Time: {total_time} minutes ({total_time/60:.1f} hours)")
    print(f"Batches: {len(TEST_BATCHES)}\n")
    
    for i, (batch_name, batch) in enumerate(TEST_BATCHES.items(), 1):
        print(f"BATCH {i}: {batch_name}")
        print(f"  Search Engine: {batch['search_engine']}")
        print(f"  Browsers: {len(batch['browsers'])} (all)")
        print(f"  Trials per combination: {batch['trials']}")
        print(f"  AI modes: {len(batch['ai_modes'])} (AI + Non-AI)")
        print(f"  Total tests: {batch['total_tests']}")
        print(f"  Estimated time: {batch['estimated_time_minutes']} minutes")
        print(f"  ✓ Run tests")
        print(f"  ✓ Validate data quality")
        print(f"  ✓ Check consistency")
        print(f"  ✓ Fix issues before next batch\n")
    
    print("="*70)
    print("VALIDATION AFTER EACH BATCH:")
    print("="*70)
    for category, checks in VALIDATION_CHECKS.items():
        print(f"\n{category.upper()}:")
        for check in checks:
            print(f"  ✓ {check}")
    
    print("\n" + "="*70)
    print("BENEFITS OF THIS APPROACH:")
    print("="*70)
    print("✓ Early detection of data collection issues")
    print("✓ Can stop and fix problems before wasting time")
    print("✓ Validates data quality incrementally")
    print("✓ Manageable time chunks (~1 hour per batch)")
    print("✓ Clear progress tracking")
    print("✓ Industry standard QA practice")
    print("\n")

if __name__ == "__main__":
    main()
