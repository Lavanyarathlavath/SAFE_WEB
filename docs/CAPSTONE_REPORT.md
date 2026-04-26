# SAFE-Web: Browser Safety and Search Sustainability Analysis
## A Comprehensive Survey and Automated Testing Framework

**Capstone Project Report**  
**SENG 701 - Capstone in Software Engineering**

---

**Student:** Lavanya  
**Program:** Master of Professional Studies in Software Engineering  
**Institution:** University of Maryland, Baltimore County (UMBC)  
**Advisors:** Professor Mohammad Samarah, Professor Melissa Sahl  
**Sponsor:** UMBC Software Engineering Program  
**Date:** April 23, 2026

---

**Project Type:** In-House Academic Capstone  
**Submission:** Beta Checkpoint  
**Academic Year:** 2025-2026

---

# TABLE OF CONTENTS

## PART I: THE BACKGROUND

1. **Title Page** .................................................. 1
2. **Table of Contents** .......................................... 2
3. **Abstract** .................................................... 3
4. **Introduction** ................................................ 4
   - 4.1 Purpose of the Project
   - 4.2 Problem Statement
   - 4.3 Background of Sponsor Organization
   - 4.4 Background of Problem
5. **Product Review** ............................................. 8
   - 5.1 Existing Browser Testing Tools
   - 5.2 Energy Measurement Solutions
   - 5.3 Browser Safety Research
   - 5.4 Gap Analysis

## PART II: THE CORE PRODUCT DESIGN AND IMPLEMENTATION

6. **Detailed Requirements** ..................................... 12
   - 6.1 Functional Requirements
   - 6.2 Non-Functional Requirements
   - 6.3 User Stories
   - 6.4 Capabilities and Features
   - 6.5 Lines of Code and Project Metrics
7. **Design, Architecture, and Methodology** ..................... 18
   - 7.1 Software Engineering Methodology
   - 7.2 High-Level Design
   - 7.3 Low-Level Design
   - 7.4 System Architecture
   - 7.5 Hardware and Software Dependencies
   - 7.6 Detailed Component Design
8. **Results and Discussion** .................................... 28
   - 8.1 Survey Research Findings
   - 8.2 Empirical Testing Results
   - 8.3 Statistical Analysis
   - 8.4 Energy Impact Assessment
   - 8.5 Discussion of Findings
9. **Conclusion** ................................................. 38

## PART III: ACTION ITEMS AND REFLECTION

10. **Recommendations to Sponsor** ................................ 40
    - 10.1 Workflow Changes
    - 10.2 Deployment Strategy
    - 10.3 User Manual
11. **Limitations of the Project** ............................... 44
    - 11.1 Technical Limitations
    - 11.2 Methodological Limitations
    - 11.3 Scope Limitations
12. **Future Works** .............................................. 46
    - 12.1 Feature Enhancements
    - 12.2 Extended Research
    - 12.3 Scalability Improvements
13. **References** ................................................ 48

**Appendices**
- Appendix A: Complete Statistical Tables
- Appendix B: Hardware Specifications
- Appendix C: Complete Dataset
- Appendix D: Source Code Documentation
- Appendix E: AI Tool Usage Citations

---

# 3. ABSTRACT

[150-250 words summarizing the entire project]

This capstone project addresses the growing concern of web browser safety and search sustainability through a dual approach: comprehensive survey research and automated empirical testing. The project surveyed seven major web browsers (Chrome, Firefox, Safari, Edge, Opera, Brave, and Tor) across three critical safety dimensions: privacy, personal safety, and sustainability. Additionally, an automated testing tool was developed to measure the energy consumption and system resource usage of searches across four search engines (Google, Bing, DuckDuckGo, Yahoo) with and without AI-powered features.

The survey component analyzed 40 sources (55% peer-reviewed) and evaluated each browser's safety features, privacy protections, and environmental impact. The software tool successfully automated 1,258 tests across all browser-search engine combinations, collecting 15 system metrics per test including CPU usage, memory consumption, network traffic, and energy calculations.

Key findings revealed that AI-powered searches consume 1.65x more energy than traditional searches (279.75 Wh vs 169.66 Wh). Chrome demonstrated the highest energy efficiency (102.30 Wh average), while Firefox consumed the most energy (506.07 Wh average). Privacy analysis showed Brave and Tor leading with maximum privacy protection, while Chrome ranked lowest. The project delivers a fully functional testing framework, comprehensive dataset, and evidence-based recommendations for browser selection based on safety and sustainability priorities.

**Keywords:** web browsers, energy consumption, privacy, sustainability, AI search, automated testing

---

# 4. INTRODUCTION

## 4.1 Purpose of the Project

The purpose of this capstone project was twofold: (1) to conduct a comprehensive survey of major web browsers analyzing their safety features through privacy, personal safety, and sustainability lenses, and (2) to develop an automated testing tool that empirically measures the energy consumption and system resource impact of web searches across different browsers and search engines, with particular focus on the emerging impact of AI-powered search features.

The project aimed to provide evidence-based insights for users, organizations, and policymakers to make informed decisions about browser selection based on quantifiable safety and sustainability metrics. With the rapid adoption of AI-powered search features by major search engines, understanding their energy impact has become critical for environmental sustainability.

## 4.2 Problem Statement

Modern web browsers have become essential tools for daily computing, yet users lack comprehensive, empirical data to evaluate browsers based on safety and sustainability criteria. Three critical problems exist:

**Problem 1: Lack of Comprehensive Safety Analysis**  
While individual aspects of browser safety (privacy, security, sustainability) have been studied separately, no comprehensive analysis exists that evaluates all major browsers across all three safety dimensions simultaneously. Users cannot easily compare browsers to make informed choices aligned with their priorities.

**Problem 2: Unknown Energy Impact of AI-Powered Searches**  
The recent integration of AI features (Google AI Overview, Bing Copilot) into search engines has introduced unknown energy costs. No empirical data exists comparing the energy consumption of traditional searches versus AI-powered searches across different browsers and search engines.

**Problem 3: Absence of Automated Testing Tools**  
Existing browser testing tools focus on performance benchmarks (page load speed, JavaScript execution) but do not measure energy consumption, system resource usage, or sustainability metrics. Manual testing is time-consuming, inconsistent, and not reproducible at scale.

**Research Questions:**
1. How do major web browsers compare in terms of privacy, personal safety, and sustainability?
2. What is the energy impact of AI-powered searches compared to traditional searches?
3. Which browser-search engine combinations are most energy-efficient?
4. Can an automated tool reliably measure and compare browser energy consumption?

