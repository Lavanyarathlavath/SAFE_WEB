# Archived Files

This directory contains files that are no longer actively used in the SAFE-Web project but are preserved for reference.

## Archive Date
April 20, 2026

## Archived Categories

### old_tests/ (11 files)
Development and validation test files replaced by production test runner:
- test_28_combinations.py - Old 28-combo validation
- test_all_combinations.py - Early prototype test
- test_brave.py - Individual browser test
- test_day1_to_4.py - Development phase test
- test_day5.py - Development phase test
- test_edge.py - Individual browser test
- test_safari_all_engines.py - Individual browser test
- test_safari.py - Individual browser test
- test_search_engines.py - Old search engine test
- test_tor.py - Individual browser test
- week2_ai_testing.py - Old week 2 test script

**Replaced by:** test_runner.py, validate_infrastructure.py, run_28_validation.py

### old_captcha/ (2 files)
Unused CAPTCHA solver implementations:
- captcha_solver.py - Early CAPTCHA solver
- twocaptcha_solver.py - Alternative implementation

**Replaced by:** working_captcha_solver.py (actively used)

### old_exports/ (5 files)
Duplicate export files from April 19 test runs:
- energy_analysis_20260419_123328.json
- energy_analysis_20260419_123415.json
- raw_data_20260419_122911.csv
- raw_data_20260419_123328.csv
- raw_data_20260419_123415.csv

**Latest versions kept in:** results/exports/

### old_logs/ (4 files)
Temporary log files that can be regenerated:
- dashboard.log
- test_run.log
- week2_testing.log
- validation_run.log

**Note:** New logs are generated automatically during test runs

### old_docs/ (1 file)
Obsolete documentation:
- 2CAPTCHA_SETUP.md - CAPTCHA service setup guide

**Note:** Setup information integrated into main documentation

### old_dashboards/ (2 files)
Unused Flask dashboard implementation:
- dashboard_app.py - Flask web application
- launch_dashboard.py - Dashboard launcher

**Replaced by:** streamlit_dashboard.py (actively used)

## Restoration

If you need to restore any archived file:
```bash
# Example: Restore a test file
cp _archived/old_tests/test_brave.py .
```

## Cleanup

To permanently delete archived files after confirming they're not needed:
```bash
rm -rf _archived/
```

## Active Project Files

The main project now contains only actively used files:
- Production test runners (test_runner.py, validate_infrastructure.py)
- Core source modules (src/)
- Active dashboard (streamlit_dashboard.py)
- Final documentation (docs/)
- Latest results and exports (results/)
