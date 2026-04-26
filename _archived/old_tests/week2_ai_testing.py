"""
Week 2 Comprehensive Testing: AI Detection and Mass Data Collection
Aligns with project requirements for AI vs non-AI comparison
"""

import logging
import time
import sys
import os
from datetime import datetime

# Add project path
sys.path.append('.')
from src.browser_automation.browser_manager import BrowserManager
from src.monitoring.system_monitor import SystemMonitor
from src.database.db_manager import DatabaseManager
from src.ai_detection.ai_detector import AIDetector

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('week2_testing.log'),
        logging.StreamHandler()
    ]
)

class Week2Tester:
    """Comprehensive testing for Week 2 requirements"""
    
    def __init__(self):
        self.db = DatabaseManager()
        self.logger = logging.getLogger(__name__)
        
        # Test configuration matching project requirements
        self.browsers = ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave']
        self.search_engines = ['google', 'bing', 'duckduckgo', 'yahoo']
        self.test_queries = [
            'climate change effects',
            'artificial intelligence future',
            'renewable energy solutions',
            'cybersecurity best practices',
            'machine learning applications'
        ]
        
        # Track results
        self.results = {
            'total_tests': 0,
            'successful_tests': 0,
            'ai_detected_tests': 0,
            'browser_results': {},
            'search_engine_results': {},
            'ai_availability_matrix': {}
        }
    
    def run_ai_detection_test(self, browser, search_engine, query, enable_ai=False):
        """Run single AI detection test"""
        try:
            self.logger.info(f"Testing {browser} + {search_engine} (AI: {enable_ai}) - Query: {query}")
            
            # Initialize components
            bm = BrowserManager()
            monitor = SystemMonitor()
            
            # Create test run in database
            test_id = self.db.create_test_run(
                browser_name=browser,
                search_engine=search_engine,
                ai_enabled=enable_ai,
                query=query
            )
            
            # Start monitoring
            monitor.start_monitoring()
            start_time = time.time()
            
            # Launch browser and perform search
            bm.launch_browser(browser)
            
            # Get AI detector
            ai_detector = AIDetector(bm.driver)
            
            # Navigate to search engine
            search_urls = {
                'google': 'https://www.google.com',
                'bing': 'https://www.bing.com',
                'duckduckgo': 'https://duckduckgo.com',
                'yahoo': 'https://search.yahoo.com'
            }
            
            bm.navigate_to_url(search_urls[search_engine])
            
            # Perform search
            search_result = bm.perform_search(search_engine, query)
            
            # Force AI mode if requested
            if enable_ai:
                ai_detector.force_ai_mode(search_engine)
                time.sleep(3)  # Wait for AI features
            
            # Detect AI features
            ai_result = ai_detector.detect_ai_features(search_engine)
            
            # Calculate duration
            duration = time.time() - start_time
            
            # Stop monitoring
            metrics = monitor.stop_monitoring()
            
            # Update database
            status = 'completed' if search_result else 'failed'
            self.db.update_test_run(test_id, status, duration)
            
            # Save metrics
            if metrics:
                self.db.save_system_metrics(test_id, metrics)
                self.db.save_energy_calculation(test_id, metrics)
            
            # Save AI detection results
            self.db.save_ai_detection(test_id, ai_result)
            
            # Close browser
            bm.close_browser()
            
            # Update results tracking
            self.results['total_tests'] += 1
            if search_result:
                self.results['successful_tests'] += 1
            if ai_result.get('ai_detected'):
                self.results['ai_detected_tests'] += 1
            
            # Track by browser
            if browser not in self.results['browser_results']:
                self.results['browser_results'][browser] = {'total': 0, 'ai_detected': 0}
            self.results['browser_results'][browser]['total'] += 1
            if ai_result.get('ai_detected'):
                self.results['browser_results'][browser]['ai_detected'] += 1
            
            # Track AI availability matrix
            if search_engine not in self.results['ai_availability_matrix']:
                self.results['ai_availability_matrix'][search_engine] = {}
            self.results['ai_availability_matrix'][search_engine][browser] = ai_result.get('ai_detected', False)
            
            self.logger.info(f"✅ Test completed: AI detected = {ai_result.get('ai_detected')}")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Test failed: {e}")
            try:
                bm.close_browser()
            except:
                pass
            return False
    
    def run_comprehensive_ai_tests(self):
        """Run comprehensive AI detection tests"""
        self.logger.info("🚀 Starting Week 2 Comprehensive AI Detection Tests")
        
        total_combinations = len(self.browsers) * len(self.search_engines) * 2  # AI on/off
        current_test = 0
        
        for browser in self.browsers:
            for search_engine in self.search_engines:
                for ai_mode in [False, True]:  # Test both AI disabled and enabled
                    current_test += 1
                    self.logger.info(f"Progress: {current_test}/{total_combinations}")
                    
                    # Use first query for systematic testing
                    query = self.test_queries[0]
                    
                    success = self.run_ai_detection_test(browser, search_engine, query, ai_mode)
                    
                    if not success:
                        self.logger.warning(f"Failed: {browser} + {search_engine} (AI: {ai_mode})")
                    
                    # Brief pause between tests
                    time.sleep(2)
        
        self.print_results()
    
    def run_sample_trials(self, num_trials=5):
        """Run sample trials for key combinations"""
        self.logger.info(f"🎯 Running {num_trials} sample trials for key combinations")
        
        # Focus on browsers/engines with AI features
        key_combinations = [
            ('chrome', 'google'),
            ('firefox', 'google'),
            ('edge', 'bing'),
            ('chrome', 'bing'),
            ('safari', 'google')
        ]
        
        for browser, search_engine in key_combinations:
            for trial in range(num_trials):
                query = self.test_queries[trial % len(self.test_queries)]
                
                # Test both AI modes
                for ai_mode in [False, True]:
                    self.logger.info(f"Trial {trial+1}/{num_trials}: {browser} + {search_engine} (AI: {ai_mode})")
                    self.run_ai_detection_test(browser, search_engine, query, ai_mode)
                    time.sleep(1)
    
    def print_results(self):
        """Print comprehensive test results"""
        print("\n" + "="*80)
        print("WEEK 2 AI DETECTION TEST RESULTS")
        print("="*80)
        
        print(f"📊 Total Tests: {self.results['total_tests']}")
        print(f"✅ Successful: {self.results['successful_tests']}")
        print(f"🤖 AI Detected: {self.results['ai_detected_tests']}")
        print(f"📈 Success Rate: {(self.results['successful_tests']/self.results['total_tests']*100):.1f}%")
        print(f"🧠 AI Detection Rate: {(self.results['ai_detected_tests']/self.results['total_tests']*100):.1f}%")
        
        print("\n🌐 Browser AI Detection Results:")
        for browser, data in self.results['browser_results'].items():
            ai_rate = (data['ai_detected'] / data['total'] * 100) if data['total'] > 0 else 0
            print(f"  {browser}: {data['ai_detected']}/{data['total']} ({ai_rate:.1f}%)")
        
        print("\n🔍 AI Availability Matrix:")
        for engine, browsers in self.results['ai_availability_matrix'].items():
            print(f"  {engine}:")
            for browser, has_ai in browsers.items():
                status = "✅" if has_ai else "❌"
                print(f"    {browser}: {status}")
        
        print("\n" + "="*80)

def main():
    """Main execution function"""
    tester = Week2Tester()
    
    print("Week 2 Testing Options:")
    print("1. Comprehensive AI Detection Tests (all combinations)")
    print("2. Sample Trials (5 trials for key combinations)")
    print("3. Quick Test (single combination)")
    
    choice = input("Select option (1-3): ").strip()
    
    if choice == "1":
        tester.run_comprehensive_ai_tests()
    elif choice == "2":
        tester.run_sample_trials()
    elif choice == "3":
        tester.run_ai_detection_test('chrome', 'google', 'artificial intelligence', True)
        tester.print_results()
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()