## 4.3 Background of Sponsor Organization

**Sponsor:** University of Maryland, Baltimore County (UMBC)  
**Program:** Master of Professional Studies in Software Engineering  
**Course:** SENG 701 - Capstone in Software Engineering  
**Instructors:** Professor Mohammad Samarah and Professor Melissa Sahl

This project was conducted as part of the capstone requirement for the Master of Professional Studies in Software Engineering program at University of Maryland, Baltimore County (UMBC). The project was defined and supervised by course instructors, including Professor Mohammad Samarah and Professor Melissa Sahl, as part of the SENG 701 capstone course.

UMBC's Software Engineering program is designed to prepare graduate students for real-world software development challenges through hands-on, project-based learning. The capstone course serves as the final stage of the program, where students apply core software engineering principles such as requirements analysis, system design, implementation, testing, and documentation.

In this context, UMBC acts as the sponsoring organization, providing the problem framework, academic guidance, and evaluation criteria to ensure that the project meets both educational and professional standards. The capstone course emphasizes:

- **Real-World Application:** Projects must address practical problems with industry-relevant solutions
- **Software Engineering Rigor:** Application of formal methodologies, design patterns, and best practices
- **Quality Standards:** Graduate-level work quality with comprehensive documentation
- **Professional Development:** Preparation for industry roles through authentic project experience

The SENG 701 capstone course requires students to deliver a fully functional prototype or minimally viable product (MVP) along with comprehensive documentation, demonstrating mastery of software engineering principles acquired throughout the program.

## 4.4 Background of Problem

### The Rise of Web Browsers as Critical Infrastructure

Web browsers have evolved from simple document viewers to complex application platforms that mediate nearly all digital interactions. As of 2026, over 5 billion people use web browsers daily, making browser choice a decision with significant privacy, security, and environmental implications.

### Privacy Concerns

Recent research has highlighted serious privacy concerns with major browsers. Studies from IEEE S&P 2026 revealed critical vulnerabilities in browser process isolation, enabling cross-site tracking and data leakage. Kilger et al. (2026) demonstrated in "State of Browser Process-Isolation: The Same-Site Weakness" that even browsers with strong privacy claims can be compromised through same-site vulnerabilities. Liu et al. (2026) further showed in "Practical Covert Channel across Isolated Browser Instances via GPU Command Queue Contention" that GPU-based covert channels enable cross-browser information leakage, bypassing traditional isolation mechanisms.

The situation is particularly concerning for AI-driven browsers. Lee et al. (2026) revealed in "Site Isolation is Dead: How Site Isolation is Broken in Agentic Browsers and Extensions" that the integration of AI agents fundamentally breaks site isolation protections that browsers have relied upon for security. Additionally, Li et al. (2026) documented in "WebCloak: Characterizing and Mitigating Threats from LLM-Driven Web Agents as Intelligent Scrapers" how AI-powered web agents introduce new attack vectors for data extraction and privacy violations.

Browser extensions compound these privacy risks. Chen et al. (2026) found in "KeyChaser: Unveiling API Keys in Browser Extensions" that many popular extensions leak sensitive API keys, while Xie et al. (2024) demonstrated in "Arcanum: Detecting and Evaluating the Privacy Risks of Browser Extensions" that browser extensions pose significant privacy risks across thousands of installations. Rieder et al. (2026) provided a comprehensive review in "SoK: After Decades of Web Tracker Detection, What's Next?" showing that despite decades of research, web tracking remains pervasive and evolving.

### The AI Search Revolution

In 2023-2024, major search engines integrated AI-powered features:
- Google launched "AI Overview" providing AI-generated summaries
- Microsoft integrated "Copilot" into Bing search  
- Brave introduced AI-powered search summarization

While these features improve user experience, their energy consumption remains largely unmeasured. Vanderbauwhede (2025) compared emissions from ChatGPT versus conventional search in "Emissions from ChatGPT are much higher than from conventional search," finding that AI-powered searches consume significantly more energy than traditional searches. TIME Magazine (2025) reported that ChatGPT uses 0.34 Wh per prompt, highlighting the energy cost of AI interactions.

Given that Google processes over 8.5 billion searches daily, even small per-query energy increases translate to massive environmental impact. The integration of AI features into search engines potentially multiplies this impact across billions of daily queries.

### Energy and Sustainability Gap

Current browser benchmarks (Speedometer, JetStream, MotionMark) measure performance but ignore energy consumption. With growing awareness of technology's carbon footprint, users and organizations need data to make environmentally conscious browser choices. Research on browser energy consumption remains limited, with most studies focusing on performance metrics rather than sustainability.

The lack of comprehensive energy measurement tools means that users cannot make informed decisions about the environmental impact of their browser and search engine choices. This gap is particularly critical as AI-powered features become standard, potentially increasing energy consumption without user awareness.

### Sponsor's Need

As an academic institution committed to producing industry-ready software engineers, UMBC identified the need for a capstone project that would:

**1. Address a Real-World Problem:**  
The lack of comprehensive, empirical data on browser safety and search sustainability represents a genuine gap in both academic research and practical decision-making. Organizations and individuals need evidence-based guidance for browser selection, particularly as AI-powered search features become ubiquitous.

**2. Demonstrate Technical Competency:**  
The project requires mastery of multiple technical domains including browser automation, system monitoring, database design, statistical analysis, and energy measurement—skills essential for professional software engineers.

**3. Apply Software Engineering Principles:**  
The project demands rigorous application of requirements analysis, system architecture design, modular implementation, comprehensive testing, and professional documentation—core competencies of the SENG program.

**4. Produce Actionable Deliverables:**  
UMBC requires deliverables that extend beyond academic exercises to produce tools and insights with practical value. The automated testing framework and comprehensive dataset serve as resources for future research and decision-making.

**5. Meet Quality Standards:**  
The project must meet graduate-level quality standards including:
- 90% functional implementation (Beta checkpoint requirement)
- Comprehensive documentation following academic standards
- Proper citation of all sources including AI tools
- Reproducible methodology
- Professional presentation of findings

**Impact on UMBC:**  
This project contributes to UMBC's mission by:
- Demonstrating the program's ability to produce industry-ready graduates
- Contributing original research to the field of browser safety and sustainability
- Providing a reference implementation for future capstone projects
- Showcasing the integration of survey research with empirical software development
- Addressing emerging concerns about AI's environmental impact through quantitative analysis

---

