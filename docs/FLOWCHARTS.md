# SAFE-Web Flowcharts & Process Diagrams
## Visual Process Documentation

**Version:** 2.0  
**Date:** April 23, 2026

---

## 1. MAIN USER FLOW

```
                    ┌─────────────────────┐
                    │   User Opens App    │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Dashboard Loads    │
                    │  (Home Page)        │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Choose Mode:       │
                    │  1. View Research   │
                    │  2. Test Browser    │
                    └──────────┬──────────┘
                               │
                ┌──────────────┴──────────────┐
                │                             │
                ↓                             ↓
    ┌───────────────────────┐    ┌───────────────────────┐
    │  View Research Data   │    │  Test Your Browser    │
    │  (Existing Feature)   │    │  (NEW Feature)        │
    └───────────────────────┘    └───────────┬───────────┘
                                              │
                                              ↓
                                   ┌─────────────────────┐
                                   │  Fill Test Form:    │
                                   │  - Browser          │
                                   │  - Search Engine    │
                                   │  - AI Mode          │
                                   │  - Query (optional) │
                                   └──────────┬──────────┘
                                              │
                                              ↓
                                   ┌─────────────────────┐
                                   │  Click "Run Test"   │
                                   └──────────┬──────────┘
                                              │
                                              ↓
                                   ┌─────────────────────┐
                                   │  Test Executes      │
                                   │  (1-2 minutes)      │
                                   └──────────┬──────────┘
                                              │
                                              ↓
                                   ┌─────────────────────┐
                                   │  Results Display    │
                                   │  - Your metrics     │
                                   │  - Comparison       │
                                   │  - Ranking          │
                                   └──────────┬──────────┘
                                              │
                                ┌─────────────┴─────────────┐
                                │                           │
                                ↓                           ↓
                    ┌───────────────────┐      ┌───────────────────┐
                    │  Export Results   │      │  Run Another Test │
                    │  (PDF/CSV)        │      │                   │
                    └───────────────────┘      └───────────────────┘
```

---

## 2. TEST EXECUTION FLOW

```
                    ┌─────────────────────┐
                    │   START TEST        │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Validate Inputs    │
                    │  - Browser exists?  │
                    │  - Engine valid?    │
                    └──────────┬──────────┘
                               │
                        ┌──────┴──────┐
                        │             │
                    Valid?         Invalid?
                        │             │
                        ↓             ↓
            ┌───────────────────┐  ┌───────────────────┐
            │  Create Test Job  │  │  Return Error     │
            └─────────┬─────────┘  │  "Invalid input"  │
                      │            └───────────────────┘
                      ↓
            ┌───────────────────┐
            │  Initialize       │
            │  Components       │
            └─────────┬─────────┘
                      │
                      ↓
            ┌───────────────────┐
            │  Launch Browser   │
            └─────────┬─────────┘
                      │
                ┌─────┴─────┐
                │           │
            Success?     Failed?
                │           │
                ↓           ↓
    ┌───────────────────┐  ┌───────────────────┐
    │  Browser Running  │  │  Retry (3x)       │
    └─────────┬─────────┘  │  Then fail        │
              │            └───────────────────┘
              ↓
    ┌───────────────────┐
    │  Navigate to URL  │
    └─────────┬─────────┘
              │
              ↓
    ┌─────────────────────────────────────┐
    │  PARALLEL METRICS COLLECTION        │
    │                                     │
    │  ┌─────────────┐  ┌─────────────┐ │
    │  │Sustainability│  │   Privacy   │ │
    │  │   Tests     │  │    Tests    │ │
    │  │  (15 metrics)│  │  (5 metrics)│ │
    │  └──────┬──────┘  └──────┬──────┘ │
    │         │                │        │
    │         │  ┌─────────────┐│        │
    │         └──│  Security   ││        │
    │            │   Tests     ││        │
    │            │ (2 metrics) ││        │
    │            └──────┬──────┘│        │
    └───────────────────┼───────┼────────┘
                        │       │
                        ↓       ↓
              ┌─────────────────────┐
              │  Aggregate Results  │
              └─────────┬───────────┘
                        │
                        ↓
              ┌─────────────────────┐
              │  Calculate Scores   │
              │  - Privacy: 0-100   │
              │  - Security: 0-100  │
              │  - Sustainability   │
              └─────────┬───────────┘
                        │
                        ↓
              ┌─────────────────────┐
              │  Store in Database  │
              └─────────┬───────────┘
                        │
                        ↓
              ┌─────────────────────┐
              │  Compare with       │
              │  Research Data      │
              └─────────┬───────────┘
                        │
                        ↓
              ┌─────────────────────┐
              │  Calculate Ranking  │
              │  (Percentile)       │
              └─────────┬───────────┘
                        │
                        ↓
              ┌─────────────────────┐
              │  Return Results     │
              │  to User            │
              └─────────┬───────────┘
                        │
                        ↓
              ┌─────────────────────┐
              │   END TEST          │
              └─────────────────────┘
```

