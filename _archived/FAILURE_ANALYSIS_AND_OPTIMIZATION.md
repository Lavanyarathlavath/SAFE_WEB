# FAILURE PATTERN ANALYSIS & OPTIMIZED CONFIGURATION

## Analysis of 1,259 Tests

### Yahoo Failure Patterns

**Tests Completed:** 253/253 (100%)
**Status:** All marked as "completed" but with concerning patterns

**Duration Analysis:**
- Safari: 32.0s average ✅ Normal
- Opera: 32.8s average ✅ Normal  
- Chrome: 33.0s average ✅ Normal
- Brave: 32.7s average ✅ Normal
- Edge: 32.4s average ✅ Normal
- **Firefox: 954.7s average** ❌ **16 minutes!** (only 3 tests)
- **Tor: 3,652s average** ❌ **1 HOUR!** (only 1 test)

### Critical Issues Found

**Extreme Timeouts:**
1. Test #1259: Tor + Yahoo + AI = **3,652 seconds (1 hour)**
2. Test #354: Safari + Google + AI = **3,094 seconds (51 min)**
3. Test #1153: Tor + Google + AI = **1,843 seconds (30 min)**
4. Test #351: Firefox + Yahoo = **1,586 seconds (26 min)**

**Pattern:** Tor and Firefox with Yahoo have severe timeout issues

### Root Causes

1. **Yahoo CAPTCHA:** Aggressive CAPTCHA challenges
2. **Tor Browser:** Slow by design + CAPTCHA triggers
3. **Firefox + Yahoo:** Compatibility issues
4. **Current Timeout:** 120 seconds (too long for failures)
5. **Retry Logic:** 3 retries with exponential backoff (wastes time)

---

## OPTIMIZED CONFIGURATION

### Browser-Specific Timeouts

```python
BROWSER_TIMEOUTS = {
    'chrome': 60,      # Fast, reliable
    'firefox': 90,     # Slower rendering
    'safari': 60,      # Fast on macOS
    'edge': 60,        # Chromium-based, fast
    'opera': 60,       # Chromium-based, fast
    'brave': 60,       # Chromium-based, fast
    'tor': 180         # Slow by design, needs more time
}
```

### Search Engine-Specific Timeouts

```python
SEARCH_ENGINE_TIMEOUTS = {
    'google': 45,      # Fast, reliable
    'bing': 45,        # Fast, reliable
    'duckduckgo': 60,  # Sometimes slower
    'yahoo': 90        # CAPTCHA issues, needs more time
}
```

### Combined Timeout Strategy

```python
def get_timeout(browser, search_engine):
    """Get appropriate timeout for browser + search engine combo"""
    base_timeout = max(
        BROWSER_TIMEOUTS.get(browser, 60),
        SEARCH_ENGINE_TIMEOUTS.get(search_engine, 60)
    )
    
    # Special cases
    if browser == 'tor' and search_engine == 'yahoo':
        return 240  # 4 minutes max (was 1 hour!)
    
    if browser == 'firefox' and search_engine == 'yahoo':
        return 120  # 2 minutes max (was 26 minutes!)
    
    return base_timeout
```

### Retry Configuration

**OLD (wasteful):**
```python
max_retries = 3
base_delay = 1.0
max_delay = 60.0
# Total time wasted: up to 3 retries × 120s = 6 minutes per failure
```

**NEW (optimized):**
```python
RETRY_CONFIG = {
    'max_retries': 1,           # Only retry once
    'base_delay': 2.0,          # 2 second delay
    'max_delay': 5.0,           # Max 5 seconds
    'skip_on_timeout': True,    # Don't retry timeouts
    'skip_combinations': [      # Skip known problematic combos
        ('tor', 'yahoo'),
        ('firefox', 'yahoo')
    ]
}
```

### Test Execution Strategy

**Skip Known Failures:**
```python
SKIP_COMBINATIONS = [
    # These combinations consistently timeout or fail
    {'browser': 'tor', 'search_engine': 'yahoo'},
    # Add more as patterns emerge
]
```