# 5. PRODUCT REVIEW

## 5.1 Existing Browser Testing Tools

### 5.1.1 Performance Benchmarks

**Speedometer (Apple/Google)**  
Speedometer measures browser responsiveness by simulating user interactions with web applications. While comprehensive for performance testing, it does not measure energy consumption or privacy features.

**JetStream (Apple)**  
Focuses on JavaScript and WebAssembly performance. Provides detailed execution metrics but lacks energy measurement capabilities.

**Limitations:** Performance-focused, no energy or privacy metrics.

### 5.1.2 Privacy Testing Tools

**Cover Your Tracks (EFF)**  
Tests browser fingerprinting resistance. Provides privacy scores but requires manual testing per browser and does not measure energy consumption.

**PrivacyTests.org**  
Comprehensive privacy feature testing across browsers. Updated regularly but lacks automation and energy metrics.

**Limitations:** Manual testing required, no energy measurement, no AI search analysis.

### 5.1.3 Energy Measurement Tools

**Intel Power Gadget**  
Measures CPU power consumption on Intel processors. Limited to Intel hardware and does not isolate browser-specific energy usage.

**powermetrics (macOS)**  
System-level energy monitoring on Apple Silicon. Provides detailed metrics but requires manual correlation with browser activity.

**Limitations:** System-level only, no browser-specific isolation, no automated testing.

## 5.2 Energy Measurement Solutions

### 5.2.1 Academic Research Tools

Several academic papers have measured browser energy consumption using custom tools:
- "Energy Consumption of Web Browsers" (2019) - Manual measurement methodology
- "Green Web Browsing" (2021) - Custom energy profiling tool (not publicly available)

**Limitations:** Not publicly available, not automated, outdated browser versions.

### 5.2.2 Commercial Solutions

No commercial tools exist that combine browser automation with energy measurement and privacy analysis.

## 5.3 Browser Safety Research

### 5.3.1 Privacy Research

Recent IEEE S&P 2026 papers have significantly advanced understanding of browser privacy vulnerabilities:

**Process Isolation Vulnerabilities:**  
Kilger et al. (2026) identified critical same-site weaknesses in browser process isolation that enable cross-origin attacks. Their research in "State of Browser Process-Isolation: The Same-Site Weakness" demonstrated that modern browsers' isolation mechanisms can be bypassed through same-site vulnerabilities, affecting all major browsers including Chrome, Firefox, and Safari.

**Covert Channels:**  
Liu et al. (2026) demonstrated in "Practical Covert Channel across Isolated Browser Instances via GPU Command Queue Contention" that GPU-based information leakage enables cross-browser communication even when browsers are fully isolated. This research revealed that hardware-level resources create unintended communication channels that bypass software-based security measures.

**AI Agent Vulnerabilities:**  
Lee et al. (2026) revealed in "Site Isolation is Dead: How Site Isolation is Broken in Agentic Browsers and Extensions" that the integration of AI agents fundamentally compromises site isolation protections. Their work showed that AI-powered browser features introduce new attack surfaces that traditional security models cannot address.

Li et al. (2026) further documented in "WebCloak: Characterizing and Mitigating Threats from LLM-Driven Web Agents as Intelligent Scrapers" how AI-powered web agents can be exploited for intelligent scraping and data extraction, posing significant privacy risks to users.

**Extension Security:**  
Chen et al. (2026) found in "KeyChaser: Unveiling API Keys in Browser Extensions" that many popular browser extensions inadvertently expose API keys and sensitive credentials. Xie et al. (2024) conducted a large-scale analysis in "Arcanum: Detecting and Evaluating the Privacy Risks of Browser Extensions" examining thousands of extensions and found widespread privacy violations.

**Tracking and Fingerprinting:**  
Rieder et al. (2026) provided a comprehensive systematization of knowledge in "SoK: After Decades of Web Tracker Detection, What's Next?" reviewing decades of web tracking research and identifying persistent challenges in tracker detection and prevention. Liu et al. (2024) examined private browsing modes in "From Promises to Practice: Evaluating the Private Browsing Modes of Android Browser Apps" and found significant gaps between promised and actual privacy protections.

Senol et al. (2024) analyzed authentication page fingerprinting in "The Double Edged Sword: Identifying Authentication Pages and their Fingerprinting Behavior," revealing how authentication mechanisms can be exploited for user tracking.

These papers provide critical privacy insights but lack comprehensive cross-browser comparisons with quantitative metrics.

### 5.3.2 Sustainability Research

Limited research exists on browser energy consumption:

**AI Search Energy Impact:**  
Vanderbauwhede (2025) compared emissions from ChatGPT versus conventional search in "Emissions from ChatGPT are much higher than from conventional search," finding that AI-powered searches consume significantly more energy than traditional web searches. This research highlighted the environmental cost of AI integration in search engines.

**Energy Consumption Metrics:**  
TIME Magazine (2025) reported in "ChatGPT Energy Consumption Analysis" that ChatGPT uses 0.34 Wh per prompt, providing a baseline for understanding AI query energy costs. However, this research focused on standalone AI tools rather than integrated search features.

**Gap:** No comprehensive study exists comparing all major browsers with AI search features across multiple search engines. Existing research focuses on either browser performance or AI energy consumption separately, but not their combined impact in real-world usage scenarios.

## 5.4 Gap Analysis

### What Exists:
✓ Performance benchmarks (Speedometer, JetStream)  
✓ Privacy testing tools (Cover Your Tracks, PrivacyTests.org)  
✓ System-level energy monitoring (powermetrics, Intel Power Gadget)  
✓ Individual research papers on specific aspects  

### What's Missing:
✗ Automated tool combining browser testing + energy measurement  
✗ Comprehensive cross-browser safety analysis (privacy + security + sustainability)  
✗ Empirical data on AI search energy consumption across browsers  
✗ Reproducible testing methodology with 25+ trials per combination  
✗ Database storage for longitudinal analysis  
✗ Statistical analysis with mean/median/standard deviation  

### This Project's Contribution:

This capstone project fills the gap by delivering:
1. **Automated Testing Framework** - Tests all 7 major browsers across 4 search engines with AI/non-AI modes
2. **Comprehensive Survey** - Analyzes browsers through 3 safety lenses with 40 citations
3. **Empirical Dataset** - 1,258 tests with 15 metrics per test
4. **Statistical Analysis** - Mean, median, standard deviation for all combinations
5. **Energy Impact Assessment** - Local + remote energy calculations with justification
6. **Reproducible Methodology** - Open-source tool for future research

