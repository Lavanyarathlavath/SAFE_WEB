#!/usr/bin/env python3
"""
Test Runner Module - Week 3 Day 11
SAFE-Web Testing Framework
"""

import time
import logging
from datetime import datetime
from typing import Dict, List, Optional
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.browser_automation.browser_manager import BrowserManager
from src.monitoring.system_monitor import SystemMonitor
from src.database.db_manager import DatabaseManager
from src.ai_detection.ai_detector import AIDetector

class TestRunner:
    def __init__(self):
        self.browser_manager = BrowserManager()
        self.system_monitor = SystemMonitor()
        self.db_manager = DatabaseManager()
        # AIDetector will be initialized per test with browser instance
        
        # Test configuration
        self.browsers = ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave', 'tor']
        self.search_engines = ['google', 'bing', 'duckduckgo', 'yahoo']
        self.trials_per_combination = 25
        
        # Test queries
        self.ai_queries = [
            "What are the environmental impacts of climate change on ocean ecosystems?",
            "How does artificial intelligence affect job markets?",
            "What are the health benefits of renewable energy?",
            "Explain quantum computing applications in healthcare",
            "What are sustainable transportation solutions?"
        ]
        
        self.regular_queries = [
            "weather today",
            "news headlines",
            "stock market", 
            "sports scores",
            "movie times"
        ]
        
        # Test queue management
        self.test_queue = []
        self.completed_tests = []
        self.failed_tests = []
        
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)

    def generate_test_queue(self):
        """Generate complete test queue for 25 trials per combination"""
        self.test_queue = []
        
        for browser in self.browsers:
            for search_engine in self.search_engines:
                for trial in range(1, self.trials_per_combination + 1):
                    # AI-enabled test
                    ai_query = self.ai_queries[trial % len(self.ai_queries)]
                    self.test_queue.append({
                        'browser': browser,
                        'search_engine': search_engine,
                        'query': ai_query,
                        'trial': trial,
                        'test_type': 'ai_enabled',
                        'test_id': f"{browser}_{search_engine}_ai_{trial}"
                    })
                    
                    # Regular test
                    regular_query = self.regular_queries[trial % len(self.regular_queries)]
                    self.test_queue.append({
                        'browser': browser,
                        'search_engine': search_engine,
                        'query': regular_query,
                        'trial': trial,
                        'test_type': 'regular',
                        'test_id': f"{browser}_{search_engine}_regular_{trial}"
                    })
        
        self.logger.info(f"Generated {len(self.test_queue)} tests")
        return len(self.test_queue)

    def execute_single_test(self, test_config: Dict) -> Dict:
        """Execute single test with comprehensive monitoring"""
        test_id = test_config['test_id']
        
        try:
            # Start monitoring
            self.system_monitor.start_monitoring()
            start_time = time.time()
            
            # Launch browser and execute search
            self.browser_manager.launch_browser(test_config['browser'])
            browser_instance = self.browser_manager.driver
            
            if not browser_instance:
                raise Exception(f"Failed to launch {test_config['browser']} browser")
            
            # Perform search using BrowserManager's method
            search_success = self.browser_manager.perform_search(
                test_config['search_engine'], 
                test_config['query']
            )
            
            if not search_success:
                raise Exception(f"Search failed on {test_config['search_engine']}")
            
            time.sleep(2)  # Wait for results to load
            
            # AI detection for AI-enabled tests
            ai_result = None
            if test_config['test_type'] == 'ai_enabled' and browser_instance:
                try:
                    ai_detector = AIDetector(browser_instance)
                    ai_result = ai_detector.detect_ai_features(test_config['search_engine'])
                except Exception as e:
                    self.logger.warning(f"AI detection failed: {str(e)}")
                    ai_result = None
            
            # Stop monitoring and collect metrics
            end_time = time.time()
            self.system_monitor.stop_monitoring()
            metrics = self.system_monitor.calculate_statistics()
            duration = end_time - start_time
            
            # Calculate energy consumption
            cpu_usage = metrics.get('cpu_stats', {}).get('mean', 0) if metrics else 0
            memory_usage = metrics.get('memory_stats', {}).get('mean_percent', 0) if metrics else 0
            estimated_energy = (cpu_usage * 0.1 + memory_usage * 0.05) * duration
            
            # Save to database
            test_run_id = self.db_manager.create_test_run(
                browser_name=test_config['browser'],
                search_engine=test_config['search_engine'],
                ai_enabled=(test_config['test_type'] == 'ai_enabled'),
                query=test_config['query'],
                duration=duration,
                success=True
            )
            
            self.db_manager.save_system_metrics(test_run_id, metrics)
            self.db_manager.save_energy_calculation(test_run_id, {
                'estimated_energy_wh': estimated_energy,
                'calculation_method': 'simple_cpu_memory_estimation'
            })
            
            if ai_result:
                self.db_manager.save_ai_detection(test_run_id, ai_result)
            
            self.browser_manager.close_browser()
            
            result = {
                'test_id': test_id,
                'success': True,
                'duration': duration,
                'energy': estimated_energy,
                'ai_detected': ai_result is not None,
                'metrics': metrics
            }
            
            self.completed_tests.append(result)
            self.logger.info(f"✅ {test_id} completed")
            
            return result
            
        except Exception as e:
            self.logger.error(f"❌ {test_id} failed: {str(e)}")
            
            failure = {
                'test_id': test_id,
                'success': False,
                'error': str(e),
                'config': test_config
            }
            
            self.failed_tests.append(failure)
            return failure

    def run_test_batch(self, batch_size: int = 50) -> Dict:
        """Execute tests in batches with progress tracking"""
        if not self.test_queue:
            self.generate_test_queue()
        
        total_tests = len(self.test_queue)
        completed = 0
        
        self.logger.info(f"Starting batch execution: {total_tests} tests")
        start_time = datetime.now()
        
        for i, test_config in enumerate(self.test_queue):
            result = self.execute_single_test(test_config)
            completed += 1
            
            # Progress update every batch_size tests
            if completed % batch_size == 0:
                progress = (completed / total_tests) * 100
                elapsed = datetime.now() - start_time
                self.logger.info(f"Progress: {completed}/{total_tests} ({progress:.1f}%) | Elapsed: {elapsed}")
        
        end_time = datetime.now()
        duration = end_time - start_time
        
        summary = {
            'total_tests': total_tests,
            'completed': len(self.completed_tests),
            'failed': len(self.failed_tests),
            'success_rate': (len(self.completed_tests) / total_tests) * 100,
            'duration': duration,
            'tests_per_minute': total_tests / (duration.total_seconds() / 60)
        }
        
        self.logger.info(f"Batch complete: {summary}")
        return summary

    def get_progress_status(self) -> Dict:
        """Get current test execution progress"""
        total = len(self.test_queue) if self.test_queue else 0
        completed = len(self.completed_tests)
        failed = len(self.failed_tests)
        
        return {
            'total_tests': total,
            'completed': completed,
            'failed': failed,
            'remaining': total - completed - failed,
            'success_rate': (completed / max(completed + failed, 1)) * 100,
            'completion_rate': ((completed + failed) / max(total, 1)) * 100
        }

def main():
    """Test the TestRunner module"""
    runner = TestRunner()
    
    print("🚀 SAFE-Web Test Runner")
    print(f"Browsers: {len(runner.browsers)}")
    print(f"Search Engines: {len(runner.search_engines)}")
    print(f"Trials per combination: {runner.trials_per_combination}")
    
    # Generate test queue
    total_tests = runner.generate_test_queue()
    print(f"Total tests generated: {total_tests}")
    
    # Run small test batch
    print("\nRunning test batch...")
    summary = runner.run_test_batch(batch_size=10)
    print(f"Test execution summary: {summary}")

if __name__ == "__main__":
    main()