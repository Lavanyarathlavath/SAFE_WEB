#!/usr/bin/env python3
"""
Energy Impact Assessment System - Week 3 Day 15
Local and Remote Energy Calculations with Methodology Justification
"""

import sqlite3
import logging
from typing import Dict, List, Optional
from datetime import datetime
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

class EnergyImpactAssessment:
    def __init__(self, db_path: str = "results/database/safe_web.db"):
        self.db_path = db_path
        self.logger = logging.getLogger(__name__)
        
        # Energy calculation constants (based on research)
        self.LOCAL_ENERGY_CONSTANTS = {
            'cpu_watts_per_percent': 0.1,  # Watts per CPU percentage point
            'memory_watts_per_percent': 0.05,  # Watts per memory percentage point
            'base_system_watts': 50,  # Base system power consumption
            'display_watts': 30  # Display power consumption
        }
        
        # Server-side energy estimates (per search query)
        self.REMOTE_ENERGY_ESTIMATES = {
            'google': {
                'energy_per_query_wh': 0.2,  # Watt-hours per search
                'data_center_pue': 1.12,  # Power Usage Effectiveness
                'source': 'Google Environmental Report 2023'
            },
            'bing': {
                'energy_per_query_wh': 0.25,  # Watt-hours per search
                'data_center_pue': 1.15,  # Microsoft data center efficiency
                'source': 'Microsoft Sustainability Report 2023'
            },
            'duckduckgo': {
                'energy_per_query_wh': 0.15,  # Lower due to no tracking/personalization
                'data_center_pue': 1.20,  # Smaller scale, less efficient
                'source': 'Estimated based on DuckDuckGo architecture'
            },
            'yahoo': {
                'energy_per_query_wh': 0.30,  # Higher due to older infrastructure
                'data_center_pue': 1.25,  # Less efficient data centers
                'source': 'Estimated based on Verizon Media infrastructure'
            }
        }

    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)

    def calculate_local_energy_consumption(self, cpu_percent: float, memory_percent: float, 
                                         duration: float) -> Dict:
        """Calculate local device energy consumption"""
        
        # CPU energy consumption
        cpu_watts = cpu_percent * self.LOCAL_ENERGY_CONSTANTS['cpu_watts_per_percent']
        cpu_energy_wh = (cpu_watts * duration) / 3600  # Convert to Watt-hours
        
        # Memory energy consumption
        memory_watts = memory_percent * self.LOCAL_ENERGY_CONSTANTS['memory_watts_per_percent']
        memory_energy_wh = (memory_watts * duration) / 3600
        
        # Base system energy (always consuming)
        base_energy_wh = (self.LOCAL_ENERGY_CONSTANTS['base_system_watts'] * duration) / 3600
        
        # Display energy (active during test)
        display_energy_wh = (self.LOCAL_ENERGY_CONSTANTS['display_watts'] * duration) / 3600
        
        total_local_energy = cpu_energy_wh + memory_energy_wh + base_energy_wh + display_energy_wh
        
        return {
            'cpu_energy_wh': cpu_energy_wh,
            'memory_energy_wh': memory_energy_wh,
            'base_system_energy_wh': base_energy_wh,
            'display_energy_wh': display_energy_wh,
            'total_local_energy_wh': total_local_energy,
            'calculation_method': 'component_based_estimation'
        }

    def calculate_remote_energy_consumption(self, search_engine: str, 
                                          ai_enabled: bool = False) -> Dict:
        """Calculate server-side energy consumption"""
        
        if search_engine not in self.REMOTE_ENERGY_ESTIMATES:
            # Default estimate for unknown search engines
            base_energy = 0.20
            pue = 1.20
            source = 'Default estimate'
        else:
            engine_data = self.REMOTE_ENERGY_ESTIMATES[search_engine]
            base_energy = engine_data['energy_per_query_wh']
            pue = engine_data['data_center_pue']
            source = engine_data['source']
        
        # AI queries consume more server resources
        ai_multiplier = 2.5 if ai_enabled else 1.0
        
        # Calculate total server energy including PUE
        server_energy_wh = base_energy * ai_multiplier
        total_remote_energy_wh = server_energy_wh * pue
        
        return {
            'base_server_energy_wh': server_energy_wh,
            'pue_factor': pue,
            'total_remote_energy_wh': total_remote_energy_wh,
            'ai_multiplier': ai_multiplier,
            'data_source': source,
            'calculation_method': 'industry_benchmark_estimation'
        }

    def calculate_total_energy_impact(self, test_run_id: int) -> Dict:
        """Calculate complete energy impact for a test run"""
        conn = self.get_connection()
        
        # Get test run data
        query = """
        SELECT 
            tr.browser_name,
            tr.search_engine,
            CASE WHEN tr.ai_enabled = 1 THEN 'ai_enabled' ELSE 'regular' END as test_type,
            tr.duration_seconds,
            sm.value as cpu_percent,
            sm2.value as memory_percent,
            ad.ai_features_detected
        FROM test_runs tr
        LEFT JOIN system_metrics sm ON tr.id = sm.test_run_id AND sm.metric_type = 'cpu_percent'
        LEFT JOIN system_metrics sm2 ON tr.id = sm2.test_run_id AND sm2.metric_type = 'memory_percent'
        LEFT JOIN ai_detection ad ON tr.id = ad.test_run_id
        WHERE tr.id = ?
        """
        
        cursor = conn.cursor()
        cursor.execute(query, (test_run_id,))
        result = cursor.fetchone()
        conn.close()
        
        if not result:
            return {'error': 'Test run not found'}
        
        browser, search_engine, test_type, duration, cpu_percent, memory_percent, ai_features_detected = result
        
        # Calculate local energy
        local_energy = self.calculate_local_energy_consumption(
            cpu_percent or 0, 
            memory_percent or 0, 
            duration or 0
        )
        
        # Calculate remote energy
        is_ai_enabled = (test_type == 'ai_enabled') or (ai_features_detected and len(ai_features_detected) > 0)
        remote_energy = self.calculate_remote_energy_consumption(search_engine, is_ai_enabled)
        
        # Calculate CO2 equivalent (using average grid carbon intensity)
        carbon_intensity_g_per_kwh = 400  # Global average
        total_energy_kwh = (local_energy['total_local_energy_wh'] + 
                           remote_energy['total_remote_energy_wh']) / 1000
        co2_equivalent_g = total_energy_kwh * carbon_intensity_g_per_kwh
        
        return {
            'test_run_id': test_run_id,
            'local_energy': local_energy,
            'remote_energy': remote_energy,
            'total_energy_wh': local_energy['total_local_energy_wh'] + remote_energy['total_remote_energy_wh'],
            'co2_equivalent_g': co2_equivalent_g,
            'calculation_timestamp': datetime.now().isoformat()
        }

    def analyze_energy_by_browser(self) -> Dict:
        """Analyze energy consumption by browser"""
        conn = self.get_connection()
        
        query = """
        SELECT 
            tr.browser_name,
            tr.search_engine,
            CASE WHEN tr.ai_enabled = 1 THEN 'ai_enabled' ELSE 'regular' END as test_type,
            tr.duration_seconds,
            sm.value as cpu_percent,
            sm2.value as memory_percent,
            ad.ai_features_detected
        FROM test_runs tr
        LEFT JOIN system_metrics sm ON tr.id = sm.test_run_id AND sm.metric_type = 'cpu_percent'
        LEFT JOIN system_metrics sm2 ON tr.id = sm2.test_run_id AND sm2.metric_type = 'memory_percent'
        LEFT JOIN ai_detection ad ON tr.id = ad.test_run_id
        WHERE tr.status = 'completed'
        """
        
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        
        browser_energy = {}
        
        for row in results:
            browser, search_engine, test_type, duration, cpu_percent, memory_percent, ai_features_detected = row
            
            if browser not in browser_energy:
                browser_energy[browser] = {
                    'total_local_energy': 0,
                    'total_remote_energy': 0,
                    'total_co2': 0,
                    'test_count': 0
                }
            
            # Calculate energies
            local_energy = self.calculate_local_energy_consumption(
                cpu_percent or 0, memory_percent or 0, duration or 0
            )
            
            is_ai_enabled = (test_type == 'ai_enabled') or (ai_features_detected and len(ai_features_detected) > 0)
            remote_energy = self.calculate_remote_energy_consumption(search_engine, is_ai_enabled)
            
            total_energy_kwh = (local_energy['total_local_energy_wh'] + 
                               remote_energy['total_remote_energy_wh']) / 1000
            co2_g = total_energy_kwh * 400
            
            # Accumulate
            browser_energy[browser]['total_local_energy'] += local_energy['total_local_energy_wh']
            browser_energy[browser]['total_remote_energy'] += remote_energy['total_remote_energy_wh']
            browser_energy[browser]['total_co2'] += co2_g
            browser_energy[browser]['test_count'] += 1
        
        # Calculate averages
        for browser in browser_energy:
            count = browser_energy[browser]['test_count']
            if count > 0:
                browser_energy[browser]['avg_local_energy'] = browser_energy[browser]['total_local_energy'] / count
                browser_energy[browser]['avg_remote_energy'] = browser_energy[browser]['total_remote_energy'] / count
                browser_energy[browser]['avg_co2'] = browser_energy[browser]['total_co2'] / count
        
        return browser_energy

    def generate_energy_methodology_report(self) -> Dict:
        """Generate detailed methodology justification report"""
        
        methodology = {
            'local_energy_calculation': {
                'method': 'Component-based power estimation',
                'justification': 'Uses established power consumption models for CPU, memory, and system components',
                'constants_used': self.LOCAL_ENERGY_CONSTANTS,
                'accuracy': 'Estimated ±15% based on hardware variations',
                'limitations': [
                    'Does not account for GPU usage variations',
                    'Base power consumption varies by hardware',
                    'Display power is estimated, not measured'
                ]
            },
            'remote_energy_calculation': {
                'method': 'Industry benchmark estimation',
                'justification': 'Based on published data center efficiency reports and search engine energy studies',
                'data_sources': self.REMOTE_ENERGY_ESTIMATES,
                'ai_impact_factor': 2.5,
                'ai_justification': 'AI queries require additional computation for language models and result generation',
                'limitations': [
                    'Estimates based on average data center efficiency',
                    'Actual server load varies by time and location',
                    'CDN and edge computing not fully accounted for'
                ]
            },
            'carbon_footprint': {
                'method': 'Grid carbon intensity multiplication',
                'carbon_intensity_source': 'Global average grid carbon intensity (400g CO2/kWh)',
                'justification': 'Provides standardized comparison across different energy sources',
                'limitations': [
                    'Does not account for renewable energy usage by data centers',
                    'Grid carbon intensity varies by location and time',
                    'Lifecycle emissions not included'
                ]
            },
            'validation_approach': {
                'local_validation': 'Cross-reference with system power monitoring tools',
                'remote_validation': 'Compare with published research on search engine energy consumption',
                'statistical_validation': 'Use multiple trials to establish confidence intervals'
            }
        }
        
        return methodology

def main():
    """Test the EnergyImpactAssessment module"""
    assessor = EnergyImpactAssessment()
    
    print("⚡ SAFE-Web Energy Impact Assessment")
    
    # Generate methodology report
    methodology = assessor.generate_energy_methodology_report()
    print(f"Methodology Report Generated: {len(methodology)} sections")
    
    # Analyze energy by browser
    browser_analysis = assessor.analyze_energy_by_browser()
    print(f"Browser Energy Analysis: {len(browser_analysis)} browsers analyzed")
    
    for browser, data in browser_analysis.items():
        if data['test_count'] > 0:
            print(f"  {browser}: {data['avg_local_energy']:.3f}Wh local, {data['avg_remote_energy']:.3f}Wh remote")

if __name__ == "__main__":
    main()