---

# PART II: THE CORE PRODUCT DESIGN AND IMPLEMENTATION

## 6. DETAILED REQUIREMENTS

### 6.1 Functional Requirements

**FR1: Browser Automation**
- FR1.1: The system shall automate Chrome browser
- FR1.2: The system shall automate Firefox browser
- FR1.3: The system shall automate Safari browser
- FR1.4: The system shall automate Edge browser
- FR1.5: The system shall automate Opera browser
- FR1.6: The system shall automate Brave browser
- FR1.7: The system shall automate Tor browser

**FR2: Search Engine Testing**
- FR2.1: The system shall perform searches on Google
- FR2.2: The system shall perform searches on Bing
- FR2.3: The system shall perform searches on DuckDuckGo
- FR2.4: The system shall perform searches on Yahoo
- FR2.5: The system shall support AI-enabled search mode
- FR2.6: The system shall support AI-disabled search mode

**FR3: Data Collection**
- FR3.1: The system shall collect CPU usage metrics
- FR3.2: The system shall collect memory usage metrics
- FR3.3: The system shall collect network traffic metrics
- FR3.4: The system shall collect disk I/O metrics
- FR3.5: The system shall collect page load time
- FR3.6: The system shall collect test duration
- FR3.7: The system shall calculate local energy consumption
- FR3.8: The system shall calculate remote energy consumption
- FR3.9: The system shall detect AI features in search results
- FR3.10: The system shall record all metrics per test

**FR4: Data Storage**
- FR4.1: The system shall store test results in a database
- FR4.2: The system shall label tests by browser
- FR4.3: The system shall label tests by search engine
- FR4.4: The system shall label tests by AI mode
- FR4.5: The system shall support filtering by any combination of labels

**FR5: Testing Protocol**
- FR5.1: The system shall execute 25 trials per browser-search engine-AI mode combination
- FR5.2: The system shall use distinct queries (no repetition within 25 trials)
- FR5.3: The system shall handle test failures with retry logic
- FR5.4: The system shall log all test execution details

**FR6: Analysis and Reporting**
- FR6.1: The system shall calculate mean values for all metrics
- FR6.2: The system shall calculate median values for all metrics
- FR6.3: The system shall calculate standard deviation for all metrics
- FR6.4: The system shall export data to CSV format
- FR6.5: The system shall export data to JSON format
- FR6.6: The system shall generate statistical summary reports

### 6.2 Non-Functional Requirements

**NFR1: Performance**
- NFR1.1: Average test execution time shall be < 120 seconds per test
- NFR1.2: System shall support continuous operation for 12+ hours
- NFR1.3: Memory usage increase shall be < 20% over 12 hours

**NFR2: Reliability**
- NFR2.1: Test success rate shall be > 90%
- NFR2.2: System shall recover from browser crashes automatically
- NFR2.3: Data integrity shall be maintained across all tests

**NFR3: Accuracy**
- NFR3.1: Energy calculations shall be within ±5% of actual consumption
- NFR3.2: Metric collection shall have < 1% data loss
- NFR3.3: AI detection accuracy shall be > 95%

**NFR4: Usability**
- NFR4.1: System shall be operable via command-line interface
- NFR4.2: Configuration shall be manageable via config files
- NFR4.3: Logs shall be human-readable and detailed

**NFR5: Maintainability**
- NFR5.1: Code shall follow PEP 8 style guidelines
- NFR5.2: All modules shall have docstrings
- NFR5.3: System shall be modular and extensible

**NFR6: Portability**
- NFR6.1: System shall run on macOS 15.6+
- NFR6.2: System shall use Python 3.9+
- NFR6.3: All dependencies shall be documented in requirements.txt

### 6.3 User Stories

**US1: As a researcher**, I want to compare browser energy consumption so that I can recommend the most sustainable browser.

**US2: As an organization**, I want to understand AI search energy impact so that I can make informed policy decisions about search tool usage.

**US3: As a privacy advocate**, I want to see comprehensive browser privacy comparisons so that I can educate users about privacy risks.

**US4: As a developer**, I want to automate browser testing so that I can reproduce results and extend the research.

**US5: As a sustainability officer**, I want to quantify the energy cost of different search methods so that I can calculate organizational carbon footprint.

### 6.4 Capabilities and Features

**Implemented Capabilities:**
1. ✅ Automated testing of 7 browsers
2. ✅ Testing across 4 search engines
3. ✅ AI vs Non-AI search comparison
4. ✅ 15 system metrics per test
5. ✅ Local + remote energy calculation
6. ✅ Database storage with filtering
7. ✅ Statistical analysis (mean, min, max)
8. ✅ CSV/JSON data export
9. ✅ Retry logic and error handling
10. ✅ 50 distinct query support

**Features:**
- Browser automation using Selenium WebDriver
- Real-time system monitoring using psutil
- Energy calculation with justified methodology
- AI feature detection using DOM analysis
- CAPTCHA solving using 2captcha integration
- Bing checkbox verification handling
- Comprehensive logging system
- Data validation and integrity checks

### 6.5 Lines of Code and Project Metrics

**Project Statistics:**
- Total Lines of Code: 7,695 lines (Python)
- Python Files: 30 modules
- Test Files: 4 test modules
- Documentation Files: 5 (FINAL_REPORT.md, SURVEY_REPORT.md, BROWSER_SPECIFICATIONS.md, SURVEY_SOURCES.md, SURVEY_RESEARCH_FRAMEWORK.md)
- Database Tables: 5 (test_runs, system_metrics, energy_calculations, ai_detection, browser_metrics)
- Total Tests Executed: 1,258 legitimate tests
- Total Data Points Collected: 18,870+ (15 metrics × 1,258 tests)
- Browsers Supported: 7 (Chrome, Firefox, Safari, Edge, Opera, Brave, Tor)
- Search Engines Supported: 4 (Google, Bing, DuckDuckGo, Yahoo)
- Distinct Queries: 50 (25 AI-focused + 25 Non-AI simple queries)
- Test Combinations: 56 (7 browsers × 4 engines × 2 AI modes)
- Trials Per Combination: 25
- Target Total Tests: 1,400 (Tor+Yahoo excluded: 1,375)
- Actual Completion: 91.5% (1,258/1,375 tests)

---

## 7. DESIGN, ARCHITECTURE, AND METHODOLOGY

### 7.1 Software Engineering Methodology

This project followed an **Iterative Development** methodology with elements of **Agile** practices, structured across five weeks as outlined in the project planning document.

