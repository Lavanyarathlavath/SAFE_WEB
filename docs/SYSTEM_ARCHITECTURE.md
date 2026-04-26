# SAFE-Web System Architecture
## Detailed Technical Design & Diagrams

**Version:** 2.0  
**Date:** April 23, 2026

---

## 1. SYSTEM ARCHITECTURE OVERVIEW

### 1.1 Three-Tier Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     PRESENTATION TIER                            │
│                    (User Interface Layer)                        │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Home Page  │  │  Test Page   │  │ Results Page │         │
│  │  (Research)  │  │   (NEW)      │  │  (Compare)   │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│                                                                  │
│  Technology: HTML5, Tailwind CSS, JavaScript, Chart.js         │
└─────────────────────────────────────────────────────────────────┘
                              ↕ HTTP/REST API
┌─────────────────────────────────────────────────────────────────┐
│                      APPLICATION TIER                            │
│                    (Business Logic Layer)                        │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    Flask API Server                       │  │
│  │                                                            │  │
│  │  /api/research-data    /api/run-test                     │  │
│  │  /api/compare          /api/test-status                  │  │
│  │  /api/export           /api/browsers                     │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              ↓                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              Testing Engine Components                    │  │
│  │                                                            │  │
│  │  ┌────────────────┐  ┌────────────────┐                 │  │
│  │  │ Browser Manager│  │ Test Orchestrator│                │  │
│  │  └────────────────┘  └────────────────┘                 │  │
│  │                                                            │  │
│  │  ┌────────────────┐  ┌────────────────┐  ┌───────────┐ │  │
│  │  │ Sustainability │  │    Privacy     │  │ Security  │ │  │
│  │  │    Tester      │  │    Tester      │  │  Tester   │ │  │
│  │  └────────────────┘  └────────────────┘  └───────────┘ │  │
│  │                                                            │  │
│  │  ┌────────────────┐  ┌────────────────┐                 │  │
│  │  │ Score Calculator│  │   Comparator   │                 │  │
│  │  └────────────────┘  └────────────────┘                 │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  Technology: Python 3.14, Flask, Selenium, psutil              │
└─────────────────────────────────────────────────────────────────┘
                              ↕ SQL Queries
┌─────────────────────────────────────────────────────────────────┐
│                        DATA TIER                                 │
│                    (Data Storage Layer)                          │
│                                                                  │
│  ┌──────────────────┐  ┌──────────────────┐                    │
│  │   Research DB    │  │   User Tests DB  │                    │
│  │  (1,258 tests)   │  │  (Temporary)     │                    │
│  │                  │  │                  │                    │
│  │  - test_runs     │  │  - user_tests    │                    │
│  │  - metrics       │  │  - test_results  │                    │
│  │  - energy_calc   │  │  - comparisons   │                    │
│  └──────────────────┘  └──────────────────┘                    │
│                                                                  │
│  Technology: SQLite 3                                           │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. COMPONENT ARCHITECTURE

### 2.1 Testing Engine - Detailed View

```
┌─────────────────────────────────────────────────────────────────┐
│                      TESTING ENGINE                              │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                    Test Orchestrator                             │
│  - Manages test lifecycle                                        │
│  - Coordinates all testers                                       │
│  - Handles errors and retries                                    │
└─────────────────────────────────────────────────────────────────┘
                              ↓
        ┌─────────────────────┼─────────────────────┐
        ↓                     ↓                     ↓
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│ Browser Manager  │  │  System Monitor  │  │  Result Collector│
│                  │  │                  │  │                  │
│ - Launch browser │  │ - CPU tracking   │  │ - Aggregate data │
│ - Navigate URLs  │  │ - Memory tracking│  │ - Calculate scores│
│ - Execute scripts│  │ - Network monitor│  │ - Format results │
│ - Close browser  │  │ - Disk I/O       │  │ - Store in DB    │
└──────────────────┘  └──────────────────┘  └──────────────────┘
        ↓                     ↓                     ↓
┌─────────────────────────────────────────────────────────────────┐
│                    Metrics Collection Layer                      │
└─────────────────────────────────────────────────────────────────┘
        ↓                     ↓                     ↓
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│ Sustainability   │  │    Privacy       │  │    Security      │
│    Tester        │  │    Tester        │  │    Tester        │
│                  │  │                  │  │                  │
│ 15 Metrics:      │  │ 5 Metrics:       │  │ 2 Metrics:       │
│ - CPU %          │  │ - Tracker block  │  │ - Phishing detect│
│ - Memory MB      │  │ - Cookie mgmt    │  │ - HTTPS enforce  │
│ - Network bytes  │  │ - Fingerprinting │  │                  │
│ - Disk I/O       │  │ - WebRTC leak    │  │                  │
│ - Energy Wh      │  │ - DNS leak       │  │                  │
│ - Duration       │  │                  │  │                  │
└──────────────────┘  └──────────────────┘  └──────────────────┘
```

