#!/bin/bash

cd ~/Desktop/safe_web_project
source venv/bin/activate

echo "=========================================="
echo "FIREFOX + TOR TESTING"
echo "Started: $(date)"
echo "=========================================="

# Firefox (200 tests)
echo ""
echo "Starting Firefox testing..."
python3 run_browser_tests.py firefox
firefox_exit=$?

echo ""
echo "Firefox completed with exit code: $firefox_exit"
echo "Completed: $(date)"

# Cleanup
killall -9 firefox geckodriver 2>/dev/null
sleep 5

# Tor (175 tests - skips Yahoo)
echo ""
echo "=========================================="
echo "Starting Tor testing..."
python3 run_browser_tests.py tor
tor_exit=$?

echo ""
echo "Tor completed with exit code: $tor_exit"
echo "Completed: $(date)"

# Cleanup
killall -9 firefox tor 2>/dev/null

echo ""
echo "=========================================="
echo "ALL TESTING COMPLETE"
echo "=========================================="

# Final summary
sqlite3 results/database/safe_web.db << 'EOF'
SELECT browser_name, COUNT(*) as total, 
       SUM(CASE WHEN status='completed' THEN 1 ELSE 0 END) as completed
FROM test_runs 
WHERE id >= 1331 
GROUP BY browser_name 
ORDER BY MIN(id);
EOF

echo ""
echo "Finished: $(date)"