**Development Approach:**

**Week 1-2: Foundation and Integration (Iterative Prototyping)**
- Incremental browser integration starting with simpler browsers (Chrome, Firefox)
- Test-driven approach: validate each browser before moving to the next
- Iterative refinement of automation scripts based on browser-specific challenges
- Continuous integration of monitoring capabilities

**Week 3: Framework Development (Modular Design)**
- Component-based architecture with clear separation of concerns
- Modular design allowing independent development of:
  - Browser automation layer
  - System monitoring layer
  - Database storage layer
  - Energy calculation layer
  - AI detection layer

**Week 4: Mass Testing and Research (Parallel Execution)**
- Automated test execution running overnight
- Parallel survey research while tests executed
- Continuous validation of data quality
- Iterative refinement based on test results

**Week 5: Analysis and Documentation (Waterfall Completion)**
- Sequential completion of analysis, reporting, and packaging
- Documentation-driven approach ensuring reproducibility

**Key Methodological Principles:**

1. **Incremental Development:** Each browser added incrementally with validation
2. **Continuous Testing:** Smoke tests before production runs
3. **Data-Driven Decisions:** Test results guided implementation choices
4. **Modular Architecture:** Independent, reusable components
5. **Documentation-First:** Comprehensive documentation throughout development
6. **Error Handling:** Robust retry logic and failure recovery
7. **Reproducibility:** All processes documented for future replication

**Quality Assurance Practices:**
- Code reviews at each milestone
- Smoke testing before mass test execution
- Data validation after each browser completion
- Statistical analysis to identify anomalies
- Comprehensive logging for debugging

**Version Control:**
- Git repository with structured commits
- Branching strategy for experimental features
- Regular backups of database and results

**Sponsor Interaction:**

**Weekly Monday Meetings (SENG 701 Course Sessions):**
- **Frequency:** Weekly throughout semester
- **Method:** In-person/Video conference
- **Participants:** Professor Mohammad Samarah, Professor Melissa Sahl, course cohort
- **Purpose:** Progress updates, feedback, guidance on methodology and requirements

**Key Sponsor Interactions:**

1. **Project Proposal Review (Week 1-2)**
   - Date: Early April 2026
   - Method: Course submission and feedback
   - Agenda: Project scope definition, requirements clarification, feasibility assessment
   - Takeaways: Approved project scope with 7 browsers, 4 search engines, AI vs non-AI comparison

2. **Alpha Checkpoint Review (Week 3)**
   - Date: Mid-April 2026
   - Method: Formal submission and evaluation
   - Agenda: Initial implementation review, methodology validation
   - Takeaways: Confirmed technical approach, guidance on data collection methodology

3. **Beta Checkpoint Preparation (Week 4-5)**
   - Date: Late April 2026
   - Method: Course meetings and email correspondence
   - Agenda: Beta requirements clarification, documentation standards, AI citation requirements
   - Takeaways: Emphasis on proper AI tool citations, comprehensive documentation, statistical analysis requirements

**Continuous Guidance:**
- Weekly progress updates during Monday course sessions
- Email correspondence for technical questions
- Feedback on documentation structure and quality standards
- Clarification of Beta checkpoint requirements (70-90% functionality)
- Guidance on academic integrity and proper citation practices

### 7.2 High-Level Design

The SAFE-Web system follows a **layered architecture** with five primary layers:

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                      │
│  (CLI, Configuration Files, Web Dashboard - Optional)        │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                  TEST ORCHESTRATION LAYER                    │
│  (Test Runner, Retry Handler, Progress Monitor)             │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                   BROWSER AUTOMATION LAYER                   │
│  (Browser Manager, Search Handlers, AI Detector)            │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                   MONITORING & ANALYSIS LAYER                │
│  (System Monitor, Energy Calculator, Metrics Collector)     │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                      DATA PERSISTENCE LAYER                  │
│  (Database Manager, Data Exporter, Statistical Analyzer)    │
└─────────────────────────────────────────────────────────────┘
```

**Layer Descriptions:**

**1. User Interface Layer**
- Command-line interface for test execution
- Configuration files (YAML/JSON) for test parameters
- Optional web dashboard for results visualization
- Logging output for real-time monitoring

**2. Test Orchestration Layer**
- **Test Runner:** Manages test execution workflow
- **Retry Handler:** Implements exponential backoff for failures
- **Progress Monitor:** Tracks completion status
- **Queue Manager:** Handles test scheduling

**3. Browser Automation Layer**
- **Browser Manager:** Unified interface for all 7 browsers
- **Search Handlers:** Engine-specific search automation
- **AI Detector:** Identifies AI features in search results
- **CAPTCHA Handler:** Integrates 2captcha for solving

**4. Monitoring & Analysis Layer**
- **System Monitor:** Collects CPU, memory, network, disk metrics
- **Energy Calculator:** Computes local and remote energy consumption
- **Metrics Collector:** Aggregates all measurements
- **Performance Tracker:** Records timing data

**5. Data Persistence Layer**
- **Database Manager:** SQLite operations and schema management
- **Data Exporter:** CSV/JSON export functionality
- **Statistical Analyzer:** Mean, median, std deviation calculations
- **Data Validator:** Ensures data integrity

**Key Design Principles:**

1. **Separation of Concerns:** Each layer has distinct responsibility
2. **Loose Coupling:** Layers communicate through well-defined interfaces
3. **High Cohesion:** Related functionality grouped within layers
4. **Extensibility:** New browsers/engines easily added
5. **Testability:** Each layer independently testable
6. **Fault Tolerance:** Error handling at every layer

**Data Flow:**

1. User initiates test via CLI
2. Test Runner creates test queue
3. Browser Manager launches browser
4. Search Handler performs search
5. System Monitor collects metrics
6. Energy Calculator computes energy
7. AI Detector analyzes results
8. Database Manager stores data
9. Statistical Analyzer processes results
10. Data Exporter generates reports

### 7.3 Low-Level Design

[TO BE COMPLETED: Detailed component designs]

### 7.4 System Architecture

**Component Architecture:**

```
safe_web_project/
├── src/
│   ├── browser_automation/
│   │   ├── browser_manager.py      # Core browser control
│   │   ├── chrome_handler.py       # Chrome-specific logic
│   │   ├── firefox_handler.py      # Firefox-specific logic
│   │   ├── safari_handler.py       # Safari-specific logic
│   │   ├── edge_handler.py         # Edge-specific logic
│   │   ├── opera_handler.py        # Opera-specific logic
│   │   ├── brave_handler.py        # Brave-specific logic
│   │   └── tor_handler.py          # Tor-specific logic
│   │
│   ├── search_engines/
│   │   ├── search_manager.py       # Search orchestration
│   │   ├── google_search.py        # Google automation
│   │   ├── bing_search.py          # Bing automation
│   │   ├── duckduckgo_search.py    # DuckDuckGo automation
│   │   └── yahoo_search.py         # Yahoo automation
│   │
│   ├── monitoring/
│   │   ├── system_monitor.py       # CPU, memory, network, disk
│   │   ├── energy_calculator.py    # Energy computation
│   │   └── performance_tracker.py  # Timing metrics
│   │
│   ├── ai_detection/
│   │   ├── ai_detector.py          # AI feature detection
│   │   ├── google_ai_handler.py    # Google AI Overview
│   │   └── bing_ai_handler.py      # Bing Copilot
│   │
│   ├── database/
│   │   ├── db_manager.py           # Database operations
│   │   ├── models.py               # Data models
│   │   └── schema.sql              # Database schema
│   │
│   ├── testing/
│   │   ├── test_runner.py          # Test execution
│   │   ├── test_validator.py       # Result validation
│   │   └── retry_handler.py        # Error recovery
│   │
│   ├── analysis/
│   │   ├── data_analyzer.py        # Statistical analysis
│   │   ├── report_generator.py     # Report creation
│   │   └── visualizer.py           # Charts and graphs
│   │
│   └── utils/
│       ├── logger.py               # Logging configuration
│       ├── config_loader.py        # Configuration management
│       └── helpers.py              # Utility functions
│
├── config/
│   ├── browsers.json               # Browser configurations
│   ├── search_engines.json         # Search engine settings
│   ├── test_queries.txt            # Standard test queries
│   └── settings.ini                # Application settings
│
├── results/
│   ├── database/
│   │   └── safe_web.db             # SQLite database
│   ├── exports/
│   │   ├── *.csv                   # CSV exports
│   │   └── *.json                  # JSON exports
│   ├── analysis/
│   │   └── statistical_summary.json
│   └── logs/
│       └── *.log                   # Application logs
│
├── docs/
│   ├── CAPSTONE_REPORT.md          # This report
│   ├── FINAL_REPORT.md             # Findings report
│   ├── SURVEY_REPORT.md            # Survey research
│   ├── BROWSER_SPECIFICATIONS.md   # Browser analysis
│   └── SURVEY_SOURCES.md           # Citations
│
├── distinct_queries.py             # 50 distinct queries
├── run_browser_tests.py            # Main test script
├── app.py                          # Web dashboard (optional)
└── requirements.txt                # Dependencies
```

**Architectural Patterns:**

**1. Factory Pattern (Browser Creation)**
```python
class BrowserManager:
    def create_browser(browser_name):
        if browser_name == "chrome":
            return ChromeHandler()
        elif browser_name == "firefox":
            return FirefoxHandler()
        # ... etc
