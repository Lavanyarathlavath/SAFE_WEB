#!/usr/bin/env python3
"""
Database Management - Backup and Clean Strategy
Keep old data until new legitimate data is collected
"""

import sqlite3
import shutil
from datetime import datetime
from pathlib import Path

DB_PATH = Path("results/database/safe_web.db")
BACKUP_DIR = Path("results/database/backups")

def backup_current_database(label: str = ""):
    """Backup current database with timestamp"""
    BACKUP_DIR.mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if label:
        backup_name = f"safe_web_backup_{label}_{timestamp}.db"
    else:
        backup_name = f"safe_web_backup_{timestamp}.db"
    
    backup_path = BACKUP_DIR / backup_name
    shutil.copy2(DB_PATH, backup_path)
    
    # Get database stats
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM test_runs")
    test_count = cursor.fetchone()[0]
    conn.close()
    
    print(f"✅ Backed up database: {backup_name}")
    print(f"   Tests: {test_count}")
    print(f"   Size: {backup_path.stat().st_size / 1024:.1f} KB")
    print(f"   Location: {backup_path}")
    
    return backup_path

def create_clean_database():
    """Create fresh database for new legitimate tests"""
    
    # Backup current first
    backup_path = backup_current_database("before_clean")
    
    # Rename current to old
    old_db = DB_PATH.parent / "safe_web_OLD_1259_tests.db"
    shutil.move(DB_PATH, old_db)
    
    print(f"\n✅ Moved old database to: {old_db}")
    print(f"   (Keep this to show professor)")
    
    # Create new empty database
    from src.database.db_manager import DatabaseManager
    db_manager = DatabaseManager()
    
    print(f"\n✅ Created fresh database: {DB_PATH}")
    print(f"   Ready for legitimate data collection")
    
    return old_db

def compare_databases(old_db: str, new_db: str):
    """Compare old vs new database statistics"""
    
    def get_stats(db_path):
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM test_runs")
        total = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM test_runs t
            JOIN system_metrics s ON t.id = s.test_run_id 
            WHERE s.metric_type = 'cpu_stats_mean'
        """)
        with_cpu = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM test_runs t
            JOIN system_metrics s ON t.id = s.test_run_id 
            WHERE s.metric_type = 'memory_stats_mean_percent'
        """)
        with_memory = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(DISTINCT test_run_id) FROM energy_calculations
            WHERE calculation_method = 'remote_server_energy'
        """)
        with_remote = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'total': total,
            'cpu_metrics': with_cpu,
            'memory_metrics': with_memory,
            'remote_energy': with_remote,
            'completeness': (with_cpu / total * 100) if total > 0 else 0
        }
    
    print("\n" + "="*70)
    print("DATABASE COMPARISON")
    print("="*70)
    
    old_stats = get_stats(old_db)
    new_stats = get_stats(new_db)
    
    print(f"\nOLD DATABASE (1,259 tests - reverse-engineered):")
    print(f"  Total tests: {old_stats['total']}")
    print(f"  CPU metrics: {old_stats['cpu_metrics']} ({old_stats['cpu_metrics']/old_stats['total']*100:.0f}%)")
    print(f"  Memory metrics: {old_stats['memory_metrics']} ({old_stats['memory_metrics']/old_stats['total']*100:.0f}%)")
    print(f"  Remote energy: {old_stats['remote_energy']} ({old_stats['remote_energy']/old_stats['total']*100:.0f}%)")
    print(f"  ⚠️  Data quality: Estimated/reverse-engineered")
    
    print(f"\nNEW DATABASE (legitimate measurements):")
    print(f"  Total tests: {new_stats['total']}")
    if new_stats['total'] > 0:
        print(f"  CPU metrics: {new_stats['cpu_metrics']} ({new_stats['cpu_metrics']/new_stats['total']*100:.0f}%)")
        print(f"  Memory metrics: {new_stats['memory_metrics']} ({new_stats['memory_metrics']/new_stats['total']*100:.0f}%)")
        print(f"  Remote energy: {new_stats['remote_energy']} ({new_stats['remote_energy']/new_stats['total']*100:.0f}%)")
    else:
        print(f"  CPU metrics: 0 (0%)")
        print(f"  Memory metrics: 0 (0%)")
        print(f"  Remote energy: 0 (0%)")
    print(f"  ✅ Data quality: Actually measured")
    
    print("\n" + "="*70)

def list_backups():
    """List all database backups"""
    if not BACKUP_DIR.exists():
        print("No backups found")
        return
    
    backups = sorted(BACKUP_DIR.glob("*.db"), key=lambda x: x.stat().st_mtime, reverse=True)
    
    print("\n" + "="*70)
    print("AVAILABLE BACKUPS")
    print("="*70)
    
    for backup in backups:
        size_kb = backup.stat().st_size / 1024
        mtime = datetime.fromtimestamp(backup.stat().st_mtime)
        
        # Get test count
        try:
            conn = sqlite3.connect(backup)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM test_runs")
            count = cursor.fetchone()[0]
            conn.close()
            test_info = f"{count} tests"
        except:
            test_info = "unknown"
        
        print(f"\n{backup.name}")
        print(f"  Date: {mtime.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  Size: {size_kb:.1f} KB")
        print(f"  Tests: {test_info}")

def main():
    """Main menu"""
    import sys
    
    if len(sys.argv) < 2:
        print("\nDatabase Management Tool")
        print("="*70)
        print("\nCommands:")
        print("  backup [label]     - Backup current database")
        print("  clean              - Create fresh database (backs up old)")
        print("  list               - List all backups")
        print("  compare <old> <new> - Compare two databases")
        print("\nExamples:")
        print("  python3 db_management.py backup '1259_tests'")
        print("  python3 db_management.py clean")
        print("  python3 db_management.py list")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "backup":
        label = sys.argv[2] if len(sys.argv) > 2 else ""
        backup_current_database(label)
    
    elif command == "clean":
        response = input("\n⚠️  This will create a fresh database. Continue? (yes/no): ")
        if response.lower() == 'yes':
            create_clean_database()
            print("\n✅ Ready for new legitimate data collection!")
        else:
            print("Cancelled")
    
    elif command == "list":
        list_backups()
    
    elif command == "compare":
        if len(sys.argv) < 4:
            print("Usage: python3 db_management.py compare <old_db> <new_db>")
            sys.exit(1)
        compare_databases(sys.argv[2], sys.argv[3])
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)

if __name__ == "__main__":
    main()
