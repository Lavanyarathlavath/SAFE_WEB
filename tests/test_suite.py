#!/usr/bin/env python3
"""
Comprehensive Test Suite for SafeWeb Project
Tests all core functionality to ensure everything is working correctly
"""

import unittest
import sys
import os
import tempfile
import json
import sqlite3
from unittest.mock import Mock, patch, MagicMock
from pathlib import Path

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import all modules to test
from src.database.db_manager import DatabaseManager
from src.monitoring.system_monitor import SystemMonitor, SystemMetrics
from src.monitoring.privacy_security_monitor import PrivacySecurityMonitor
from src.ai_detection.ai_detector import AIDetector
from src.analysis.statistical_analyzer import StatisticalAnalyzer
from src.analysis.energy_impact_assessment import EnergyImpactAssessment
from src.testing.user_test_orchestrator import UserTestOrchestrator
from src.testing.retry_handler import RetryHandler
import config

class TestDatabaseManager(unittest.TestCase):
    """Test DatabaseManager functionality"""
    
    def setUp(self):
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        self.db_manager = DatabaseManager(Path(self.temp_db.name))
    
    def tearDown(self):
        os.unlink(self.temp_db.name)
    
    def test_database_initialization(self):
        """Test database tables are created correctly"""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = [row[0] for row in cursor.fetchall()]
            
            expected_tables = ['test_runs', 'system_metrics', 'browser_metrics', 
                             'energy_calculations', 'ai_detection']
            for table in expected_tables:
                self.assertIn(table, tables)
    
    def test_create_test_run(self):
        """Test creating a test run"""
        test_id = self.db_manager.create_test_run(
            browser_name='chrome',
            search_engine='google',
            ai_enabled=True,
            query='test query'
        )
        self.assertIsInstance(test_id, int)
        self.assertGreater(test_id, 0)
    
    def test_save_system_metrics(self):
        """Test saving system metrics"""
        test_id = self.db_manager.create_test_run('chrome', 'google', True, 'test')
        metrics = {'cpu_percent': 50.0, 'memory_mb': 1024.0}
        
        # Should not raise exception
        self.db_manager.save_system_metrics(test_id, metrics)
    
    def test_get_statistics(self):
        """Test getting database statistics"""
        stats = self.db_manager.get_statistics()
        self.assertIsInstance(stats, dict)
        self.assertIn('total_tests', stats)

class TestSystemMonitor(unittest.TestCase):
    """Test SystemMonitor functionality"""
    
    def setUp(self):
        self.monitor = SystemMonitor(monitoring_interval=0.1)
    
    def test_system_metrics_creation(self):
        """Test SystemMetrics dataclass"""
        metrics = SystemMetrics(
            timestamp=1234567890,
            cpu_percent=50.0,
            memory_percent=60.0,
            memory_used_mb=1024.0,
            network_bytes_sent=1000,
            network_bytes_recv=2000,
            disk_read_bytes=500,
            disk_write_bytes=300
        )
        self.assertEqual(metrics.cpu_percent, 50.0)
        self.assertEqual(metrics.memory_used_mb, 1024.0)
    
    def test_get_cpu_usage(self):
        """Test CPU usage measurement"""
        cpu_usage = self.monitor.get_cpu_usage()
        self.assertIsInstance(cpu_usage, float)
        self.assertGreaterEqual(cpu_usage, 0.0)
        self.assertLessEqual(cpu_usage, 100.0)
    
    def test_get_memory_usage(self):
        """Test memory usage measurement"""
        memory_info = self.monitor.get_memory_usage()
        self.assertIsInstance(memory_info, dict)
        self.assertIn('percent', memory_info)
        self.assertIn('used_mb', memory_info)
    
    def test_energy_estimation(self):
        """Test energy consumption estimation"""
        energy_data = self.monitor.estimate_energy_consumption(60.0)
        self.assertIsInstance(energy_data, dict)
        self.assertIn('estimated_energy_wh', energy_data)
        self.assertGreater(energy_data['estimated_energy_wh'], 0)

