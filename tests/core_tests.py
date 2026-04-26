#!/usr/bin/env python3
"""
Core SafeWeb Test Suite - Essential functionality tests
Tests core components without heavy dependencies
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

class TestDatabaseManager(unittest.TestCase):
    """Test DatabaseManager core functionality"""
    
    def setUp(self):
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        
        # Import here to avoid import issues
        from src.database.db_manager import DatabaseManager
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

class TestSystemMonitor(unittest.TestCase):
    """Test SystemMonitor basic functionality"""
    
    def test_system_metrics_creation(self):
        """Test SystemMetrics dataclass"""
        from src.monitoring.system_monitor import SystemMetrics
        from datetime import datetime
        
        metrics = SystemMetrics(
            timestamp=datetime.now(),
            cpu_percent=50.0,
            memory_percent=60.0,
            memory_used_mb=1024.0,
            network_bytes_sent=1000,
            network_bytes_recv=2000,
            disk_read_bytes=500,
            disk_write_bytes=300,
            process_count=5
        )
        self.assertEqual(metrics.cpu_percent, 50.0)
        self.assertEqual(metrics.memory_used_mb, 1024.0)
        self.assertEqual(metrics.process_count, 5)
    
    def test_monitor_initialization(self):
        """Test SystemMonitor can be initialized"""
        from src.monitoring.system_monitor import SystemMonitor
        
        monitor = SystemMonitor(monitoring_interval=0.1)
        self.assertEqual(monitor.monitoring_interval, 0.1)
        self.assertFalse(monitor.is_monitoring)

class TestPrivacySecurityMonitor(unittest.TestCase):
    """Test PrivacySecurityMonitor functionality"""
    
    def setUp(self):
        from src.monitoring.privacy_security_monitor import PrivacySecurityMonitor
        self.monitor = PrivacySecurityMonitor()
    
    def test_is_first_party(self):
        """Test first-party cookie detection"""
        cookie = {'domain': 'example.com'}
        url = 'https://example.com/page'
        
        result = self.monitor._is_first_party(cookie, url)
        self.assertTrue(result)
        
        # Test third-party cookie
        cookie = {'domain': 'tracker.com'}
        result = self.monitor._is_first_party(cookie, url)
        self.assertFalse(result)

class TestAIDetector(unittest.TestCase):
    """Test AIDetector functionality"""
    
    def test_ai_availability_matrix(self):
        """Test AI availability matrix structure"""
        mock_driver = Mock()
        
        from src.ai_detection.ai_detector import AIDetector
        detector = AIDetector(mock_driver)
        
        matrix = detector.get_ai_availability_matrix()
        self.assertIsInstance(matrix, dict)
        
        # Check expected search engines
        expected_engines = ['google', 'bing', 'duckduckgo', 'yahoo']
        for engine in expected_engines:
            self.assertIn(engine, matrix)

class TestUserTestOrchestrator(unittest.TestCase):
    """Test UserTestOrchestrator functionality"""
    
    def setUp(self):
        from src.testing.user_test_orchestrator import UserTestOrchestrator
        self.orchestrator = UserTestOrchestrator()
    
    def test_build_search_url(self):
        """Test search URL building"""
        url = self.orchestrator._build_search_url('google', 'test query')
        self.assertIsInstance(url, str)
        self.assertIn('google.com', url)
        self.assertIn('test+query', url)
        
        # Test special characters (actual encoding may vary)
        url = self.orchestrator._build_search_url('google', 'test & query')
        self.assertIsInstance(url, str)
        self.assertIn('google.com', url)

class TestRetryHandler(unittest.TestCase):
    """Test RetryHandler functionality"""
    
    def setUp(self):
        from src.testing.retry_handler import RetryHandler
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
        # Create a mock TimeoutException (should retry)
        class TimeoutException(Exception):
            pass
        
        # Should retry on timeout exception
        self.assertTrue(self.retry_handler.should_retry(TimeoutException("test"), 1))
        
        # Should not retry after max attempts
        self.assertFalse(self.retry_handler.should_retry(TimeoutException("test"), 5))
        
        # Should not retry on regular exception
        self.assertFalse(self.retry_handler.should_retry(ValueError("test"), 1))

class TestConfig(unittest.TestCase):
    """Test configuration functionality"""
    
    def test_get_timeout(self):
        """Test timeout configuration"""
        import config
        
        timeout = config.get_timeout('chrome', 'google')
        self.assertIsInstance(timeout, int)
        self.assertGreater(timeout, 0)
        
        # Test different browsers
        timeout_firefox = config.get_timeout('firefox', 'google')
        self.assertIsInstance(timeout_firefox, int)
    
    def test_ensure_directories(self):
        """Test directory creation"""
        import config
        
        # Should not raise exception
        config.ensure_directories()

class TestFlaskAPI(unittest.TestCase):
    """Test Flask API endpoints"""
    
    def setUp(self):
        # Import app and set up test client
        import app
        app.app.config['TESTING'] = True
        self.client = app.app.test_client()
    
    def test_index_endpoint(self):
        """Test main index endpoint"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    @patch('app.get_db')
    def test_stats_endpoint(self, mock_get_db):
        """Test stats API endpoint"""
        # Mock database connection and cursor
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        
        # Mock the execute().fetchone() chain
        mock_execute_result = Mock()
        mock_execute_result.fetchone.side_effect = [
            (100,),  # total_tests count
            (7,),    # browsers count  
            (4,)     # search_engines count
        ]
        mock_cursor.execute.return_value = mock_execute_result
        
        mock_get_db.return_value = mock_conn
        
        response = self.client.get('/api/stats')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIsInstance(data, dict)
        self.assertIn('total_tests', data)
        self.assertEqual(data['total_tests'], 100)
    
    def test_available_browsers_endpoint(self):
        """Test available browsers endpoint"""
        response = self.client.get('/api/available-browsers')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIn('available', data)
        self.assertIn('os', data)

