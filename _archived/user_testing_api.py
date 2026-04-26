"""
User Testing Feature for SAFE-Web Dashboard
Allows users to run browser tests on their own machines
"""

from flask import Flask, request, jsonify
import subprocess
import json
import os

# Add to your existing app.py

@app.route('/api/run-user-test', methods=['POST'])
def run_user_test():
    """
    Endpoint for users to run tests on their own machine
    """
    data = request.json
    browser = data.get('browser')
    search_engine = data.get('search_engine')
    ai_enabled = data.get('ai_enabled', False)
    query = data.get('query', 'test query')
    
    # Validate inputs
    valid_browsers = ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor']
    valid_engines = ['google', 'bing', 'duckduckgo', 'yahoo']
    
    if browser not in valid_browsers or search_engine not in valid_engines:
        return jsonify({'error': 'Invalid browser or search engine'}), 400
    
    try:
        # Run single test
        result = subprocess.run([
            'python3', 'run_single_user_test.py',
            '--browser', browser,
            '--engine', search_engine,
            '--ai', str(ai_enabled),
            '--query', query
        ], capture_output=True, text=True, timeout=120)
        
        if result.returncode == 0:
            # Parse results
            test_results = json.loads(result.stdout)
            return jsonify({
                'success': True,
                'results': test_results,
                'message': 'Test completed successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': result.stderr
            }), 500
            
    except subprocess.TimeoutExpired:
        return jsonify({
            'success': False,
            'error': 'Test timed out after 120 seconds'
        }), 408
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/compare-with-research', methods=['POST'])
def compare_with_research():
    """
    Compare user's test results with research data
    """
    data = request.json
    user_energy = data.get('energy')
    browser = data.get('browser')
    search_engine = data.get('search_engine')
    ai_enabled = data.get('ai_enabled')
    
    # Get research data from database
    research_avg = get_research_average(browser, search_engine, ai_enabled)
    
    comparison = {
        'user_result': user_energy,
        'research_average': research_avg,
        'difference_percent': ((user_energy - research_avg) / research_avg) * 100,
        'interpretation': 'Your system uses more energy' if user_energy > research_avg else 'Your system uses less energy'
    }
    
    return jsonify(comparison)


def get_research_average(browser, search_engine, ai_enabled):
    """Get average from research data"""
    conn = sqlite3.connect('results/database/safe_web.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT AVG(ec.estimated_energy_wh)
        FROM test_runs tr
        JOIN energy_calculations ec ON tr.id = ec.test_run_id
        WHERE tr.browser_name = ?
        AND tr.search_engine = ?
        AND tr.ai_enabled = ?
        AND tr.id >= 1331
    """, (browser, search_engine, ai_enabled))
    
    result = cursor.fetchone()[0]
    conn.close()
    
    return result or 0
