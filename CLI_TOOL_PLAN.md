# SafeWeb CLI Tool - Project Plan

## What is a CLI Tool?

**CLI (Command Line Interface) Tool** = A program users run from their terminal/command prompt instead of through a web browser.

### Current State (Flask Web App)
- Users need to run a web server (`python app.py`)
- Access through browser at `http://localhost:5000`
- Requires Flask, web server setup, port management
- Hard to share - recipients need to understand web apps

### New State (CLI Tool)
- Users run simple commands: `safeweb run-tests`
- Works directly in terminal - no web browser needed
- Easy to share - just copy folder or install via pip
- Runs locally on user's machine, saves data locally

---

## How Users Will Use SafeWeb CLI Tool

### Installation (3 Ways)

**Option 1: Direct Use (No Installation)**
```bash
cd safe_web_project
python safeweb.py run-tests
```

**Option 2: Install Locally**
```bash
cd safe_web_project
pip install -e .
safeweb run-tests  # Works from anywhere
```

**Option 3: Share as Package**
```bash
# You create: safeweb-1.0.tar.gz
# Users install: pip install safeweb-1.0.tar.gz
safeweb run-tests
```

---

## Core Commands & What They Do

### 1. `safeweb run-tests` - Run Browser Tests
**Purpose:** Test browsers on user's system and collect metrics

```bash
# Test all browsers (Chrome, Firefox, Safari, Edge, Opera, Brave, Tor)
safeweb run-tests

# Test specific browsers only
safeweb run-tests -b chrome firefox safari

# Test with specific search engines
safeweb run-tests -e google bing -t 10

# See what will run without executing
safeweb run-tests --dry-run
```

**What happens:**
1. Opens each browser automatically
2. Performs searches (with and without AI)
3. Measures: CPU usage, memory, energy consumption, page load time
4. Saves all data to local SQLite database: `results/database/safe_web.db`
5. Each user gets their own data on their own machine

---

### 2. `safeweb analyze` - View Results
**Purpose:** Show which browser is best based on collected data

```bash
# Compare all browsers
safeweb analyze

# Output example:
# Browser      Tests    Energy (Wh)    CPU %      Memory (MB)
# --------------------------------------------------------
# Chrome       200      0.285          42.3       2450
# Edge         200      0.320          43.1       2380
# Safari       200      0.410          38.5       2100
# Firefox      200      0.480          47.2       2650
# Brave        200      0.365          44.0       2500
# Tor          200      0.445          51.3       2800
# Opera        200      0.335          43.8       2420

# Analyze specific browser
safeweb analyze -b chrome

# Compare AI vs Non-AI searches
safeweb analyze --ai-comparison
# Output: AI searches use 2.3x more energy than regular searches
```

**How users determine best browser:**
- **Lowest Energy** = Most sustainable (e.g., Chrome: 0.285 Wh)
- **Lowest CPU** = Fastest performance (e.g., Safari: 38.5%)
- **Lowest Memory** = Works on older computers (e.g., Safari: 2100 MB)
- **Privacy/Security scores** = From research survey (Brave/Tor: 10/10)

---

### 3. `safeweb export` - Export Data
**Purpose:** Save results to share or analyze in Excel/other tools

```bash
# Export to CSV
safeweb export -f csv

# Export to Excel
safeweb export -f excel -o my_results.xlsx

# Export to JSON
safeweb export -f json
```

**Use cases:**
- Share data with team members
- Create custom charts in Excel
- Include in reports/presentations

---

### 4. `safeweb report` - Generate Report
**Purpose:** Create comprehensive markdown report with findings

```bash
# Generate report
safeweb report

# Generate with charts
safeweb report --charts -o my_report.md
```

**Report includes:**
- Browser comparison tables
- Statistical analysis (mean, median, standard deviation)
- AI impact assessment
- Hardware specifications
- Recommendations

---

## How This Helps Users Find the Best Browser

### The Tool Answers These Questions:

#### 1. **Which browser is most energy efficient?**
```bash
safeweb analyze
# Look at "Energy (Wh)" column - lowest = best
```

#### 2. **Which browser is fastest on my computer?**
```bash
safeweb analyze
# Look at "CPU %" and page load times - lowest = fastest
```

#### 3. **Which browser uses least memory?**
```bash
safeweb analyze -b chrome
safeweb analyze -b firefox
# Compare memory usage - important for older computers
```

#### 4. **How much does AI search cost in energy?**
```bash
safeweb analyze --ai-comparison
# Shows: "AI searches use 2.3x more energy"
```

#### 5. **Which browser is most private/secure?**
```bash
safeweb report
# Shows research-based privacy & security scores
# Brave/Tor: 10/10 privacy
# Safari/Edge: 9/10 security
```