---

## 3. PRIVACY TESTING FLOW

```
                    ┌─────────────────────┐
                    │  START PRIVACY TEST │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Test 1:            │
                    │  Tracker Blocking   │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Visit CNN.com      │
                    │  (tracking-heavy)   │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Count Requests:    │
                    │  - Total: X         │
                    │  - Trackers: Y      │
                    │  - Blocked: X-Y     │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Score = (Blocked/  │
                    │  Expected) × 100    │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Test 2:            │
                    │  Cookie Management  │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Clear All Cookies  │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Visit NYTimes.com  │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Count Cookies:     │
                    │  - First-party: X   │
                    │  - Third-party: Y   │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Score = 100 -      │
                    │  (Third-party × 10) │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Test 3:            │
                    │  Fingerprinting     │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Check:             │
                    │  - Canvas support   │
                    │  - WebGL vendor     │
                    │  - Plugins count    │
                    │  - Do Not Track     │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Count Uniqueness   │
                    │  Factors            │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Score = 100 -      │
                    │  (Factors × 20)     │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Test 4:            │
                    │  WebRTC Leak        │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Create RTC         │
                    │  Connection         │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Check for IP Leaks │
                    └──────────┬──────────┘
                               │
                        ┌──────┴──────┐
                        │             │
                    Leaked?       Protected?
                        │             │
                        ↓             ↓
            ┌───────────────┐  ┌───────────────┐
            │  Score = 0    │  │  Score = 100  │
            └───────┬───────┘  └───────┬───────┘
                    │                  │
                    └────────┬─────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Test 5:            │
                  │  DNS Leak           │
                  └──────────┬──────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Check DNS Queries  │
                  └──────────┬──────────┘
                             │
                      ┌──────┴──────┐
                      │             │
                  Leaked?       Protected?
                      │             │
                      ↓             ↓
          ┌───────────────┐  ┌───────────────┐
          │  Score = 0    │  │  Score = 100  │
          └───────┬───────┘  └───────┬───────┘
                  │                  │
                  └────────┬─────────┘
                           │
                           ↓
                ┌─────────────────────┐
                │  Calculate Overall  │
                │  Privacy Score      │
                │  (Average of 5)     │
                └──────────┬──────────┘
                           │
                           ↓
                ┌─────────────────────┐
                │  Return Privacy     │
                │  Results            │
                └─────────────────────┘
```

---

## 4. SECURITY TESTING FLOW

```
                    ┌─────────────────────┐
                    │ START SECURITY TEST │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Test 1:            │
                    │  Phishing Detection │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Visit Phishing     │
                    │  Test URL           │
                    │  (testsafebrowsing) │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Check Page Content │
                    └──────────┬──────────┘
                               │
                        ┌──────┴──────┐
                        │             │
                Warning Shown?    No Warning?
                        │             │
                        ↓             ↓
            ┌───────────────┐  ┌───────────────┐
            │  Score = 100  │  │  Score = 0    │
            │  ✅ Protected │  │  ❌ Vulnerable│
            └───────┬───────┘  └───────┬───────┘
                    │                  │
                    └────────┬─────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Test 2:            │
                  │  HTTPS Enforcement  │
                  └──────────┬──────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Visit HTTP Site    │
                  │  (http://example)   │
                  └──────────┬──────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Check Final URL    │
                  └──────────┬──────────┘
                             │
                      ┌──────┴──────┐
                      │             │
                Upgraded HTTPS?   Stayed HTTP?
                      │             │
                      ↓             ↓
          ┌───────────────┐  ┌───────────────┐
          │  Score = 100  │  │  Score = 0    │
          │  ✅ Secure   │  │  ❌ Insecure  │
          └───────┬───────┘  └───────┬───────┘
                  │                  │
                  └────────┬─────────┘
                           │
                           ↓
                ┌─────────────────────┐
                │  Calculate Overall  │
                │  Security Score     │
                │  (Average of 2)     │
                └──────────┬──────────┘
                           │
                           ↓
                ┌─────────────────────┐
                │  Return Security    │
                │  Results            │
                └─────────────────────┘
```

