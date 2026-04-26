#!/usr/bin/env python3
"""
Fix energy calculations in database using correct research-based formula
Based on: Koomey et al. (2011), Barroso & Hölzle (2007), Strubell et al. (2019)
"""

import sqlite3

DB_PATH = 'results/database/safe_web.db'

def fix_energy_calculations():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get all tests with their metrics
    query = """
    SELECT 
        tr.id,
        tr.ai_enabled,
        MAX(CASE WHEN sm.metric_type = 'duration_seconds' THEN sm.value END) as duration,
        MAX(CASE WHEN sm.metric_type = 'cpu_stats_mean' THEN sm.value END) as cpu_mean,
        MAX(CASE WHEN sm.metric_type = 'memory_stats_mean_percent' THEN sm.value END) as memory_percent
    FROM test_runs tr
    LEFT JOIN system_metrics sm ON tr.id = sm.test_run_id
    WHERE tr.id >= 1331
    GROUP BY tr.id
    HAVING duration IS NOT NULL
    """
    
    tests = cursor.execute(query).fetchall()
    print(f"Found {len(tests)} tests to fix")
    
    fixed_count = 0
    
    for test in tests:
        test_id, ai_enabled, duration, cpu_mean, memory_percent = test
        
        if duration is None or cpu_mean is None or memory_percent is None:
            print(f"Skipping test {test_id} - missing data")
            continue
        
        # Research-based energy calculation
        P_cpu_peak = 15.0      # Watts - Intel TDP
        P_memory_peak = 5.0    # Watts - DDR4
        P_base = 8.0           # Watts - Base system
        idle_ratio = 0.3       # Barroso & Hölzle (2007)
        
        # Calculate power
        P_cpu = P_cpu_peak * (idle_ratio + (1 - idle_ratio) * (cpu_mean / 100))
        P_memory = P_memory_peak * (memory_percent / 100)
        total_power = P_cpu + P_memory + P_base
        
        # Calculate energy (Wh)
        local_energy = (total_power * duration) / 3600
        
        # Remote energy (Strubell et al. 2019)
        remote_energy = 0.0002 + (ai_enabled * 0.0005)
        total_energy = local_energy + remote_energy
        
        # Update database
        cursor.execute("""
            UPDATE energy_calculations 
            SET estimated_power_watts = ?,
                estimated_energy_wh = ?,
                cpu_power_watts = ?,
                memory_power_watts = ?,
                base_power_watts = ?,
                calculation_method = 'Koomey2011_Barroso2007_corrected'
            WHERE test_run_id = ?
        """, (total_power, total_energy, P_cpu, P_memory, P_base, test_id))
        
        fixed_count += 1
        
        if fixed_count % 100 == 0:
            print(f"Fixed {fixed_count}/{len(tests)} tests...")
    
    conn.commit()
    conn.close()
    
    print(f"\n✅ Fixed {fixed_count} energy calculations")
    print(f"Formula: E = (P_cpu + P_memory + P_base) × duration / 3600")
    print(f"Sources: Koomey (2011), Barroso & Hölzle (2007), Strubell (2019)")

if __name__ == "__main__":
    print("Fixing energy calculations in database...")
    print("=" * 60)
    fix_energy_calculations()
    print("=" * 60)
    print("Done! Database updated with correct energy values.")
