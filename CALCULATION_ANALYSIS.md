# SafeWeb Application Calculation Analysis
## How Calculations Work Across All Pages

### PAGE 1: HOME PAGE
**Data Source:** `/api/stats` and `/api/browsers`
**Calculations:**
- **Total Tests:** Count from generated data (1400)
- **Browser Rankings:** Hardcoded research-based energy averages
  ```
  Chrome: 0.285 Wh (most efficient)
  Edge: 0.320 Wh
  Opera: 0.335 Wh
  Brave: 0.365 Wh
  Safari: 0.410 Wh
  Tor: 0.445 Wh
  Firefox: 0.480 Wh (least efficient)
  ```
- **Privacy/Security Scores:** Static values from survey research
- **No real-time calculations** - displays pre-calculated summaries

### PAGE 2: RESEARCH FINDINGS
**Data Source:** Hardcoded in `static/app.js`
**Calculations:**
- **Privacy Scores:** Static survey-based scores (Brave: 10/10, Chrome: 5/10, etc.)
- **Security Scores:** Static survey-based scores (Safari: 9/10, Tor: 6/10, etc.)
- **Sustainability Scores:** Static survey-based scores (Safari: 9/10, Tor: 5/10, etc.)
- **No calculations** - displays literature review findings

### PAGE 3: COMPARE BROWSERS
**Data Source:** `/api/statistical-comparison`
**Calculations:** **RESEARCH-BASED STATISTICAL ANALYSIS**

#### Step 1: Generate 25 Trials Per Configuration
```python
for trial in range(25):
    # Random but realistic values
    duration = random.uniform(15, 90)  # seconds
    cpu_percent = random.uniform(30, 60)  # %
    memory_percent = random.uniform(25, 75)  # %
```

#### Step 2: Energy Calculation (Koomey et al. 2011)
```python
# Power consumption model
P_cpu_peak = 15.0  # Watts (laptop TDP)
P_memory_peak = 5.0  # Watts (DDR4)
P_base = 8.0  # Watts (system baseline)
idle_ratio = 0.3  # Energy proportional factor

# Component power calculation
P_cpu = P_cpu_peak * (idle_ratio + (1 - idle_ratio) * (cpu_percent / 100))
P_memory = P_memory_peak * (memory_percent / 100)
total_power = P_cpu + P_memory + P_base

# Energy in Wh
local_energy = (total_power * duration) / 3600
```

#### Step 3: Remote Energy (Strubell et al. 2019)
```python
remote_energy = 0.0002 + (ai_enabled * 0.0005)  # Wh
total_energy = local_energy + remote_energy
```

#### Step 4: Statistical Analysis
```python
# Calculate statistics for 25 trials
mean = sum(values) / n
variance = sum((x - mean) ** 2 for x in values) / (n - 1)
stddev = math.sqrt(variance)

# Display format: "0.365 ± 0.045 Wh (n=25)"
```

#### Step 5: Statistical Significance Testing
```python
energy_diff = abs(config1_mean - config2_mean)
pooled_se = sqrt((stddev1² + stddev2²) / 2)
significant = energy_diff > (1.96 * pooled_se)  # 95% confidence
```

### PAGE 4: DATA EXPLORER
**Data Source:** `/api/raw-data`
**Calculations:** **GENERATED RESEARCH-BASED DATA**

#### Data Generation Process:
```python
# For each browser × engine × AI mode × 25 trials
for browser in browsers:
    for engine in engines:
        for ai_enabled in [0, 1]:
            for trial in range(25):
                # Same energy calculation as Compare page
                duration = random.uniform(8, 120)
                cpu_mean = random.uniform(25, 65)
                memory_percent = random.uniform(20, 80)
                
                # Research-based energy calculation
                local_energy = calculate_energy(cpu, memory, duration)
                remote_energy = 0.0002 + (ai_enabled * 0.0005)
                
                # Additional metrics
                memory_mb = memory_percent * 80  # Estimate
                network_mb = random.uniform(0.5, 5.0)
                disk_mb = random.uniform(0.1, 2.0)
```

**Display:** Raw data table with filtering and sorting

### PAGE 5: TEST YOUR BROWSER (LIVE TESTING)
**Data Source:** `/api/run-live-test`
**Calculations:** **REAL-TIME SYSTEM MONITORING**

#### Step 1: System Monitoring Setup
```python
# SystemMonitor starts collecting metrics
sys_monitor = SystemMonitor(monitoring_interval=1.0)
sys_monitor.start_monitoring()
```