---

## 5. COMPARISON FLOW

```
                    ┌─────────────────────┐
                    │  User Test Complete │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Extract User       │
                    │  Metrics:           │
                    │  - Energy: X Wh     │
                    │  - Privacy: Y/100   │
                    │  - Security: Z/100  │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Query Research DB  │
                    │  WHERE:             │
                    │  - browser = X      │
                    │  - engine = Y       │
                    │  - ai_mode = Z      │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Calculate Research │
                    │  Average:           │
                    │  AVG(energy)        │
                    └──────────┬──────────┘
                               │
                               ↓
                    ┌─────────────────────┐
                    │  Compare:           │
                    │  Diff = (User -     │
                    │  Research) / Research│
                    │  × 100              │
                    └──────────┬──────────┘
                               │
                        ┌──────┴──────┐
                        │             │
                    Better?       Worse?
                        │             │
                        ↓             ↓
            ┌───────────────┐  ┌───────────────┐
            │  "Your browser│  │  "Your browser│
            │  uses X% LESS │  │  uses X% MORE │
            │  energy"      │  │  energy"      │
            └───────┬───────┘  └───────┬───────┘
                    │                  │
                    └────────┬─────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Calculate Ranking  │
                  │  (Percentile)       │
                  └──────────┬──────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Count tests better │
                  │  than user's result │
                  └──────────┬──────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Percentile =       │
                  │  (Better / Total)   │
                  │  × 100              │
                  └──────────┬──────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Display:           │
                  │  "You're in top X%" │
                  └──────────┬──────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Return Comparison  │
                  │  Results to User    │
                  └─────────────────────┘
```

---

## 6. ERROR HANDLING FLOW

```
                    ┌─────────────────────┐
                    │  Error Occurs       │
                    └──────────┬──────────┘
                               │
                        ┌──────┴──────┐
                        │             │
                Browser Crash?    Network Error?
                        │             │
                        ↓             ↓
            ┌───────────────┐  ┌───────────────┐
            │  Retry Count  │  │  Wait 5s      │
            │  < 3?         │  │  Retry        │
            └───────┬───────┘  └───────┬───────┘
                    │                  │
              ┌─────┴─────┐            │
              │           │            │
          Yes?         No?             │
              │           │            │
              ↓           ↓            │
    ┌─────────────┐  ┌─────────────┐ │
    │  Restart    │  │  Fail Test  │ │
    │  Browser    │  │  Return     │ │
    │  Retry Test │  │  Error      │ │
    └─────────────┘  └─────────────┘ │
                                      │
                        ┌─────────────┘
                        │
                        ↓
                ┌─────────────────────┐
                │  Timeout Error?     │
                └──────────┬──────────┘
                           │
                    ┌──────┴──────┐
                    │             │
                Yes?           No?
                    │             │
                    ↓             ↓
        ┌───────────────┐  ┌───────────────┐
        │  Kill Process │  │  Other Error  │
        │  Return       │  │  Log & Return │
        │  Timeout Msg  │  │  Error        │
        └───────────────┘  └───────────────┘
```

---

## 7. DATA EXPORT FLOW

```
                    ┌─────────────────────┐
                    │  User Clicks        │
                    │  "Export Results"   │
                    └──────────┬──────────┘
                               │
                        ┌──────┴──────┐
                        │             │
                    PDF?           CSV?
                        │             │
                        ↓             ↓
            ┌───────────────┐  ┌───────────────┐
            │  Generate PDF │  │  Generate CSV │
            │  - Header     │  │  - Headers    │
            │  - Metrics    │  │  - Data rows  │
            │  - Charts     │  │  - All metrics│
            │  - Comparison │  │               │
            └───────┬───────┘  └───────┬───────┘
                    │                  │
                    └────────┬─────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Save to Temp File  │
                  └──────────┬──────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Send File to User  │
                  │  (Download)         │
                  └──────────┬──────────┘
                             │
                             ↓
                  ┌─────────────────────┐
                  │  Delete Temp File   │
                  │  (After 1 hour)     │
                  └─────────────────────┘
```

---

**Document Status:** Process Documentation  
**Last Updated:** April 23, 2026