class TestPrivacySecurityMonitor(unittest.TestCase):
    """Test PrivacySecurityMonitor functionality"""
    
    def setUp(self):
        self.monitor = PrivacySecurityMonitor()
    
    @patch('selenium.webdriver.remote.webdriver.WebDriver')
    def test_collect_metrics_mock(self, mock_driver):
        """Test privacy/security metrics collection with mock driver"""
        # Mock driver methods
        mock_driver.current_url = 'https://example.com'
        mock_driver.get_cookies.return_value = [
            {'name': 'test', 'secure': True, 'httpOnly': True}
        ]
        mock_driver.execute_script.return_value = 5
        
        metrics = self.monitor.collect_metrics(mock_driver)
        
        self.assertIsInstance(metrics, dict)
        self.assertIn('https_enabled', metrics)
        self.assertIn('cookie_count', metrics)
        self.assertTrue(metrics['https_enabled'])
    
    def test_is_first_party(self):
        """Test first-party cookie detection"""
        cookie = {'domain': 'example.com'}
        url = 'https://example.com/page'
        
        result = self.monitor._is_first_party(cookie, url)
        self.assertTrue(result)

class TestAIDetector(unittest.TestCase):
    """Test AIDetector functionality"""
    
    @patch('selenium.webdriver.remote.webdriver.WebDriver')
    def setUp(self, mock_driver):
        self.mock_driver = mock_driver
        self.detector = AIDetector(self.mock_driver)
    
    def test_get_ai_availability_matrix(self):
        """Test AI availability matrix"""
        matrix = self.detector.get_ai_availability_matrix()
        self.assertIsInstance(matrix, dict)
        
        # Check expected search engines
        expected_engines = ['google', 'bing', 'duckduckgo', 'yahoo']
        for engine in expected_engines:
            self.assertIn(engine, matrix)

class TestStatisticalAnalyzer(unittest.TestCase):
    """Test StatisticalAnalyzer functionality"""
    
    def setUp(self):
        # Create temporary database with test data
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        
        # Initialize database with test data
        conn = sqlite3.connect(self.temp_db.name)
        cursor = conn.cursor()
        
        # Create minimal test_runs table
        cursor.execute('''
            CREATE TABLE test_runs (
                id INTEGER PRIMARY KEY,
                browser_name TEXT,
                search_engine TEXT,
                ai_enabled BOOLEAN,
                duration_seconds REAL,
                status TEXT
            )
        ''')
        
        # Insert test data
        test_data = [
            (1, 'chrome', 'google', 1, 45.5, 'completed'),
            (2, 'chrome', 'google', 0, 30.2, 'completed'),
            (3, 'firefox', 'bing', 1, 52.1, 'completed')
        ]
        cursor.executemany(
            'INSERT INTO test_runs VALUES (?, ?, ?, ?, ?, ?)', 
            test_data
        )
        
        conn.commit()
        conn.close()
        
        self.analyzer = StatisticalAnalyzer(self.temp_db.name)
    
    def tearDown(self):
        os.unlink(self.temp_db.name)
    
    def test_calculate_basic_stats(self):
        """Test basic statistics calculation"""
        values = [10.0, 20.0, 30.0, 40.0, 50.0]
        stats = self.analyzer.calculate_basic_stats(values)
        
        self.assertIsInstance(stats, dict)
        self.assertIn('mean', stats)
        self.assertIn('std', stats)
        self.assertEqual(stats['mean'], 30.0)
        self.assertEqual(stats['count'], 5)

class TestEnergyImpactAssessment(unittest.TestCase):
    """Test EnergyImpactAssessment functionality"""
    
    def setUp(self):
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        self.assessment = EnergyImpactAssessment(self.temp_db.name)
    
    def tearDown(self):
        os.unlink(self.temp_db.name)
    
    def test_calculate_local_energy_consumption(self):
        """Test local energy calculation"""
        energy = self.assessment.calculate_local_energy_consumption(
            cpu_percent=50.0,
            memory_percent=60.0,
            duration_seconds=60.0
        )
        
        self.assertIsInstance(energy, float)
        self.assertGreater(energy, 0)
    
    def test_calculate_remote_energy_consumption(self):
        """Test remote energy calculation"""
        energy = self.assessment.calculate_remote_energy_consumption(
            search_engine='google',
            ai_enabled=True,
            query_complexity='medium'
        )
        
        self.assertIsInstance(energy, float)
        self.assertGreater(energy, 0)