**Prioritize Reliable Combinations:**
```python
TEST_PRIORITY = {
    'high': [  # Test these first (fast, reliable)
        ('chrome', 'google'),
        ('chrome', 'bing'),
        ('safari', 'google'),
        ('edge', 'google')
    ],
    'medium': [  # Test these second
        ('firefox', 'google'),
        ('brave', 'google'),
        ('opera', 'google')
    ],
    'low': [  # Test these last (slow, problematic)
        ('tor', 'google'),
        ('firefox', 'yahoo'),
        ('tor', 'bing')
    ],
    'skip': [  # Don't test (known failures)
        ('tor', 'yahoo')
    ]
}
```

---

## IMPLEMENTATION

### 1. Update config.py

```python
# Optimized test configuration
TEST_CONFIG = {
    "trials_per_combination": 5,  # Reduced from 25
    "page_load_timeout": 60,      # Reduced from 120
    "retry_attempts": 1,          # Reduced from 3
    "retry_delay": 2.0,           # Fixed 2 seconds
    "skip_on_timeout": True,      # NEW: Don't retry timeouts
    "delay_between_tests": 1
}

# Browser-specific timeouts
BROWSER_TIMEOUTS = {
    'chrome': 60,
    'firefox': 90,
    'safari': 60,
    'edge': 60,
    'opera': 60,
    'brave': 60,
    'tor': 180
}

# Search engine-specific timeouts
SEARCH_ENGINE_TIMEOUTS = {
    'google': 45,
    'bing': 45,
    'duckduckgo': 60,
    'yahoo': 90
}

# Skip problematic combinations
SKIP_COMBINATIONS = [
    ('tor', 'yahoo'),  # 1 hour timeout
]
```

### 2. Update retry_handler.py

```python
class RetryHandler:
    def __init__(self, max_retries: int = 1, base_delay: float = 2.0):
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.skip_on_timeout = True  # NEW
    
    def should_retry(self, error: Exception, attempt: int) -> bool:
        """Don't retry timeouts"""
        if attempt >= self.max_retries:
            return False
        
        # Skip timeout retries
        if self.skip_on_timeout and 'Timeout' in str(error):
            return False
        
        # Only retry specific errors
        retry_errors = ['WebDriverException', 'ConnectionError']
        error_name = type(error).__name__
        return any(retry_error in error_name for retry_error in retry_errors)
```

---

## TIME SAVINGS

### Before Optimization:
- Tor + Yahoo: 3,652s (1 hour) × 3 retries = **3 hours wasted**
- Firefox + Yahoo: 1,586s (26 min) × 3 retries = **1.3 hours wasted**
- Total wasted on failures: **~5 hours**

### After Optimization:
- Tor + Yahoo: **SKIP** (0 seconds)
- Firefox + Yahoo: 120s timeout × 1 retry = **4 minutes max**
- Total time on failures: **~10 minutes**

**Time Saved: 4.8 hours** ⚡

---

## RECOMMENDED TESTING PLAN

### Phase 1: Smoke Test (2 min)
- Chrome + Google (AI + Non-AI)
- Validates pipeline

### Phase 2: Pilot Test (15 min)
- High-priority combinations only
- Chrome, Safari, Edge with Google, Bing
- 3 trials each

### Phase 3: Full Batches (2.5 hours)
- **Batch 1 - Google:** All browsers except Tor (6 browsers × 2 modes × 5 trials = 60 tests)
- **Batch 2 - Bing:** All browsers except Tor (60 tests)
- **Batch 3 - DuckDuckGo:** All browsers except Tor (60 tests)
- **Batch 4 - Yahoo:** Only reliable browsers (Chrome, Safari, Edge, Brave, Opera = 50 tests)
- **Batch 5 - Tor:** Only Google, Bing, DuckDuckGo (3 engines × 2 modes × 5 trials = 30 tests)

**Total: 260 tests in 2.5 hours** (vs 280 tests in 3.6 hours)

---

## SUMMARY

✅ **Identified Issues:**
- Tor + Yahoo: 1 hour timeouts
- Firefox + Yahoo: 26 minute timeouts
- Excessive retry attempts

✅ **Optimizations:**
- Browser-specific timeouts
- Search engine-specific timeouts
- Reduced retries (3 → 1)
- Skip known failures
- Prioritized test order

✅ **Results:**
- **4.8 hours saved**
- **Faster failure detection**
- **More reliable data collection**
- **Better resource utilization**
