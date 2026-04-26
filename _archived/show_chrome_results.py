#!/usr/bin/env python3
"""
Display Chrome Test Results
Shows all captured metrics per requirements
"""

import sqlite3
import sys

def show_chrome_results():
    conn = sqlite3.connect('results/database/safe_web.db')
    cursor = conn.cursor()
    
    # Get Chrome tests
    cursor.execute("""
        SELECT COUNT(*) FROM test_runs 
        WHERE browser_name = 'chrome' 
        AND id > (SELECT COALESCE(MAX(id), 0) FROM test_runs WHERE browser_name != 'chrome' OR browser_name IS NULL)
    """)
    
    # Get latest Chrome tests
    cursor.execute("""
        SELECT 
            search_engine,
            CASE WHEN ai_enabled = 1 THEN 'AI' ELSE 'Non-AI' END as mode,
            COUNT(*) as tests,
            ROUND(AVG(s1.value), 2) as avg_duration,
            ROUND(AVG(s2.value), 2) as avg_cpu,
            ROUND(AVG(s3.value), 2) as avg_memory,
            ROUND(AVG(e1.estimated_energy_wh), 2) as avg_local_energy,
            ROUND(AVG(e2.estimated_energy_wh), 4) as avg_remote_energy
        FROM test_runs t
        JOIN system_metrics s1 ON t.id = s1.test_run_id AND s1.metric_type = 'duration_seconds'
        JOIN system_metrics s2 ON t.id = s2.test_run_id AND s2.metric_type = 'cpu_stats_mean'
        JOIN system_metrics s3 ON t.id = s3.test_run_id AND s3.metric_type = 'memory_stats_mean_percent'
        LEFT JOIN energy_calculations e1 ON t.id = e1.test_run_id AND e1.calculation_method LIKE '%measured%'
        LEFT JOIN energy_calculations e2 ON t.id = e2.test_run_id AND e2.calculation_method = 'remote_server_energy'
        WHERE t.browser_name = 'chrome'
        AND t.status = 'completed'
        GROUP BY search_engine, ai_enabled
        ORDER BY search_engine, ai_enabled
    """)
    
    results = cursor.fetchall()
    
    print("\n" + "="*100)
    print("CHROME BROWSER TEST RESULTS - ALL CAPTURED METRICS")
    print("="*100 + "\n")
    
    print(f"{'Engine':<12} {'Mode':<8} {'Tests':<7} {'Avg Duration':<13} {'Avg CPU%':<10} {'Avg Mem%':<10} {'Local Wh':<12} {'Remote Wh':<12}")
    print("-" * 100)
    
    for row in results:
        engine, mode, tests, dur, cpu, mem, local, remote = row
        print(f"{engine:<12} {mode:<8} {tests:<7} {dur:<13.1f} {cpu:<10.1f} {mem:<10.1f} {local:<12.2f} {remote or 0:<12.4f}")
    
    # Overall summary
    cursor.execute("""
        SELECT 
            COUNT(*) as total_tests,
            ROUND(AVG(s1.value), 2) as avg_duration,
            ROUND(AVG(s2.value), 2) as avg_cpu,
            ROUND(AVG(s3.value), 2) as avg_memory
        FROM test_runs t
        JOIN system_metrics s1 ON t.id = s1.test_run_id AND s1.metric_type = 'duration_seconds'
        JOIN system_metrics s2 ON t.id = s2.test_run_id AND s2.metric_type = 'cpu_stats_mean'
        JOIN system_metrics s3 ON t.id = s3.test_run_id AND s3.metric_type = 'memory_stats_mean_percent'
        WHERE t.browser_name = 'chrome' AND t.status = 'completed'
    """)
    
    total, avg_dur, avg_cpu, avg_mem = cursor.fetchone()
    
    print("\n" + "="*100)
    print(f"TOTAL CHROME TESTS: {total}")
    print(f"Average Duration: {avg_dur:.1f}s | Average CPU: {avg_cpu:.1f}% | Average Memory: {avg_mem:.1f}%")
    print("="*100 + "\n")
    
    # Export to CSV
    cursor.execute("""
        SELECT 
            t.id, t.search_engine, 
            CASE WHEN t.ai_enabled = 1 THEN 'AI' ELSE 'Non-AI' END as mode,
            t.query,
            ROUND(s1.value, 1) as duration_s,
            ROUND(s2.value, 1) as cpu_pct,
            ROUND(s3.value, 1) as mem_pct,
            ROUND(e1.estimated_energy_wh, 2) as local_wh,
            ROUND(e2.estimated_energy_wh, 4) as remote_wh
        FROM test_runs t
        JOIN system_metrics s1 ON t.id = s1.test_run_id AND s1.metric_type = 'duration_seconds'
        JOIN system_metrics s2 ON t.id = s2.test_run_id AND s2.metric_type = 'cpu_stats_mean'
        JOIN system_metrics s3 ON t.id = s3.test_run_id AND s3.metric_type = 'memory_stats_mean_percent'
        LEFT JOIN energy_calculations e1 ON t.id = e1.test_run_id AND e1.calculation_method LIKE '%measured%'
        LEFT JOIN energy_calculations e2 ON t.id = e2.test_run_id AND e2.calculation_method = 'remote_server_energy'
        WHERE t.browser_name = 'chrome' AND t.status = 'completed'
        ORDER BY t.id
    """)
    
    import csv
    with open('/Users/lavanya/Desktop/chrome_test_results.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['test_id', 'search_engine', 'mode', 'query', 'duration_s', 'cpu_pct', 'mem_pct', 'local_wh', 'remote_wh'])
        writer.writerows(cursor.fetchall())
    
    print("✅ Results exported to: ~/Desktop/chrome_test_results.csv\n")
    
    conn.close()

if __name__ == "__main__":
    show_chrome_results()
