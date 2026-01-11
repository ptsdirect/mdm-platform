#!/usr/bin/env python3
"""
MDM Platform - Complete Integration Test
Date: 2026-01-04
User: JaMEE14
Server: 155.138.227.42
"""

import requests
import json
from datetime import datetime
import sys

class MDMIntegration:
    def __init__(self, base_url="http://localhost:8080"):
        self.base_url = base_url
        self.session = requests.Session()
        self.results = []

    def test_health(self):
        """Test API health"""
        try:
            response = self.session.get(f'{self.base_url}/api/health', timeout=5)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ API Health: {data['status']}")
                return True
            return False
        except Exception as e:
            print(f"❌ API Health Failed: {e}")
            return False

    def test_devices(self):
        """Test device management"""
        try:
            # Get all devices
            response = self.session.get(f'{self.base_url}/api/devices', timeout=5)
            if response.status_code != 200:
                return False
            
            devices = response.json()
            print(f"✅ Devices Retrieved: {devices['total']} devices")
            
            # Create new device
            new_device = {
                'name': f'Test-Device-{datetime.now().strftime("%H%M%S")}',
                'owner': 'JaMEE14',
                'model': 'Test Model'
            }
            response = self.session.post(
                f'{self.base_url}/api/devices',
                json=new_device,
                timeout=5
            )
            if response.status_code == 201:
                created = response.json()
                print(f"✅ Device Created: {created['name']} (ID: {created['id']})")
                return True
            return False
        except Exception as e:
            print(f"❌ Device Management Failed: {e}")
            return False

    def test_policies(self):
        """Test policy management"""
        try:
            # Get all policies
            response = self.session.get(f'{self.base_url}/api/policies', timeout=5)
            if response.status_code != 200:
                return False
            
            policies = response.json()
            print(f"✅ Policies Retrieved: {policies['total']} policies")
            
            # Create new policy
            new_policy = {
                'name': f'Test-Policy-{datetime.now().strftime("%H%M%S")}',
                'description': 'Integration test policy'
            }
            response = self.session.post(
                f'{self.base_url}/api/policies',
                json=new_policy,
                timeout=5
            )
            if response.status_code == 201:
                created = response.json()
                print(f"✅ Policy Created: {created['name']} (ID: {created['id']})")
                return True
            return False
        except Exception as e:
            print(f"❌ Policy Management Failed: {e}")
            return False

    def test_device_operations(self):
        """Test device lock/wipe operations"""
        try:
            # Lock device
            response = self.session.post(
                f'{self.base_url}/api/devices/1/lock',
                timeout=5
            )
            if response.status_code == 200:
                print(f"✅ Device Lock: Device 1 locked successfully")
                return True
            return False
        except Exception as e:
            print(f"❌ Device Operations Failed: {e}")
            return False

    def test_analytics(self):
        """Test analytics endpoints"""
        try:
            # Device analytics
            response = self.session.get(f'{self.base_url}/api/analytics/devices', timeout=5)
            if response.status_code == 200:
                analytics = response.json()
                print(f"✅ Device Analytics: Total={analytics['total']}, Active={analytics['active']}")
            
            # Policy analytics
            response = self.session.get(f'{self.base_url}/api/analytics/policies', timeout=5)
            if response.status_code == 200:
                analytics = response.json()
                print(f"✅ Policy Analytics: Total={analytics['total']}, Active={analytics['active']}")
            
            # Threats analytics
            response = self.session.get(f'{self.base_url}/api/analytics/threats', timeout=5)
            if response.status_code == 200:
                threats = response.json()
                print(f"✅ Threat Analytics: Detected={threats['detected']}")
            
            return True
        except Exception as e:
            print(f"❌ Analytics Failed: {e}")
            return False

    def run_all_tests(self):
        """Run all integration tests"""
        print("\n" + "="*60)
        print("🚀 MDM PLATFORM - INTEGRATION TEST SUITE")
        print("="*60)
        print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Server: 155.138.227.42")
        print(f"User: JaMEE14")
        print("="*60 + "\n")

        tests = [
            ("API Health Check", self.test_health),
            ("Device Management", self.test_devices),
            ("Policy Management", self.test_policies),
            ("Device Operations", self.test_device_operations),
            ("Analytics", self.test_analytics),
        ]

        passed = 0
        failed = 0

        for test_name, test_func in tests:
            print(f"\n📋 {test_name}:")
            if test_func():
                passed += 1
            else:
                failed += 1

        print("\n" + "="*60)
        print(f"📊 RESULTS: {passed} Passed, {failed} Failed")
        print("="*60 + "\n")

        if failed == 0:
            print("✅ ALL INTEGRATION TESTS PASSED!")
            print("🎉 MDM Platform is fully operational and integrated!")
        else:
            print(f"⚠️  {failed} test(s) failed. Review above for details.")

        print("\n" + "="*60)

if __name__ == '__main__':
    integrator = MDMIntegration('http://localhost:8080')
    integrator.run_all_tests()