---

## 3. DATA FLOW DIAGRAM

### 3.1 User Test Execution Flow

```
┌─────────┐
│  USER   │
└────┬────┘
     │ 1. Clicks "Run Test"
     ↓
┌─────────────────────┐
│  Web Dashboard      │
│  (Frontend)         │
└────┬────────────────┘
     │ 2. POST /api/run-test
     │    {browser, engine, ai_mode}
     ↓
┌─────────────────────┐
│  Flask API Server   │
│  (Backend)          │
└────┬────────────────┘
     │ 3. Create test job
     ↓
┌─────────────────────┐
│  Test Orchestrator  │
└────┬────────────────┘
     │ 4. Initialize components
     ↓
┌─────────────────────┐
│  Browser Manager    │
│  - Launch browser   │
│  - Navigate to URL  │
└────┬────────────────┘
     │ 5. Browser running
     ↓
┌─────────────────────────────────────────────┐
│         Parallel Metrics Collection         │
│                                             │
│  ┌──────────────┐  ┌──────────────┐       │
│  │Sustainability│  │   Privacy    │       │
│  │   Monitor    │  │    Tests     │       │
│  │  (psutil)    │  │  (Selenium)  │       │
│  └──────┬───────┘  └──────┬───────┘       │
│         │                  │               │
│         │  ┌──────────────┐│               │
│         └──│   Security   ││               │
│            │    Tests     ││               │
│            │  (Selenium)  ││               │
│            └──────┬───────┘│               │
└───────────────────┼────────┼───────────────┘
                    │        │
                    ↓        ↓
            ┌────────────────────┐
            │  Result Collector  │
            │  - Aggregate data  │
            │  - Calculate scores│
            └────────┬───────────┘
                     │ 6. Store results
                     ↓
            ┌────────────────────┐
            │   Database         │
            │   (SQLite)         │
            └────────┬───────────┘
                     │ 7. Retrieve results
                     ↓
            ┌────────────────────┐
            │  Comparison Engine │
            │  - Compare with    │
            │    research data   │
            │  - Calculate rank  │
            └────────┬───────────┘
                     │ 8. Return JSON
                     ↓
            ┌────────────────────┐
            │  Flask API Server  │
            └────────┬───────────┘
                     │ 9. HTTP Response
                     ↓
            ┌────────────────────┐
            │  Web Dashboard     │
            │  - Display results │
            │  - Show comparison │
            └────────┬───────────┘
                     │ 10. User sees results
                     ↓
            ┌────────────────────┐
            │      USER          │
            └────────────────────┘
```

---

## 4. SEQUENCE DIAGRAM

### 4.1 Complete Test Execution Sequence