class TestUserTestOrchestrator(unittest.TestCase):
    """Test UserTestOrchestrator functionality"""
    
    def setUp(self):
        self.orchestrator = UserTestOrchestrator()
    
    def test_build_search_url(self):
        """Test search URL building"""
        url = self.orchestrator._build_search_url('google', 'test query')
        self.assertIsInstance(url, str)
        self.assertIn('google.com', url)
        self.assertIn('test+query', url)
    
    def test_calculate_energy(self):
        """Test energy calculation"""
        metrics = {
            'cpu_mean': 50.0,
            'memory_mb': 1024.0
        }
        energy = self.orchestrator._calculate_energy(metrics, 60.0)
        self.assertIsInstance(energy, float)
        self.assertGreater(energy, 0)

class TestRetryHandler(unittest.TestCase):
    """Test RetryHandler functionality"""
    
    def setUp(self):
        self.retry_handler = RetryHandler(max_retries=3, base_delay=0.1)
    
    def test_exponential_backoff(self):
        """Test exponential backoff calculation"""
        delay1 = self.retry_handler.exponential_backoff(1)
        delay2 = self.retry_handler.exponential_backoff(2)
        delay3 = self.retry_handler.exponential_backoff(3)
        
        self.assertGreater(delay2, delay1)
        self.assertGreater(delay3, delay2)
    
    def test_should_retry(self):
        """Test retry decision logic"""
        # Should retry on first attempt
        self.assertTrue(self.retry_handler.should_retry(Exception("test"), 1))
        
        # Should not retry after max attempts
        self.assertFalse(self.retry_handler.should_retry(Exception("test"), 5))

class TestConfig(unittest.TestCase):
    """Test configuration functionality"""
    
    def test_get_timeout(self):
        """Test timeout configuration"""
        timeout = config.get_timeout('chrome', 'google')
        self.assertIsInstance(timeout, int)
        self.assertGreater(timeout, 0)
    
    def test_ensure_directories(self):
        """Test directory creation"""
        # Should not raise exception
        config.ensure_directories()

class TestFlaskAPI(unittest.TestCase):
    """Test Flask API endpoints"""
    
    def setUp(self):
        # Import app after setting up test environment
        import app
        app.app.config['TESTING'] = True
        self.client = app.app.test_client()
    
    def test_index_endpoint(self):
        """Test main index endpoint"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_stats_endpoint(self):
        """Test stats API endpoint"""
        response = self.client.get('/api/stats')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIsInstance(data, dict)
    
    def test_available_browsers_endpoint(self):
        """Test available browsers endpoint"""
        response = self.client.get('/api/available-browsers')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIn('available', data)
        self.assertIn('os', data)

def run_all_tests():
    """Run all tests and return results"""
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add all test classes
    test_classes = [
        TestDatabaseManager,
        TestSystemMonitor,
        TestPrivacySecurityMonitor,
        TestAIDetector,
        TestStatisticalAnalyzer,
        TestEnergyImpactAssessment,
        TestUserTestOrchestrator,
        TestRetryHandler,
        TestConfig,
        TestFlaskAPI
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)
    result = runner.run(test_suite)
    
    return result

if __name__ == '__main__':
    print("🧪 Running Comprehensive SafeWeb Test Suite")
    print("=" * 60)
    
    result = run_all_tests()
    
    print("\n" + "=" * 60)
    print(f"📊 TEST RESULTS:")
    print(f"   Tests Run: {result.testsRun}")
    print(f"   Failures: {len(result.failures)}")
    print(f"   Errors: {len(result.errors)}")
    print(f"   Success Rate: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")
    
    if result.failures:
        print(f"\n❌ FAILURES ({len(result.failures)}):")
        for test, traceback in result.failures:
            print(f"   - {test}: {traceback.split('AssertionError:')[-1].strip()}")
    
    if result.errors:
        print(f"\n🚨 ERRORS ({len(result.errors)}):")
        for test, traceback in result.errors:
            print(f"   - {test}: {traceback.split('Exception:')[-1].strip()}")
    
    if result.wasSuccessful():
        print("\n✅ ALL TESTS PASSED!")
        sys.exit(0)
    else:
        print("\n❌ SOME TESTS FAILED!")
        sys.exit(1)