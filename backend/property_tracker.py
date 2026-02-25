#!/usr/bin/env python3
"""
Property Tracker Module for Guyana People Search
Created by techyy1 & DARYL
Tracks hidden/stolen property based on techyy1's personal experience
"""

import json
import datetime
import os
import re
from datetime import datetime, timedelta

class PropertyTracker:
    """
    Track property that may have been hidden or stolen
    Search multiple databases for traces
    """
    
    def __init__(self):
        self.name = "Guyana Property Tracker"
        self.version = "1.0"
        self.creator = "techyy1 & DARYL"
        self.databases = {
            'deeds_registry': 'Deeds and Commercial Registries Authority',
            'official_gazette': 'Official Gazette of Guyana',
            'tax_records': 'Guyana Revenue Authority',
            'court_records': 'E-Litigation Portal',
            'land_court': 'Land Court (part of judiciary)'
        }
        self.warning_signs = [
            "Property not found in owner's name",
            "No tax records found (suggests concealment)",
            "Transfer occurred without knowledge",
            "Different owner listed",
            "12-month deadline approaching"
        ]
    
    def search_property(self, property_address, owner_name=None):
        """
        Main search function - searches all available records
        """
        print(f"\n🔍 SEARCHING PROPERTY: {property_address}")
        print("=" * 60)
        
        results = {
            'property_address': property_address,
            'owner_name': owner_name,
            'search_date': datetime.now().isoformat(),
            'deeds_registry': self.check_deeds_registry(property_address, owner_name),
            'gazette': self.check_gazette(property_address, owner_name),
            'tax_status': self.check_tax_status(property_address),
            'court_cases': self.check_court_records(property_address, owner_name),
            'fraud_indicators': [],
            'actions': []
        }
        
        # Analyze for fraud indicators
        self.analyze_results(results)
        
        return results
    
    def check_deeds_registry(self, property_address, owner_name=None):
        """
        Search Deeds Registry for property records
        Note: This would need actual web scraping or API
        """
        print(f"\n📜 CHECKING DEEDS REGISTRY...")
        
        # Placeholder for actual implementation
        # In real version, would scrape or API to deeds registry
        
        return {
            'status': 'simulated',
            'message': 'Would search actual Deeds Registry database',
            'instructions': 'Visit: Deeds and Commercial Registries Authority, Georgetown',
            'documents_needed': [
                'Property address',
                'Owner name (if known)',
                'ID card',
                'Search fee'
            ],
            'online_option': 'https://dcraguyana.org/ (if available)'
        }
    
    def check_gazette(self, property_address, owner_name=None):
        """
        Search Official Gazette for property transfers
        This is CRITICAL - early warning system
        """
        print(f"\n📰 CHECKING OFFICIAL GAZETTE...")
        
        # This is where we'd implement actual Gazette search
        # For now, provide instructions
        
        return {
            'status': 'manual_check_required',
            'url': 'https://officialgazette.gov.gy',
            'importance': 'CRITICAL - Your early warning system',
            'instructions': [
                'Go to https://officialgazette.gov.gy',
                f'Search for property address: {property_address}',
                f'Search for owner name: {owner_name if owner_name else "your name"}',
                'Check all notices of transfer',
                'Look for any transfer you did not authorize'
            ],
            'legal_right': 'You can OBJECT to any transfer within 21 days',
            'objection_effect': 'Transfer is AUTOMATICALLY stayed pending court review'
        }
    
    def check_tax_status(self, property_address):
        """
        Check if property taxes are being paid
        NO taxes paid = possible concealment
        """
        print(f"\n💰 CHECKING TAX STATUS WITH GRA...")
        
        return {
            'status': 'requires_verification',
            'agency': 'Guyana Revenue Authority',
            'location': 'GRA Head Office, Camp Street, Georgetown',
            'phone': '+592 223-7501',
            'what_to_ask': [
                f'Are property taxes being paid for: {property_address}',
                'Who is the listed owner for tax purposes?',
                'Has there been any change in ownership?',
                'Are there any outstanding taxes?'
            ],
            'significance': 'If NO taxes paid, property may be intentionally hidden'
        }
    
    def check_court_records(self, property_address, owner_name=None):
        """
        Search court records for cases involving this property
        """
        print(f"\n⚖️ CHECKING COURT RECORDS...")
        
        return {
            'portal': 'E-Litigation Portal',
            'url': 'https://www.ejudiciary.supremecourt.gy',
            'available_from': 'November 1, 2024',
            'search_tips': [
                'Search by property address',
                'Search by owner name',
                'Look for Land Court cases',
                'Check for fraudulent conveyance cases'
            ],
            'public_access': 'Yes - anyone can search online'
        }
    
    def analyze_results(self, results):
        """
        Analyze all results for signs of fraud/hiding
        """
        print(f"\n🔎 ANALYZING FOR FRAUD INDICATORS...")
        
        indicators = []
        actions = []
        
        # Check tax status
        if 'tax_status' in results:
            actions.append({
                'priority': 'HIGH',
                'action': 'Visit GRA to verify tax payments',
                'reason': 'If no taxes paid, property is likely being hidden',
                'deadline': 'ASAP'
            })
        
        # Gazette monitoring
        actions.append({
            'priority': 'CRITICAL',
            'action': 'Check Official Gazette MONTHLY',
            'reason': 'Catch fraudulent transfers before they are finalized',
            'deadline': 'Every month'
        })
        
        # Deeds registry
        actions.append({
            'priority': 'HIGH',
            'action': 'Search Deeds Registry in person',
            'reason': 'Verify current legal owner',
            'deadline': 'Within 30 days'
        })
        
        # Statute of limitations check
        actions.append({
            'priority': 'URGENT',
            'action': 'Determine when fraud was discovered',
            'reason': '12-month deadline to file case',
            'details': 'If discovered more than 12 months ago, may need urgent legal advice'
        })
        
        results['fraud_indicators'] = indicators
        results['actions'] = actions
        
        return results
    
    def print_report(self, results):
        """
        Print formatted report
        """
        print(f"\n{'='*60}")
        print(f"🏠 PROPERTY TRACKER REPORT")
        print(f"{'='*60}")
        print(f"Property: {results['property_address']}")
        print(f"Owner: {results['owner_name'] if results['owner_name'] else 'Unknown'}")
        print(f"Date: {results['search_date']}")
        print(f"{'='*60}\n")
        
        # Print actions (prioritized)
        print(f"⚠️  RECOMMENDED ACTIONS:")
        for action in results['actions']:
            priority = action.get('priority', 'MEDIUM')
            if priority == 'CRITICAL':
                print(f"\n🔴 [{priority}] {action['action']}")
            elif priority == 'HIGH':
                print(f"\n🟠 [{priority}] {action['action']}")
            elif priority == 'URGENT':
                print(f"\n🔴 [{priority}] {action['action']}")
            else:
                print(f"\n🟡 [{priority}] {action['action']}")
            print(f"   Reason: {action['reason']}")
            if 'deadline' in action:
                print(f"   Deadline: {action['deadline']}")
        
        print(f"\n{'='*60}")
        print(f"📋 DETAILED RESULTS")
        print(f"{'='*60}")
        
        # Gazette (most important)
        print(f"\n📰 OFFICIAL GAZETTE:")
        gazette = results['gazette']
        print(f"   URL: {gazette['url']}")
        for instr in gazette['instructions'][:3]:
            print(f"   • {instr}")
        print(f"   ⚖️  {gazette['legal_right']}")
        
        # Tax status
        print(f"\n💰 TAX STATUS:")
        tax = results['tax_status']
        print(f"   Agency: {tax['agency']}")
        print(f"   Location: {tax['location']}")
        print(f"   What to ask: {tax['what_to_ask'][0]}")
        
        # Court records
        print(f"\n⚖️ COURT RECORDS:")
        court = results['court_cases']
        print(f"   Portal: {court['portal']}")
        print(f"   URL: {court['url']}")
        
        print(f"\n{'='*60}")
        print(f"🤝 Created by techyy1 & DARYL")
        print(f"{'='*60}\n")


