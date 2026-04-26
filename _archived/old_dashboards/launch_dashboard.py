#!/usr/bin/env python3
"""
SAFE-Web Dashboard Launcher
Quick launcher for the web dashboard
"""

import subprocess
import webbrowser
import time
import sys
from pathlib import Path

def launch_dashboard():
    """Launch the SAFE-Web dashboard"""
    
    print("🚀 Starting SAFE-Web Dashboard...")
    print("📊 Dashboard will be available at: http://localhost:5000")
    print("🔄 Auto-refresh every 30 seconds")
    print("⏹️  Press Ctrl+C to stop")
    print("-" * 50)
    
    # Change to project directory
    project_dir = Path(__file__).parent
    
    try:
        # Start Flask app
        process = subprocess.Popen([
            sys.executable, 'dashboard_app.py'
        ], cwd=project_dir)
        
        # Wait a moment for server to start
        time.sleep(2)
        
        # Open browser
        webbrowser.open('http://localhost:5000')
        
        # Wait for process
        process.wait()
        
    except KeyboardInterrupt:
        print("\n🛑 Stopping dashboard...")
        process.terminate()
        print("✅ Dashboard stopped")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    launch_dashboard()