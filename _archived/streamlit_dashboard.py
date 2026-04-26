import streamlit as st
import pandas as pd
import sys
import time
from datetime import datetime

# Add project path
sys.path.append('.')
from src.database.db_manager import DatabaseManager

# Page configuration
st.set_page_config(
    page_title="SAFE-Web Dashboard", 
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
    .status-success {
        color: #28a745;
        font-weight: bold;
    }
    .status-failed {
        color: #dc3545;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize database
@st.cache_resource
def get_database():
    return DatabaseManager()

# Load data with caching - shorter cache for real-time feel
@st.cache_data(ttl=5)
def load_dashboard_data():
    db = get_database()
    try:
        with db.get_connection() as conn:
            cursor = conn.cursor()
            
            # Get all test results - most recent first for real-time feel
            cursor.execute('''
                SELECT browser_name, search_engine, ai_enabled, status, 
                       duration_seconds, timestamp
                FROM test_runs 
                ORDER BY timestamp DESC
            ''')
            all_tests = [dict(row) for row in cursor.fetchall()]
            
            # Get browser summary
            cursor.execute('''
                SELECT browser_name, 
                       COUNT(*) as total_tests,
                       SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed_tests,
                       AVG(CASE WHEN status = 'completed' THEN duration_seconds END) as avg_duration
                FROM test_runs 
                GROUP BY browser_name
                ORDER BY total_tests DESC
            ''')
            browser_summary = [dict(row) for row in cursor.fetchall()]
            
            # Get search engine summary
            cursor.execute('''
                SELECT search_engine,
                       COUNT(*) as total_tests,
                       SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed_tests
                FROM test_runs 
                GROUP BY search_engine
                ORDER BY total_tests DESC
            ''')
            search_summary = [dict(row) for row in cursor.fetchall()]
            
            return all_tests, browser_summary, search_summary
            
    except Exception as e:
        st.error(f"Database connection error: {e}")
        return [], [], []

# Main dashboard
def main():
    # Header with real-time indicator
    st.markdown('<h1 class="main-header">🌐 SAFE-Web Browser Testing Dashboard</h1>', unsafe_allow_html=True)
    st.markdown("**📊 Real-time Data** - Showing most recent test results from database")
    
    # Load data
    all_tests, browser_summary, search_summary = load_dashboard_data()
    
    if not all_tests:
        st.warning("No test data found. Please run some tests first.")
        return
    
    # Create tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "🔍 Browser Comparison", "🌐 Search Engine Comparison", "📋 All Results"])
    
    with tab1:
        show_overview(all_tests, browser_summary, search_summary)
    
    with tab2:
        show_browser_comparison(all_tests, browser_summary)
    
    with tab3:
        show_search_comparison(all_tests, search_summary)
    
    with tab4:
        show_all_results(all_tests)

def show_overview(all_tests, browser_summary, search_summary):
    # Key metrics
    st.subheader("📊 Overview")
    col1, col2, col3, col4 = st.columns(4)
    
    total_tests = len(all_tests)
    completed_tests = len([t for t in all_tests if t['status'] == 'completed'])
    unique_browsers = len(set(t['browser_name'] for t in all_tests))
    success_rate = (completed_tests / total_tests * 100) if total_tests > 0 else 0
    
    with col1:
        st.metric("Total Tests", total_tests)
    with col2:
        st.metric("Completed Tests", completed_tests)
    with col3:
        st.metric("Browsers Tested", unique_browsers)
    with col4:
        st.metric("Success Rate", f"{success_rate:.1f}%")
    
    # Browser performance table
    st.subheader("🌐 Browser Performance")
    if browser_summary:
        browser_df = pd.DataFrame(browser_summary)
        browser_df['success_rate'] = (browser_df['completed_tests'] / browser_df['total_tests'] * 100).round(1)
        browser_df['avg_duration'] = browser_df['avg_duration'].round(2)
        
        browser_df = browser_df.rename(columns={
            'browser_name': 'Browser',
            'total_tests': 'Total Tests',
            'completed_tests': 'Completed',
            'success_rate': 'Success Rate (%)',
            'avg_duration': 'Avg Duration (sec)'
        })
        
        st.dataframe(browser_df, use_container_width=True, hide_index=True)

def show_browser_comparison(all_tests, browser_summary):
    st.subheader("🔍 Browser Comparison Tool")
    
    # Browser selection
    available_browsers = list(set(t['browser_name'] for t in all_tests))
    selected_browsers = st.multiselect("Select browsers to compare:", available_browsers, default=available_browsers[:3])
    
    if len(selected_browsers) < 2:
        st.info("Please select at least 2 browsers to compare")
        return
    
    # Filter data for selected browsers
    filtered_tests = [t for t in all_tests if t['browser_name'] in selected_browsers]
    
    # Comparison table
    comparison_data = []
    for browser in selected_browsers:
        browser_tests = [t for t in filtered_tests if t['browser_name'] == browser]
        completed = [t for t in browser_tests if t['status'] == 'completed']
        
        search_engines = list(set(t['search_engine'] for t in browser_tests))
        avg_duration = sum(t['duration_seconds'] for t in completed if t['duration_seconds']) / len(completed) if completed else 0
        
        comparison_data.append({
            'Browser': browser,
            'Total Tests': len(browser_tests),
            'Completed': len(completed),
            'Success Rate (%)': (len(completed) / len(browser_tests) * 100) if browser_tests else 0,
            'Avg Duration (sec)': round(avg_duration, 2),
            'Search Engines': ', '.join(search_engines)
        })
    
    comparison_df = pd.DataFrame(comparison_data)
    st.dataframe(comparison_df, use_container_width=True, hide_index=True)
    
    # Detailed breakdown by search engine
    st.subheader("Performance by Search Engine")
    for browser in selected_browsers:
        st.write(f"**{browser}:**")
        browser_tests = [t for t in filtered_tests if t['browser_name'] == browser]
        
        engine_data = {}
        for test in browser_tests:
            engine = test['search_engine']
            if engine not in engine_data:
                engine_data[engine] = {'total': 0, 'completed': 0, 'durations': []}
            
            engine_data[engine]['total'] += 1
            if test['status'] == 'completed':
                engine_data[engine]['completed'] += 1
                if test['duration_seconds']:
                    engine_data[engine]['durations'].append(test['duration_seconds'])
        
        for engine, data in engine_data.items():
            success_rate = (data['completed'] / data['total'] * 100) if data['total'] > 0 else 0
            avg_duration = sum(data['durations']) / len(data['durations']) if data['durations'] else 0
            st.write(f"  • {engine}: {data['completed']}/{data['total']} tests ({success_rate:.1f}%), avg {avg_duration:.2f}s")

def show_search_comparison(all_tests, search_summary):
    st.subheader("🌐 Search Engine Comparison Tool")
    
    # Search engine selection
    available_engines = list(set(t['search_engine'] for t in all_tests))
    selected_engines = st.multiselect("Select search engines to compare:", available_engines, default=available_engines)
    
    if len(selected_engines) < 2:
        st.info("Please select at least 2 search engines to compare")
        return
    
    # Filter data for selected engines
    filtered_tests = [t for t in all_tests if t['search_engine'] in selected_engines]
    
    # Comparison table
    comparison_data = []
    for engine in selected_engines:
        engine_tests = [t for t in filtered_tests if t['search_engine'] == engine]
        completed = [t for t in engine_tests if t['status'] == 'completed']
        
        browsers = list(set(t['browser_name'] for t in engine_tests))
        avg_duration = sum(t['duration_seconds'] for t in completed if t['duration_seconds']) / len(completed) if completed else 0
        
        comparison_data.append({
            'Search Engine': engine,
            'Total Tests': len(engine_tests),
            'Completed': len(completed),
            'Success Rate (%)': (len(completed) / len(engine_tests) * 100) if engine_tests else 0,
            'Avg Duration (sec)': round(avg_duration, 2),
            'Browsers': ', '.join(browsers)
        })
    
    comparison_df = pd.DataFrame(comparison_data)
    st.dataframe(comparison_df, use_container_width=True, hide_index=True)
    
    # Detailed breakdown by browser
    st.subheader("Performance by Browser")
    for engine in selected_engines:
        st.write(f"**{engine}:**")
        engine_tests = [t for t in filtered_tests if t['search_engine'] == engine]
        
        browser_data = {}
        for test in engine_tests:
            browser = test['browser_name']
            if browser not in browser_data:
                browser_data[browser] = {'total': 0, 'completed': 0, 'durations': []}
            
            browser_data[browser]['total'] += 1
            if test['status'] == 'completed':
                browser_data[browser]['completed'] += 1
                if test['duration_seconds']:
                    browser_data[browser]['durations'].append(test['duration_seconds'])
        
        for browser, data in browser_data.items():
            success_rate = (data['completed'] / data['total'] * 100) if data['total'] > 0 else 0
            avg_duration = sum(data['durations']) / len(data['durations']) if data['durations'] else 0
            st.write(f"  • {browser}: {data['completed']}/{data['total']} tests ({success_rate:.1f}%), avg {avg_duration:.2f}s")

def show_all_results(all_tests):
    # Recent test results
    st.subheader("📋 All Test Results")
    if all_tests:
        # Convert to DataFrame for better display
        df = pd.DataFrame(all_tests)
        
        # Format data
        df['ai_enabled'] = df['ai_enabled'].map({1: 'Yes', 0: 'No', True: 'Yes', False: 'No'})
        df['duration_seconds'] = df['duration_seconds'].round(2)
        df['timestamp'] = pd.to_datetime(df['timestamp']).dt.strftime('%m/%d %H:%M')
        
        # Rename columns
        df = df.rename(columns={
            'browser_name': 'Browser',
            'search_engine': 'Search Engine',
            'ai_enabled': 'AI Enabled',
            'status': 'Status',
            'duration_seconds': 'Duration (sec)',
            'timestamp': 'Time'
        })
        
        # Color code status - fix for newer pandas
        def highlight_status(val):
            if val == 'completed':
                return 'color: green'
            elif val == 'failed':
                return 'color: red'
            return ''
        
        styled_df = df.style.map(highlight_status, subset=['Status'])
        st.dataframe(styled_df, use_container_width=True, hide_index=True)

# Sidebar
def sidebar():
    st.sidebar.header("🎯 SAFE-Web Project")
    
    st.sidebar.markdown("**Browser Testing Tool**")
    st.sidebar.write("Testing safety, privacy & sustainability")
    
    st.sidebar.subheader("Browsers")
    st.sidebar.write("Chrome, Firefox, Safari, Edge, Opera, Brave, Tor")
    
    st.sidebar.subheader("Search Engines") 
    st.sidebar.write("Google, Bing, DuckDuckGo, Yahoo")
    
    st.sidebar.markdown("---")
    
    if st.sidebar.button("🔄 Refresh Data", use_container_width=True):
        st.cache_data.clear()
        st.rerun()
    
    st.sidebar.markdown("**Real-time:** Shows latest database entries")
    st.sidebar.caption(f"Last loaded: {datetime.now().strftime('%H:%M:%S')}")

# Run the app
if __name__ == "__main__":
    sidebar()
    main()