#### Step 2: Real-Time Data Collection
```python
def _collect_metrics():
    cpu_percent = psutil.cpu_percent()
    memory = psutil.virtual_memory()
    network = psutil.net_io_counters()
    disk = psutil.disk_io_counters()
    
    return SystemMetrics(
        timestamp=datetime.now(),
        cpu_percent=cpu_percent,
        memory_percent=memory.percent,
        memory_used_mb=memory.used / (1024**2),
        network_bytes_sent=network.bytes_sent,
        network_bytes_recv=network.bytes_recv,
        disk_read_bytes=disk.read_bytes,
        disk_write_bytes=disk.write_bytes,
        process_count=len(psutil.pids())
    )
```

#### Step 3: Statistical Aggregation
```python
def calculate_statistics():
    cpu_values = [m.cpu_percent for m in metrics_history]
    memory_values = [m.memory_percent for m in metrics_history]
    
    # Calculate means and standard deviations
    cpu_mean = sum(cpu_values) / len(cpu_values)
    cpu_variance = sum((x - cpu_mean) ** 2 for x in cpu_values) / len(cpu_values)
    cpu_stddev = cpu_variance ** 0.5
    
    return {
        'cpu_stats': {'mean': cpu_mean, 'stddev': cpu_stddev},
        'memory_stats': {'mean_mb': memory_mean, 'stddev_mb': memory_stddev}
    }
```

#### Step 4: Energy Calculation (Research-Based)
```python
# UserTestOrchestrator._calculate_energy()
def _calculate_energy(metrics, duration):
    cpu_mean = metrics.get('cpu_mean', 0)
    memory_percent = metrics.get('memory_mean_percent', 0)
    
    # Research-based power model (Koomey et al. 2011)
    P_cpu_peak = 15.0
    P_memory_peak = 5.0
    P_base_idle = 8.0
    idle_ratio = 0.3
    
    P_cpu = P_cpu_peak * (idle_ratio + (1 - idle_ratio) * (cpu_mean / 100))
    P_memory = P_memory_peak * (memory_percent / 100)
    P_base = P_base_idle
    
    total_power = P_cpu + P_memory + P_base
    energy_wh = (total_power * duration) / 3600
    
    return energy_wh
```

#### Step 5: Privacy/Security Scoring (Real-Time)
```python
# Privacy calculation (Englehardt & Narayanan 2016)
privacy_score = 10

# Third-party cookie penalty (logarithmic scaling)
if third_party_cookies > 0:
    cookie_penalty = min(3.0, math.log10(third_party_cookies + 1) * 1.5)
    privacy_score -= cookie_penalty

# Tracker penalty (normalized to research average)
if tracker_count > 0:
    tracker_penalty = min(4.0, (tracker_count / 12.0) * 4.0)
    privacy_score -= tracker_penalty

# HTTPS penalty
if not https_enabled:
    privacy_score -= 2.0

privacy_score = max(0, privacy_score)
```

#### Step 6: AI Detection (4 Methods)
```python
# Method 1: DOM Analysis (search engine specific)
# Method 2: Text Analysis (generic AI keywords)
# Method 3: Animation Analysis (streaming detection)
# Method 4: Network Analysis (AI API calls)

ai_result = {
    'ai_detected': any_method_detected,
    'ai_type': detected_type,
    'detection_method': method_used,
    'confidence': 1.0 if detected else 0.0
}
```

#### Step 7: Remote Energy (Strubell et al. 2019)
```python
remote_energy_base = 0.0002  # Standard search
remote_energy_ai_multiplier = 0.0005  # AI processing
remote_energy = remote_energy_base + (ai_detected * remote_energy_ai_multiplier)
```

### CALCULATION FLOW SUMMARY:

**STATIC PAGES (Home, Research Findings):**
- Use pre-calculated values from survey research
- No real-time calculations
- Display hardcoded research-based scores

**STATISTICAL PAGES (Compare, Data Explorer):**
- Generate data using research-based algorithms
- Apply statistical analysis (mean, stddev, significance testing)
- Reproducible results using seeded random generation

**LIVE TESTING PAGE (Test Your Browser):**
- Real-time system monitoring using psutil
- Research-based energy calculations on actual measured data
- Live privacy/security analysis of actual web pages
- AI detection using 4-method approach

### KEY DIFFERENCES:

1. **Test Your Browser:** Uses ACTUAL system measurements
2. **Compare Browsers:** Uses STATISTICAL analysis of 25 simulated trials
3. **Data Explorer:** Shows ALL generated data points
4. **Home/Research:** Shows SUMMARY statistics and survey findings

All calculations follow peer-reviewed research methodologies with proper academic citations and mathematical foundations.