```
User    Dashboard    API Server    Test Engine    Browser    Database
 │           │            │              │            │          │
 │  Click    │            │              │            │          │
 │  "Test"   │            │              │            │          │
 ├──────────>│            │              │            │          │
 │           │  POST      │              │            │          │
 │           │  /run-test │              │            │          │
 │           ├───────────>│              │            │          │
 │           │            │  Start Test  │            │          │
 │           │            ├─────────────>│            │          │
 │           │            │              │  Launch    │          │
 │           │            │              ├───────────>│          │
 │           │            │              │            │          │
 │           │            │              │  Browser   │          │
 │           │            │              │  Running   │          │
 │           │            │              │<───────────┤          │
 │           │            │              │            │          │
 │           │            │              │  Navigate  │          │
 │           │            │              ├───────────>│          │
 │           │            │              │            │          │
 │           │            │              │  Collect   │          │
 │           │            │              │  Metrics   │          │
 │           │            │              │<───────────┤          │
 │           │            │              │            │          │
 │           │            │              │  Privacy   │          │
 │           │            │              │  Tests     │          │
 │           │            │              ├───────────>│          │
 │           │            │              │<───────────┤          │
 │           │            │              │            │          │
 │           │            │              │  Security  │          │
 │           │            │              │  Tests     │          │
 │           │            │              ├───────────>│          │
 │           │            │              │<───────────┤          │
 │           │            │              │            │          │
 │           │            │              │  Close     │          │
 │           │            │              ├───────────>│          │
 │           │            │              │            │          │
 │           │            │              │  Store     │          │
 │           │            │              │  Results   │          │
 │           │            │              ├────────────────────>│
 │           │            │              │            │          │
 │           │            │              │  Compare   │          │
 │           │            │              │  Data      │          │
 │           │            │              ├────────────────────>│
 │           │            │              │<────────────────────┤
 │           │            │              │            │          │
 │           │            │  Results     │            │          │
 │           │            │<─────────────┤            │          │
 │           │  JSON      │              │            │          │
 │           │  Response  │              │            │          │
 │           │<───────────┤              │            │          │
 │  Display  │            │              │            │          │
 │  Results  │            │              │            │          │
 │<──────────┤            │              │            │          │
 │           │            │              │            │          │
```

---

## 5. DATABASE SCHEMA

### 5.1 Research Database (Existing)

```sql
-- Existing tables for your 1,258 tests
test_runs (
    id INTEGER PRIMARY KEY,
    timestamp DATETIME,
    browser_name TEXT,
    search_engine TEXT,
    ai_enabled BOOLEAN,
    query TEXT,
    duration_seconds REAL,
    status TEXT
)

system_metrics (
    id INTEGER PRIMARY KEY,
    test_run_id INTEGER,
    metric_type TEXT,
    value REAL,
    unit TEXT
)

energy_calculations (
    id INTEGER PRIMARY KEY,
    test_run_id INTEGER,
    estimated_energy_wh REAL,
    cpu_power_watts REAL,
    memory_power_watts REAL
)
```

### 5.2 User Tests Database (NEW)

```sql
-- New tables for user tests
user_tests (
    id INTEGER PRIMARY KEY,
    user_session_id TEXT,
    timestamp DATETIME,
    browser_name TEXT,
    search_engine TEXT,
    ai_enabled BOOLEAN,
    query TEXT,
    status TEXT,
    duration_seconds REAL
)

user_sustainability_metrics (
    id INTEGER PRIMARY KEY,
    test_id INTEGER,
    cpu_mean REAL,
    cpu_max REAL,
    memory_mean_mb REAL,
    memory_max_mb REAL,
    network_bytes REAL,
    disk_io_bytes REAL,
    energy_wh REAL,
    FOREIGN KEY (test_id) REFERENCES user_tests(id)
)

user_privacy_metrics (
    id INTEGER PRIMARY KEY,
    test_id INTEGER,
    tracker_blocking_score REAL,
    cookie_protection_score REAL,
    fingerprint_resistance_score REAL,
    webrtc_leak_score REAL,
    dns_leak_score REAL,
    overall_privacy_score REAL,
    FOREIGN KEY (test_id) REFERENCES user_tests(id)
)

user_security_metrics (
    id INTEGER PRIMARY KEY,
    test_id INTEGER,
    phishing_detection_score REAL,
    https_enforcement_score REAL,
    overall_security_score REAL,
    FOREIGN KEY (test_id) REFERENCES user_tests(id)
)

test_comparisons (
    id INTEGER PRIMARY KEY,
    user_test_id INTEGER,
    research_avg_energy REAL,
    user_energy REAL,
    difference_percent REAL,
    percentile_rank INTEGER,
    FOREIGN KEY (user_test_id) REFERENCES user_tests(id)
)
```

---

## 6. API ENDPOINTS SPECIFICATION

### 6.1 Research Data Endpoints (Existing)

```
GET /api/browsers
- Returns: List of all browsers with stats
- Response: {browsers: [{name, tests, avg_energy, ...}]}

GET /api/comparison
- Returns: AI vs Non-AI comparison
- Response: {ai: {...}, non_ai: {...}}
```

### 6.2 User Testing Endpoints (NEW)