class TestEnergyCalculations(unittest.TestCase):
    """Test energy calculation logic"""
    
    def test_energy_calculation_basic(self):
        """Test basic energy calculation"""
        # Test the energy calculation logic from UserTestOrchestrator
        from src.testing.user_test_orchestrator import UserTestOrchestrator
        
        orchestrator = UserTestOrchestrator()
        
        metrics = {
            'cpu_mean': 50.0,
            'memory_mb': 1024.0
        }
        
        energy = orchestrator._calculate_energy(metrics, 60.0)
        self.assertIsInstance(energy, float)
        self.assertGreater(energy, 0)

def run_core_tests():
    """Run core functionality tests"""
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add test classes
    test_classes = [
        TestDatabaseManager,
        TestSystemMonitor,
        TestPrivacySecurityMonitor,
        TestAIDetector,
        TestUserTestOrchestrator,
        TestRetryHandler,
        TestConfig,
        TestFlaskAPI,
        TestEnergyCalculations
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)
    result = runner.run(test_suite)
    
    return result

if __name__ == '__main__':
    print("🧪 Running Core SafeWeb Test Suite")
    print("=" * 50)
    
    result = run_core_tests()
    
    print("\n" + "=" * 50)
    print(f"📊 TEST RESULTS:")
    print(f"   Tests Run: {result.testsRun}")
    print(f"   Failures: {len(result.failures)}")
    print(f"   Errors: {len(result.errors)}")
    
    if result.testsRun > 0:
        success_rate = ((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100)
        print(f"   Success Rate: {success_rate:.1f}%")
    
    if result.failures:
        print(f"\n❌ FAILURES ({len(result.failures)}):")
        for test, traceback in result.failures:
            print(f"   - {test}")
            print(f"     {traceback.split('AssertionError:')[-1].strip()}")
    
    if result.errors:
        print(f"\n🚨 ERRORS ({len(result.errors)}):")
        for test, traceback in result.errors:
            print(f"   - {test}")
            # Get the last line of the error
            error_lines = traceback.strip().split('\n')
            if error_lines:
                print(f"     {error_lines[-1]}")
    
    if result.wasSuccessful():
        print("\n✅ ALL CORE TESTS PASSED!")
        sys.exit(0)
    else:
        print(f"\n⚠️  {len(result.failures + result.errors)} TEST(S) FAILED!")
        sys.exit(1)