class DeadlineCalculator:
    """
    Calculate statute of limitations deadlines
    Critical for techyy1's situation
    """
    
    def __init__(self):
        self.limitation_period_months = 12  # From Deeds Registry Act
    
    def calculate_deadline(self, discovery_date):
        """
        Calculate deadline based on when fraud was discovered
        """
        if isinstance(discovery_date, str):
            discovery_date = datetime.fromisoformat(discovery_date)
        
        deadline = discovery_date + timedelta(days=self.limitation_period_months * 30)
        today = datetime.now()
        days_left = (deadline - today).days
        
        result = {
            'discovery_date': discovery_date.isoformat(),
            'deadline': deadline.isoformat(),
            'days_remaining': days_left,
            'status': 'unknown'
        }
        
        if days_left < 0:
            result['status'] = 'EXPIRED'
            result['message'] = '⚠️  Statute of limitations MAY have expired. Seek legal advice urgently.'
        elif days_left < 30:
            result['status'] = 'CRITICAL'
            result['message'] = f'🔴 ONLY {days_left} DAYS LEFT! Act immediately.'
        elif days_left < 90:
            result['status'] = 'URGENT'
            result['message'] = f'🟠 {days_left} days remaining. Start legal process soon.'
        else:
            result['status'] = 'OK'
            result['message'] = f'🟢 {days_left} days remaining. You have time but don\'t delay.'
        
        return result
    
    def print_deadline_report(self, result):
        """
        Print deadline report
        """
        print(f"\n{'='*60}")
        print(f"⏰ STATUTE OF LIMITATIONS DEADLINE")
        print(f"{'='*60}")
        print(f"Discovery date: {result['discovery_date']}")
        print(f"Deadline: {result['deadline']}")
        print(f"Days remaining: {result['days_remaining']}")
        print(f"Status: {result['message']}")
        print(f"{'='*60}\n")


# For testing
if __name__ == "__main__":
    tracker = PropertyTracker()
    
    # Test with sample property
    results = tracker.search_property(
        property_address="Lot 10 Malgre Tout, West Bank Demerara",
        owner_name="Ray"
    )
    
    tracker.print_report(results)
    
    # Test deadline calculator
    calculator = DeadlineCalculator()
    deadline = calculator.calculate_deadline("2025-01-15")  # Example discovery date
    calculator.print_deadline_report(deadline)
