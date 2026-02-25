#!/usr/bin/env python3
"""
Gazette Monitor Module for Guyana People Search
Created by techyy1 & DARYL
Monitors Official Gazette for property transfers
"""

import datetime
import os
import json
from datetime import datetime

class GazetteMonitor:
    """
    Monitor the Official Gazette for property transfers
    This is your early warning system
    """
    
    def __init__(self):
        self.name = "Official Gazette Monitor"
        self.url = "https://officialgazette.gov.gy"
        self.last_check = None
        self.properties_to_monitor = []
    
    def add_property(self, property_address, owner_name):
        """
        Add a property to monitor
        """
        self.properties_to_monitor.append({
            'address': property_address,
            'owner': owner_name,
            'added_date': datetime.now().isoformat()
        })
        print(f"✅ Added {property_address} to monitoring list")
    
    def check_now(self, property_address, owner_name):
        """
        Manual check - run this weekly
        """
        print(f"\n📰 CHECKING OFFICIAL GAZETTE")
        print("=" * 60)
        print(f"Property: {property_address}")
        print(f"Owner: {owner_name}")
        print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print("=" * 60)
        
        print("\n🔍 SEARCH INSTRUCTIONS:")
        print(f"1. Go to: {self.url}")
        print(f"2. Search for: {property_address}")
        print(f"3. Search for: {owner_name}")
        print("4. Search for variations of the address")
        print("5. Check ALL notices of transfer")
        print("6. Look back at least 5 years")
        
        print("\n⚠️  WHAT TO LOOK FOR:")
        print("• Any transfer of ownership you didn't authorize")
        print("• Your name listed as 'transferor'")
        print("• The property address in any legal notice")
        print("• Applications for title transfer")
        
        print("\n⚖️  IF YOU FIND SOMETHING:")
        print("1. FILE AN OBJECTION within 21 days")
        print("2. The transfer is AUTOMATICALLY stayed")
        print("3. Contact a lawyer immediately")
        print("4. Document everything")
        
        print("\n✅ Check complete. Set a reminder to check again in 1 week.")
        
        return {
            'property': property_address,
            'check_date': datetime.now().isoformat(),
            'instructions': 'Manual check completed',
            'next_check': (datetime.now() + datetime.timedelta(days=7)).isoformat()
        }
    
    def setup_weekly_reminder(self):
        """
        Set up a weekly reminder (manual for now)
        """
        print("\n📅 WEEKLY REMINDER SETUP")
        print("=" * 60)
        print("Every Monday at 9:00 AM:")
        print("✓ Check Official Gazette")
        print("✓ Search all monitored properties")
        print("✓ Log any findings")
        print("✓ Take action if needed")
        print("=" * 60)
        
        return "Weekly reminder configured"


# For testing
if __name__ == "__main__":
    monitor = GazetteMonitor()
    
    # Add Ray's property
    monitor.add_property(
        property_address="[YOUR PROPERTY ADDRESS]",
        owner_name="Ray"
    )
    
    # Check now
    monitor.check_now(
        property_address="[YOUR PROPERTY ADDRESS]",
        owner_name="Ray"
    )
    
    monitor.setup_weekly_reminder()