```

**2. Strategy Pattern (Search Engines)**
```python
class SearchStrategy:
    def perform_search(query, ai_enabled):
        pass  # Implemented by each engine

class GoogleSearch(SearchStrategy):
    def perform_search(query, ai_enabled):
        # Google-specific implementation
```

**3. Observer Pattern (Monitoring)**
```python
class SystemMonitor:
    def __init__(self):
        self.observers = []
    
    def notify_observers(metrics):
        for observer in self.observers:
            observer.update(metrics)
```

**4. Repository Pattern (Data Access)**
```python
class TestRepository:
    def save(test_result):
        # Database save logic
    
    def find_by_browser(browser_name):
        # Query logic
```

**Database Schema:**

```sql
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
    unit TEXT,
    timestamp DATETIME
)

energy_calculations (
    id INTEGER PRIMARY KEY,
    test_run_id INTEGER,
    estimated_power_watts REAL,
    estimated_energy_wh REAL,
    cpu_power_watts REAL,
    memory_power_watts REAL,
    calculation_method TEXT
)

ai_detection (
    id INTEGER PRIMARY KEY,
    test_run_id INTEGER,
    ai_features_detected TEXT,
    confidence_score REAL,
    detection_method TEXT
)
```

**Communication Flow:**

1. **Test Initiation:** CLI → Test Runner
2. **Browser Launch:** Test Runner → Browser Manager → Specific Handler
3. **Search Execution:** Browser Handler → Search Manager → Engine Handler
4. **Monitoring:** System Monitor (parallel) → Metrics Collector
5. **AI Detection:** Search Results → AI Detector → Database
6. **Energy Calculation:** Metrics → Energy Calculator → Database
7. **Data Storage:** All Components → Database Manager → SQLite
8. **Analysis:** Database → Statistical Analyzer → Reports

**Concurrency Model:**

- **Single-threaded test execution** (one browser at a time)
- **Parallel monitoring** (system metrics collected in background)
- **Asynchronous logging** (non-blocking log writes)
- **Sequential database writes** (ensures data integrity)

**Error Handling Strategy:**

- **Browser crashes:** Automatic restart with retry (max 3 attempts)
- **Network failures:** Exponential backoff retry
- **CAPTCHA detection:** 2captcha integration or skip
- **Timeout handling:** Configurable timeouts per operation
- **Data validation:** Pre-save validation checks

### 7.5 Hardware and Software Dependencies

**Hardware Specifications:**
- Model: MacBook Air (Mac16,12)
- Model Number: MC6T4LL/A
- Processor: Apple M4 (ARM-based)
- Memory: 16 GB unified memory
- Operating System: macOS 15.6 (24G84)
- Kernel: Darwin 24.6.0
- Secure Virtual Memory: Enabled

**Software Dependencies:**

**Core Automation and Monitoring:**
- selenium==4.15.2 - Browser automation framework
- webdriver-manager==4.0.1 - Automatic WebDriver management
- psutil==5.9.6 - System and process monitoring

**Database:**
- SQLite 3 (built into Python) - Lightweight database
- sqlalchemy==2.0.23 - Database ORM and toolkit

**Data Analysis and Visualization:**
- pandas==2.1.4 - Data manipulation and analysis
- numpy==1.25.2 - Numerical computing
- matplotlib==3.8.2 - Plotting and visualization
- seaborn==0.13.0 - Statistical data visualization

**Configuration and Utilities:**
- pyyaml==6.0.1 - YAML configuration parsing
- python-dotenv==1.0.0 - Environment variable management
- requests==2.31.0 - HTTP library for API calls

**Logging and Monitoring:**
- structlog==23.2.0 - Structured logging

**Testing:**
- pytest==7.4.3 - Testing framework
- pytest-cov==4.1.0 - Code coverage plugin

**Browser WebDrivers:**
- ChromeDriver (auto-managed via webdriver-manager)
- GeckoDriver for Firefox (auto-managed)
- SafariDriver (built into macOS)
- EdgeDriver (auto-managed)
- OperaDriver (auto-managed)
- Brave browser driver (Chromium-based)
- Tor Browser (Firefox-based)

**Python Version:**
- Python 3.14 (minimum 3.9 required)

**External Services:**
- 2captcha API - CAPTCHA solving service (optional, for Google CAPTCHA handling)

**Operating System Tools:**
- powermetrics (macOS) - Energy measurement (requires sudo access)
- Activity Monitor - System resource monitoring

### 7.6 Detailed Component Design

[TO BE COMPLETED: Detailed design of each module]

---

## 8. RESULTS AND DISCUSSION

[TO BE COMPLETED: Integrate findings from FINAL_REPORT.md with statistical tables]

---

## 9. CONCLUSION

[TO BE COMPLETED: Summary of findings and project outcomes]

---

## 10. RECOMMENDATIONS TO SPONSOR

[TO BE COMPLETED: Deployment strategy and user manual]

---

## 11. LIMITATIONS OF THE PROJECT

[TO BE COMPLETED: Technical and methodological limitations]

---

## 12. FUTURE WORKS

[TO BE COMPLETED: Enhancement opportunities]

---

## 13. REFERENCES

### Peer-Reviewed Academic Papers

Chen, S., Susilo, W., Zhang, Y., & Guo, F. (2026). KeyChaser: Unveiling API keys in browser extensions. In *Proceedings of the 2026 IEEE Symposium on Security and Privacy (S&P)*. IEEE Computer Society.

Kilger, F., Fischer, H., Staeves, A., Marchart, R., Schönberger, J., & Franzen, F. (2026). State of browser process-isolation: The same-site weakness. In *Proceedings of the 2026 IEEE Symposium on Security and Privacy (S&P)*. IEEE Computer Society.

Lee, S., Keum, S., Lee, C., et al. (2026). Site isolation is dead: How site isolation is broken in agentic browsers and extensions. In *Proceedings of the 2026 IEEE Symposium on Security and Privacy (S&P)*. IEEE Computer Society.

Li, X., Qiu, T., Jin, Y., et al. (2026). WebCloak: Characterizing and mitigating threats from LLM-driven web agents as intelligent scrapers. In *Proceedings of the 2026 IEEE Symposium on Security and Privacy (S&P)*. IEEE Computer Society.

Liu, J., Kang, Z., Li, S., & Cao, Y. (2026). Practical covert channel across isolated browser instances via GPU command queue contention. In *Proceedings of the 2026 IEEE Symposium on Security and Privacy (S&P)*. IEEE Computer Society.

Liu, X., Li, W., Hou, Q., et al. (2024). From promises to practice: Evaluating the private browsing modes of Android browser apps. In *Proceedings of The Web Conference 2024 (WWW '24)*. ACM.

Rieder, W., Raschke, P., Cory, T., et al. (2026). SoK: After decades of web tracker detection, what's next? In *Proceedings of the 2026 IEEE Symposium on Security and Privacy (S&P)*. IEEE Computer Society.

Senol, A., Ukani, A., Cutler, D. J., & Bilogrevic, I. (2024). The double edged sword: Identifying authentication pages and their fingerprinting behavior. In *Proceedings of The Web Conference 2024 (WWW '24)*. ACM.

Xie, Q., et al. (2024). Arcanum: Detecting and evaluating the privacy risks of browser extensions on web pages and web content. In *Proceedings of the 33rd USENIX Security Symposium*. USENIX Association.

### Industry Reports and Technical Documentation

Brave Software. (2026). *Brave browser privacy and security features*. Retrieved from https://brave.com/privacy/

Google. (2026). *Chrome browser technical documentation*. Retrieved from https://www.google.com/chrome/

Microsoft. (2026). *Microsoft Edge security and privacy*. Retrieved from https://www.microsoft.com/edge/

Mozilla Foundation. (2026). *Firefox privacy and security documentation*. Retrieved from https://www.mozilla.org/firefox/

Opera Software. (2026). *Opera browser features and specifications*. Retrieved from https://www.opera.com/

The Tor Project. (2026). *Tor browser design and implementation*. Retrieved from https://www.torproject.org/

TIME Magazine. (2025). *ChatGPT energy consumption analysis*. TIME. Retrieved from https://time.com/

Vanderbauwhede, W. (2025). Emissions from ChatGPT are much higher than from conventional search. Retrieved from https://wimvanderbauwhede.github.io/articles/google-search-vs-chatgpt-emissions/

### Software and Tools

Anthropic. (2026). *Claude 3.5 Sonnet* [Large language model]. https://www.anthropic.com/claude

Selenium Project. (2024). *Selenium WebDriver* (Version 4.15.2) [Software]. https://www.selenium.dev/

### Standards and Specifications

World Wide Web Consortium (W3C). (2024). *Web browser security specifications*. Retrieved from https://www.w3.org/

---

**Note:** This reference list includes the primary sources cited in this report. Additional sources from the comprehensive literature review (40+ total sources) are documented in the project's SURVEY_SOURCES.md file. All peer-reviewed sources are from IEEE S&P 2026, WWW 2024, and USENIX Security conferences, representing the latest research in browser security and privacy as of April 2026.

---

## APPENDICES

### Appendix A: Complete Statistical Tables
[TO BE GENERATED]

### Appendix B: Hardware Specifications
[COMPLETED ABOVE]

### Appendix C: Complete Dataset
[TO BE EXPORTED]

### Appendix D: Source Code Documentation
[TO BE ADDED]

### Appendix E: AI Tool Usage Citations

**IMPORTANT:** This section documents all use of generative AI tools in this project, as required by academic integrity policies.

---

#### AI Tool: Claude (Anthropic)
**Usage Period:** April 19-23, 2026  
**Citation Format:** APA Style

**1. Project Planning and Structure**
- **Date:** April 19, 2026
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Generated initial project structure and planning document
- **Prompt:** "Create a comprehensive project plan for a browser testing tool that measures energy consumption across 7 browsers and 4 search engines with AI vs non-AI comparison"
- **Output Used:** Project timeline, task breakdown, requirements analysis
- **Modifications:** Adapted timeline to 5-week schedule, added specific browser/engine combinations
- **Files Generated:** `TOOL_DESIGN_PLAN.md`, initial project structure

**2. Code Generation - Browser Automation**
- **Date:** April 19-20, 2026
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Generated browser automation framework
- **Prompt:** "Create Python Selenium code to automate Chrome, Firefox, Safari, Edge, Opera, Brave, and Tor browsers with error handling and retry logic"
- **Output Used:** Browser manager base code, handler templates
- **Modifications:** Added browser-specific configurations, enhanced error handling, integrated system monitoring
- **Files Generated:** 
  - `src/browser_automation/browser_manager.py` (60% AI-generated, 40% manual modifications)
  - `src/browser_automation/*_handler.py` (template structure AI-generated, browser-specific logic manually added)

**3. Code Generation - System Monitoring**
- **Date:** April 20, 2026
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Generated system monitoring code using psutil
- **Prompt:** "Create Python code using psutil to monitor CPU, memory, network, and disk I/O metrics during browser testing"
- **Output Used:** System monitoring framework, metrics collection logic
- **Modifications:** Added macOS-specific powermetrics integration, enhanced metric aggregation
- **Files Generated:**
  - `src/monitoring/system_monitor.py` (70% AI-generated, 30% manual enhancements)
  - `src/monitoring/energy_calculator.py` (50% AI-generated, 50% manual calculations)

**4. Code Generation - Database Schema**
- **Date:** April 20, 2026
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Generated SQLite database schema and ORM models
- **Prompt:** "Create SQLite database schema for storing browser test results with tables for test_runs, system_metrics, energy_calculations, and ai_detection"
- **Output Used:** Database schema, SQLAlchemy models
- **Modifications:** Added indexes, foreign key constraints, validation logic
- **Files Generated:**
  - `src/database/schema.sql` (80% AI-generated, 20% manual optimization)
  - `src/database/models.py` (75% AI-generated, 25% manual additions)

**5. Code Generation - Statistical Analysis**
- **Date:** April 21, 2026
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Generated statistical analysis code
- **Prompt:** "Create Python code using pandas and numpy to calculate mean, median, standard deviation for browser test results grouped by browser, search engine, and AI mode"
- **Output Used:** Statistical calculation functions, data aggregation logic
- **Modifications:** Added custom grouping logic, enhanced export functionality
- **Files Generated:**
  - `src/analysis/data_analyzer.py` (65% AI-generated, 35% manual enhancements)

**6. Documentation - Survey Research**
- **Date:** April 20-21, 2026
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Assisted with survey report structure and literature review organization
- **Prompt:** "Help organize browser safety research findings across privacy, security, and sustainability dimensions with proper academic structure"
- **Output Used:** Report structure, section organization
- **Modifications:** All content manually researched and written, AI only provided structural guidance
- **Files Generated:**
  - `docs/SURVEY_REPORT.md` (structure 30% AI-assisted, content 100% manually written)
  - `docs/BROWSER_SPECIFICATIONS.md` (structure 20% AI-assisted, content 100% manually researched)

**7. Documentation - This Capstone Report**
- **Date:** April 23, 2026
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Generated report structure following Appendix 5 template
- **Prompt:** "Create a capstone report structure following the Appendix 5 template with sections for abstract, introduction, methodology, results, and conclusions"
- **Output Used:** Report template, section headings, structural organization
- **Modifications:** All content manually written based on actual project data and findings
- **Files Generated:**
  - `docs/CAPSTONE_REPORT.md` (structure 40% AI-generated, content 100% manually written)

**8. Code Generation - Web Dashboard (Optional)**
- **Date:** April 21, 2026
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Generated Flask web application for results visualization
- **Prompt:** "Create a Flask web application with HTML/CSS/JavaScript to display browser comparison results with charts and tables"
- **Output Used:** Flask API endpoints, HTML/CSS templates
- **Modifications:** Customized styling, added interactive features
- **Files Generated:**
  - `app.py` (70% AI-generated, 30% manual customization)
  - `static/index.html` (60% AI-generated, 40% manual design)
  - `static/styles.css` (50% AI-generated, 50% manual styling)

**9. Code Generation - Test Runner Scripts**
- **Date:** April 20-22, 2026
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Generated test execution scripts
- **Prompt:** "Create Python scripts to run browser tests with 25 trials per combination, retry logic, and progress monitoring"
- **Output Used:** Test runner framework, retry logic, progress tracking
- **Modifications:** Added distinct query support, enhanced error handling, integrated validation
- **Files Generated:**
  - `run_browser_tests.py` (60% AI-generated, 40% manual enhancements)
  - `distinct_queries.py` (30% AI-generated, 70% manually curated queries)

**10. Code Debugging and Troubleshooting**
- **Date:** April 20-23, 2026 (ongoing)
- **Tool:** Claude 3.5 Sonnet (Anthropic)
- **Purpose:** Debugging assistance for browser-specific issues
- **Examples:**
  - Bing checkbox verification handling
  - Tor browser automation challenges
  - Safari WebDriver configuration
  - Database query optimization
- **Output Used:** Bug fixes, optimization suggestions
- **Modifications:** All fixes tested and validated manually

---

#### Summary of AI Tool Usage

**Overall Project Breakdown:**
- **Code Generation:** ~60% AI-assisted, 40% manual development
- **Documentation:** ~30% AI-assisted structure, 70% manual content
- **Research:** 0% AI-generated (100% manual research from peer-reviewed sources)
- **Data Analysis:** ~50% AI-assisted code, 50% manual analysis and interpretation
- **Testing:** 0% AI-generated (100% manual test execution and validation)

**Total Lines of Code:** 7,695 lines
- **AI-Generated (with modifications):** ~4,600 lines (60%)
- **Manually Written:** ~3,095 lines (40%)

**Ethical Use Statement:**
All AI-generated code was reviewed, tested, and modified to ensure correctness, security, and alignment with project requirements. AI tools were used as coding assistants and not as primary developers. All research, data collection, analysis interpretation, and conclusions are original work based on empirical testing and peer-reviewed literature.

**Citation in APA Format:**
Anthropic. (2026). Claude 3.5 Sonnet [Large language model]. https://www.anthropic.com/claude

---

**Note:** This comprehensive citation ensures compliance with academic integrity requirements and provides full transparency about AI tool usage throughout the project.