```
POST /api/run-test
- Body: {browser, search_engine, ai_enabled, query}
- Returns: {test_id, status: "running"}
- Response: 202 Accepted

GET /api/test-status/{test_id}
- Returns: {status, progress, current_step}
- Response: 200 OK

GET /api/test-results/{test_id}
- Returns: Complete test results with all 22 metrics
- Response: {
    sustainability: {...},
    privacy: {...},
    security: {...},
    comparison: {...}
  }

POST /api/compare-results
- Body: {test_id}
- Returns: Comparison with research data
- Response: {
    user_results: {...},
    research_avg: {...},
    difference: {...},
    ranking: {...}
  }

GET /api/export-results/{test_id}
- Returns: PDF or CSV file
- Response: File download
```

---

## 7. MODULE STRUCTURE

### 7.1 Project Directory Structure

```
safe_web_project/
├── app.py                          # Flask application
├── config.py                       # Configuration
├── requirements.txt                # Dependencies
│
├── src/
│   ├── browser_automation/
│   │   ├── browser_manager.py      # Browser control
│   │   └── selenium_helpers.py     # Selenium utilities
│   │
│   ├── testing/
│   │   ├── test_orchestrator.py    # Main test coordinator
│   │   ├── sustainability_tester.py # 15 metrics (existing)
│   │   ├── privacy_tester.py       # 5 metrics (NEW)
│   │   └── security_tester.py      # 2 metrics (NEW)
│   │
│   ├── analysis/
│   │   ├── score_calculator.py     # Calculate scores
│   │   ├── comparator.py           # Compare with research
│   │   └── ranking.py              # Percentile ranking
│   │
│   ├── database/
│   │   ├── research_db.py          # Research data access
│   │   ├── user_db.py              # User test storage
│   │   └── models.py               # Data models
│   │
│   └── utils/
│       ├── logger.py               # Logging
│       └── helpers.py              # Utility functions
│
├── static/
│   ├── index.html                  # Dashboard UI
│   ├── styles.css                  # Styling
│   └── app.js                      # Frontend logic
│
├── docs/
│   ├── USER_TESTING_IMPLEMENTATION_PLAN.md
│   ├── SYSTEM_ARCHITECTURE.md      # This document
│   └── API_DOCUMENTATION.md
│
└── tests/
    ├── test_privacy_tester.py
    ├── test_security_tester.py
    └── test_orchestrator.py
```

---

## 8. DEPLOYMENT ARCHITECTURE

### 8.1 Local Development

```
┌─────────────────────────────────────┐
│     Developer Machine (macOS)       │
│                                     │
│  ┌───────────────────────────────┐ │
│  │  Flask Dev Server             │ │
│  │  Port: 5000                   │ │
│  │  Debug: True                  │ │
│  └───────────────────────────────┘ │
│                                     │
│  ┌───────────────────────────────┐ │
│  │  SQLite Database              │ │
│  │  File: safe_web.db            │ │
│  └───────────────────────────────┘ │
│                                     │
│  ┌───────────────────────────────┐ │
│  │  Browser Instances            │ │
│  │  - Chrome, Firefox, Safari... │ │
│  └───────────────────────────────┘ │
└─────────────────────────────────────┘
```

### 8.2 Production Deployment (Optional)

```
┌─────────────────────────────────────────────────────────┐
│                    Cloud Server                          │
│                                                          │
│  ┌────────────────────────────────────────────────────┐ │
│  │              Nginx (Reverse Proxy)                 │ │
│  │              Port: 80/443 (HTTPS)                  │ │
│  └────────────────────────────────────────────────────┘ │
│                          ↓                               │
│  ┌────────────────────────────────────────────────────┐ │
│  │         Gunicorn (WSGI Server)                     │ │
│  │         Workers: 4                                 │ │
│  │         Port: 8000                                 │ │
│  └────────────────────────────────────────────────────┘ │
│                          ↓                               │
│  ┌────────────────────────────────────────────────────┐ │
│  │         Flask Application                          │ │
│  └────────────────────────────────────────────────────┘ │
│                          ↓                               │
│  ┌────────────────────────────────────────────────────┐ │
│  │         PostgreSQL Database                        │ │
│  │         (Replaces SQLite for production)           │ │
│  └────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

---

**Document Status:** Technical Specification  
**Last Updated:** April 23, 2026
