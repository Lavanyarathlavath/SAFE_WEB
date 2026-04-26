"""
SAFE-Web Dashboard - Flask Web Application
Real-time monitoring and results dashboard
"""

from flask import Flask, render_template, jsonify, request
import sys
import json
from pathlib import Path
from datetime import datetime

# Add project paths
project_root = Path(__file__).parent
sys.path.append(str(project_root))
sys.path.append(str(project_root / "src" / "database"))

from src.database.db_manager import DatabaseManager

app = Flask(__name__)
db = DatabaseManager()

@app.route('/')
def dashboard():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/stats')
def get_stats():
    """API endpoint for dashboard statistics"""
    try:
        stats = db.get_statistics()
        
        # Get recent test results
        recent_tests = db.get_test_results()[:10]
        
        # Calculate success rate
        completed_tests = len([t for t in recent_tests if t['status'] == 'completed'])
        success_rate = (completed_tests / len(recent_tests) * 100) if recent_tests else 0
        
        return jsonify({
            'total_tests': stats.get('total_tests', 0),
            'success_rate': round(success_rate, 1),
            'browser_distribution': stats.get('browser_distribution', {}),
            'ai_distribution': stats.get('ai_distribution', {}),
            'recent_tests': recent_tests
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/tests')
def get_tests():
    """API endpoint for test results with filtering"""
    try:
        filters = {}
        if request.args.get('browser'):
            filters['browser_name'] = request.args.get('browser')
        if request.args.get('search_engine'):
            filters['search_engine'] = request.args.get('search_engine')
        
        tests = db.get_test_results(filters)
        return jsonify(tests)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/energy')
def get_energy_data():
    """API endpoint for energy consumption data"""
    try:
        with db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT tr.browser_name, AVG(ec.estimated_energy_wh) as avg_energy
                FROM test_runs tr
                JOIN energy_calculations ec ON tr.id = ec.test_run_id
                WHERE tr.status = 'completed'
                GROUP BY tr.browser_name
            ''')
            
            energy_data = [{'browser': row['browser_name'], 'energy': row['avg_energy']} 
                          for row in cursor.fetchall()]
            
        return jsonify(energy_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/performance')
def get_performance_data():
    """API endpoint for performance metrics"""
    try:
        with db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT tr.browser_name, tr.search_engine, tr.ai_enabled,
                       AVG(sm.value) as avg_cpu, tr.duration_seconds,
                       tr.timestamp
                FROM test_runs tr
                LEFT JOIN system_metrics sm ON tr.id = sm.test_run_id
                WHERE tr.status = 'completed' AND sm.metric_type = 'cpu_mean'
                GROUP BY tr.browser_name, tr.search_engine, tr.ai_enabled
                ORDER BY tr.timestamp DESC
                LIMIT 20
            ''')
            
            performance_data = []
            for row in cursor.fetchall():
                performance_data.append({
                    'browser': row['browser_name'],
                    'search_engine': row['search_engine'],
                    'ai_enabled': bool(row['ai_enabled']),
                    'cpu_usage': row['avg_cpu'],
                    'duration': row['duration_seconds'],
                    'timestamp': row['timestamp']
                })
            
        return jsonify(performance_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cpu_timeline')
def get_cpu_timeline():
    """API endpoint for CPU usage over time"""
    try:
        with db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT tr.browser_name, tr.timestamp, AVG(sm.value) as cpu_usage
                FROM test_runs tr
                JOIN system_metrics sm ON tr.id = sm.test_run_id
                WHERE tr.status = 'completed' AND sm.metric_type = 'cpu_mean'
                GROUP BY tr.browser_name, tr.timestamp
                ORDER BY tr.timestamp
            ''')
            
            timeline_data = []
            for row in cursor.fetchall():
                timeline_data.append({
                    'browser': row['browser_name'],
                    'timestamp': row['timestamp'],
                    'cpu_usage': row['cpu_usage']
                })
            
        return jsonify(timeline_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai_comparison')
def get_ai_comparison():
    """API endpoint for AI vs Non-AI performance comparison"""
    try:
        with db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT tr.browser_name, tr.ai_enabled,
                       AVG(sm.value) as avg_cpu,
                       AVG(tr.duration_seconds) as avg_duration,
                       AVG(ec.estimated_energy_wh) as avg_energy
                FROM test_runs tr
                LEFT JOIN system_metrics sm ON tr.id = sm.test_run_id AND sm.metric_type = 'cpu_mean'
                LEFT JOIN energy_calculations ec ON tr.id = ec.test_run_id
                WHERE tr.status = 'completed'
                GROUP BY tr.browser_name, tr.ai_enabled
                ORDER BY tr.browser_name, tr.ai_enabled
            ''')
            
            comparison_data = []
            for row in cursor.fetchall():
                comparison_data.append({
                    'browser': row['browser_name'],
                    'ai_enabled': bool(row['ai_enabled']),
                    'cpu_usage': row['avg_cpu'],
                    'duration': row['avg_duration'],
                    'energy': row['avg_energy']
                })
            
        return jsonify(comparison_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Starting SAFE-Web Dashboard...")
    print("📊 Dashboard available at: http://localhost:8080")
    print("🔄 Auto-refresh every 30 seconds")
    print("⏹️  Press Ctrl+C to stop")
    print("-" * 50)
    app.run(debug=True, host='0.0.0.0', port=8080)