---

## Real-World Usage Scenarios

### Scenario 1: Student Doing Research
```bash
# Install tool
pip install safeweb-1.0.tar.gz

# Run tests on their laptop
safeweb run-tests -b chrome firefox safari -t 10

# Get results
safeweb analyze

# Export for assignment
safeweb export -f excel
safeweb report --charts
```
**Result:** Student knows which browser is best for their laptop and has data for report.

---

### Scenario 2: Company Choosing Default Browser
```bash
# IT department runs on company hardware
safeweb run-tests

# Analyze results
safeweb analyze --ai-comparison

# Generate report for management
safeweb report --charts -o company_browser_analysis.md
```
**Result:** Data-driven decision on which browser to deploy company-wide.

---

### Scenario 3: Environmental Researcher
```bash
# Test all browsers with full trials
safeweb run-tests -t 25

# Focus on energy metrics
safeweb analyze

# Export raw data for statistical analysis
safeweb export -f csv
```
**Result:** Research paper data on browser sustainability.

---

## Key Benefits of CLI Tool Approach

### ✅ Easy to Share
- Zip the folder → send to anyone
- Or create pip package: `pip install safeweb.tar.gz`
- No web server setup needed

### ✅ Runs Locally
- All data stays on user's computer
- No internet required (except for actual browser tests)
- Database: `results/database/safe_web.db` in project folder

### ✅ Cross-Platform
- Works on Windows, Mac, Linux
- Tests browsers available on that OS
- Adapts to user's hardware

### ✅ Reproducible
- Each user gets results for THEIR system
- Same commands work for everyone
- Consistent data format

### ✅ Scriptable
- Can automate: `safeweb run-tests && safeweb report`
- Schedule regular tests
- Integrate into CI/CD pipelines

---

## Data Flow

```
User's Computer
│
├─ safeweb run-tests
│  ├─ Opens Chrome → searches → measures CPU/memory/energy
│  ├─ Opens Firefox → searches → measures CPU/memory/energy
│  ├─ Opens Safari → searches → measures CPU/memory/energy
│  └─ Saves to: results/database/safe_web.db
│
├─ safeweb analyze
│  ├─ Reads: results/database/safe_web.db
│  ├─ Calculates: averages, medians, standard deviations
│  └─ Displays: comparison table
│
├─ safeweb export
│  ├─ Reads: results/database/safe_web.db
│  └─ Creates: results/exports/safeweb_results.csv
│
└─ safeweb report
   ├─ Reads: results/database/safe_web.db
   ├─ Generates: statistical analysis + charts
   └─ Creates: results/reports/safeweb_report.md
```

---

## Project Requirements Fulfillment

### ✅ Requirement: "Tool should be easy to share among users"
- **Solution:** CLI tool = copy folder or pip install

### ✅ Requirement: "Use from their systems"
- **Solution:** Runs locally, no server needed

### ✅ Requirement: "Save data in their system"
- **Solution:** SQLite database in `results/database/` folder

### ✅ Requirement: "Get metric details and calculations"
- **Solution:** `safeweb analyze` shows all metrics with calculations

### ✅ Requirement: "Test different browsers and search engines"
- **Solution:** `safeweb run-tests -b chrome firefox -e google bing`

### ✅ Requirement: "25 trials per combination"
- **Solution:** `safeweb run-tests -t 25` (default)

### ✅ Requirement: "Show average, mean, deviation"
- **Solution:** `safeweb analyze` and `safeweb report` include all statistics

### ✅ Requirement: "Record hardware tested on"
- **Solution:** Automatically captured in database with each test

---

## Summary: CLI Tool vs Web App

| Aspect | Web App (Old) | CLI Tool (New) |
|--------|---------------|----------------|
| **Start** | `python app.py` + open browser | `safeweb run-tests` |
| **Access** | http://localhost:5000 | Terminal commands |
| **Share** | Complex (Flask setup) | Simple (copy folder) |
| **Install** | pip install flask, flask-cors | pip install safeweb |
| **Data** | Web dashboard | Terminal output + files |
| **Use Case** | Interactive exploration | Automated testing + reports |
| **Best For** | Demos, presentations | Research, automation, sharing |

---

## Next Steps

1. ✅ Create `safeweb.py` - main CLI entry point
2. ✅ Create `setup.py` - makes tool installable
3. ✅ Update `requirements.txt` - remove Flask
4. ✅ Create `README.md` - user instructions
5. ✅ Test: `python safeweb.py run-tests --dry-run`
6. ✅ Package: `python setup.py sdist`
7. ✅ Share: Send `safeweb-1.0.tar.gz` to users
