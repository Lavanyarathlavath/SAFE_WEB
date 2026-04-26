#!/bin/bash

# Overnight Browser Testing Script
# Order: Opera -> Edge -> Safari -> Firefox -> Tor
# Validates data consistency after each browser

LOG_FILE="results/logs/overnight_tests.log"
DB_PATH="results/database/safe_web.db"

echo "========================================" | tee -a $LOG_FILE
echo "OVERNIGHT TESTING STARTED: $(date)" | tee -a $LOG_FILE
echo "========================================" | tee -a $LOG_FILE

# Function to validate data consistency
validate_browser_data() {
    local browser=$1
    local expected_tests=$2
    
    echo "" | tee -a $LOG_FILE
    echo "Validating $browser data..." | tee -a $LOG_FILE
    
    # Check test count
    actual_tests=$(sqlite3 $DB_PATH "SELECT COUNT(*) FROM test_runs WHERE browser_name='$browser' AND status='completed';")
    
    # Check metrics count (should be 15 per test)
    metrics_count=$(sqlite3 $DB_PATH "SELECT COUNT(*) FROM system_metrics WHERE test_run_id IN (SELECT id FROM test_runs WHERE browser_name='$browser');")
    expected_metrics=$((actual_tests * 15))
    
    # Check energy calculations (should be 2 per test: local + remote)
    energy_count=$(sqlite3 $DB_PATH "SELECT COUNT(*) FROM energy_calculations WHERE test_run_id IN (SELECT id FROM test_runs WHERE browser_name='$browser');")
    expected_energy=$((actual_tests * 2))
    
    echo "  Tests completed: $actual_tests/$expected_tests" | tee -a $LOG_FILE
    echo "  Metrics captured: $metrics_count/$expected_metrics" | tee -a $LOG_FILE
    echo "  Energy records: $energy_count/$expected_energy" | tee -a $LOG_FILE
    
    # Validation checks
    if [ $actual_tests -lt $((expected_tests * 90 / 100)) ]; then
        echo "  ❌ FAILED: Less than 90% tests completed" | tee -a $LOG_FILE
        return 1
    fi
    
    if [ $metrics_count -lt $((expected_metrics * 90 / 100)) ]; then
        echo "  ❌ FAILED: Metrics incomplete" | tee -a $LOG_FILE
        return 1
    fi
    
    if [ $energy_count -lt $((expected_energy * 90 / 100)) ]; then
        echo "  ❌ FAILED: Energy calculations incomplete" | tee -a $LOG_FILE
        return 1
    fi
    
    echo "  ✅ PASSED: Data consistency validated" | tee -a $LOG_FILE
    return 0
}

# Activate virtual environment
cd ~/Desktop/safe_web_project
source venv/bin/activate

# Test browsers in order
BROWSERS=("opera" "edge" "safari" "firefox" "tor")

for browser in "${BROWSERS[@]}"; do
    echo "" | tee -a $LOG_FILE
    echo "========================================" | tee -a $LOG_FILE
    echo "TESTING: ${browser^^}" | tee -a $LOG_FILE
    echo "Started: $(date)" | tee -a $LOG_FILE
    echo "========================================" | tee -a $LOG_FILE
    
    # Run tests
    python3 run_browser_tests.py $browser 2>&1 | tee -a $LOG_FILE
    exit_code=${PIPESTATUS[0]}
    
    echo "" | tee -a $LOG_FILE
    echo "Finished: $(date)" | tee -a $LOG_FILE
    echo "Exit code: $exit_code" | tee -a $LOG_FILE
    
    # Validate data
    if [ "$browser" == "tor" ]; then
        expected=175  # Tor skips Yahoo
    else
        expected=200
    fi
    
    validate_browser_data $browser $expected
    validation_result=$?
    
    if [ $validation_result -ne 0 ]; then
        echo "" | tee -a $LOG_FILE
        echo "❌ STOPPING: Data validation failed for $browser" | tee -a $LOG_FILE
        echo "Please check the database and logs" | tee -a $LOG_FILE
        exit 1
    fi
    
    # Clean up processes between browsers
    echo "" | tee -a $LOG_FILE
    echo "Cleaning up processes..." | tee -a $LOG_FILE
    killall -9 "Google Chrome" "chromedriver" "firefox" "geckodriver" "Safari" "msedge" "opera" 2>/dev/null
    sleep 5
    
    echo "✅ $browser completed successfully" | tee -a $LOG_FILE
done

echo "" | tee -a $LOG_FILE
echo "========================================" | tee -a $LOG_FILE
echo "ALL TESTING COMPLETED: $(date)" | tee -a $LOG_FILE
echo "========================================" | tee -a $LOG_FILE

# Final summary
echo "" | tee -a $LOG_FILE
echo "FINAL DATABASE SUMMARY:" | tee -a $LOG_FILE
sqlite3 $DB_PATH << 'EOF' | tee -a $LOG_FILE
SELECT 
    browser_name,
    COUNT(*) as total_tests,
    SUM(CASE WHEN status='completed' THEN 1 ELSE 0 END) as completed,
    SUM(CASE WHEN status='failed' THEN 1 ELSE 0 END) as failed
FROM test_runs
WHERE browser_name IN ('chrome', 'brave', 'opera', 'edge', 'safari', 'firefox', 'tor')
GROUP BY browser_name
ORDER BY browser_name;
EOF

echo "" | tee -a $LOG_FILE
echo "✅ Overnight testing complete!" | tee -a $LOG_FILE
