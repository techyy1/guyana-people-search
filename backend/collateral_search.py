#!/usr/bin/env python3
"""
Collateral Search Module for Guyana People Search
Created by techyy1 & DARYL
Searches Guyana's Collateral Registry for property used as loan collateral
Based on Security Interest in Movable Property Act No. 20 of 2024
"""

import json
import datetime
import os
import re
import sys
from datetime import datetime, timedelta

class CollateralSearch:
    """
    Search Guyana's Collateral Registry for property used as collateral
    Critical for checking if stolen property has been used to secure loans
    """
    
    def __init__(self):
        self.name = "Guyana Collateral Search"
        self.version = "1.0"
        self.creator = "techyy1 & DARYL"
        
        # Collateral Registry information
        self.registry_info = {
            'name': 'Guyana Collateral Registry',
            'authority': 'Deeds and Commercial Registries Authority',
            'legal_basis': 'Security Interest in Movable Property Act No. 20 of 2024',
            'purpose': 'Register security interests in movable property (vehicles, equipment, inventory, etc.)',
            'access': 'Publicly searchable online',
            'benefits': [
                'Reduces disputes',
                'Enhances trust in commercial transactions',
                'Provides transparency in asset ownership',
                'Helps track stolen property used as collateral'
            ],
            'website': 'https://dcraguyana.org/collateral-registry',
            'office_location': 'Deeds Registry, Georgetown'
        }
        
        # Types of property that can be registered as collateral
        self.collateral_types = [
            'Vehicles',
            'Heavy equipment',
            'Inventory',
            'Accounts receivable',
            'Farm products',
            'Consumer goods',
            'Intellectual property',
            'Investment property',
            'Letters of credit'
        ]
        
        # Searchable fields
        self.searchable_by = [
            'Debtor name (person giving collateral)',
            'Secured party name (lender)',
            'Collateral description',
            'Registration number',
            'Serial number (for vehicles/equipment)'
        ]
    
    def search_by_debtor(self, debtor_name):
        """
        Search for collateral registered under a debtor's name
        This is the person who gave the collateral for a loan
        """
        print(f"\n🔐 SEARCHING COLLATERAL REGISTRY FOR DEBTOR: {debtor_name}")
        print("=" * 60)
        
        results = {
            'search_type': 'debtor',
            'query': debtor_name,
            'search_date': datetime.now().isoformat(),
            'registry_info': self.registry_info,
            'search_instructions': self.get_debtor_search_instructions(debtor_name),
            'findings': [],
            'warnings': [],
            'actions': self.get_recommended_actions()
        }
        
        # Check for red flags in the name
        self.analyze_name(debtor_name, results)
        
        return results
    
    def search_by_collateral(self, collateral_description, owner_name=None):
        """
        Search for specific property used as collateral
        This is CRITICAL for tracking stolen property
        """
        print(f"\n🔐 SEARCHING COLLATERAL REGISTRY FOR PROPERTY: {collateral_description}")
        print("=" * 60)
        
        results = {
            'search_type': 'collateral',
            'query': collateral_description,
            'owner': owner_name,
            'search_date': datetime.now().isoformat(),
            'registry_info': self.registry_info,
            'search_instructions': self.get_collateral_search_instructions(collateral_description, owner_name),
            'findings': [],
            'warnings': [],
            'actions': self.get_stolen_property_actions(collateral_description)
        }
        
        # If this is stolen property, add specific warnings
        results['warnings'].append({
            'type': 'INFORMATION',
            'message': 'If this property was stolen, check if someone registered it as collateral',
            'significance': 'Stolen property used as loan collateral is a serious crime'
        })
        
        return results
    
    def search_by_secured_party(self, lender_name):
        """
        Search for all collateral registered by a specific lender
        """
        print(f"\n🔐 SEARCHING COLLATERAL REGISTRY FOR LENDER: {lender_name}")
        print("=" * 60)
        
        results = {
            'search_type': 'secured_party',
            'query': lender_name,
            'search_date': datetime.now().isoformat(),
            'registry_info': self.registry_info,
            'search_instructions': self.get_lender_search_instructions(lender_name),
            'findings': []
        }
        
        return results
    
    def get_debtor_search_instructions(self, debtor_name):
        """
        Get instructions for searching by debtor name
        """
        return [
            {
                'step': 1,
                'action': 'Access Collateral Registry',
                'url': self.registry_info['website'],
                'instructions': 'Go to the DCRA website and navigate to Collateral Registry'
            },
            {
                'step': 2,
                'action': 'Select "Search by Debtor"',
                'instructions': 'Choose debtor search option'
            },
            {
                'step': 3,
                'action': 'Enter debtor name',
                'details': f'Enter: "{debtor_name}"',
                'tip': 'Try variations: full name, initials, common misspellings'
            },
            {
                'step': 4,
                'action': 'Review results',
                'instructions': 'Check all registrations under this name'
            },
            {
                'step': 5,
                'action': 'Note registration details',
                'details': 'Registration number, date, collateral description, secured party'
            }
        ]
    
    def get_collateral_search_instructions(self, collateral_description, owner_name=None):
        """
        Get instructions for searching by collateral description
        """
        instructions = [
            {
                'step': 1,
                'action': 'Access Collateral Registry',
                'url': self.registry_info['website'],
                'instructions': 'Go to the DCRA website'
            },
            {
                'step': 2,
                'action': 'Select "Search by Collateral"',
                'instructions': 'Choose collateral search option'
            },
            {
                'step': 3,
                'action': 'Enter collateral description',
                'details': f'Search for: "{collateral_description}"',
                'tip': 'Use general terms, serial numbers, identifying features'
            }
        ]
        
        if owner_name:
            instructions.append({
                'step': 4,
                'action': 'Filter by debtor name',
                'details': f'Check if {owner_name} appears as debtor',
                'significance': 'If your stolen property is under someone else\'s name, this is evidence'
            })
        
        instructions.append({
            'step': 5,
            'action': 'Check registration dates',
            'tip': 'Compare with date property was stolen',
            'significance': 'If registered AFTER theft, likely fraudulent'
        })
        
        return instructions
    
    def get_lender_search_instructions(self, lender_name):
        """
        Get instructions for searching by lender/secured party
        """
        return [
            {
                'step': 1,
                'action': 'Access Collateral Registry',
                'url': self.registry_info['website'],
                'instructions': 'Go to the DCRA website'
            },
            {
                'step': 2,
                'action': 'Select "Search by Secured Party"',
                'instructions': 'Choose secured party search option'
            },
            {
                'step': 3,
                'action': 'Enter lender name',
                'details': f'Search for: "{lender_name}"'
            },
            {
                'step': 4,
                'action': 'Review all registrations',
                'instructions': 'This lender\'s entire collateral portfolio'
            }
        ]
    
    def analyze_name(self, name, results):
        """
        Analyze name for potential red flags
        """
        # Check for common red flags
        if len(name.split()) < 2:
            results['warnings'].append({
                'type': 'CAUTION',
                'message': 'Single name only - may be incomplete',
                'action': 'Try searching with full name if available'
            })
        
        # This would be expanded with actual database checks
        
        return results
    
    def get_recommended_actions(self):
        """
        Get general recommended actions
        """
        return [
            {
                'priority': 'HIGH',
                'action': 'Search Collateral Registry',
                'reason': 'Check if any property is registered as collateral under your name',
                'method': 'Online search at dcraguyana.org'
            },
            {
                'priority': 'HIGH',
                'action': 'Check for unauthorized registrations',
                'reason': 'Someone may have used your property as collateral without consent',
                'method': 'Search by collateral description or serial number'
            },
            {
                'priority': 'MEDIUM',
                'action': 'Request official certificate',
                'reason': 'Get certified copy of any registrations found',
                'method': 'Visit Deeds Registry in person'
            }
        ]
    
    def get_stolen_property_actions(self, collateral_description):
        """
        Get actions specific to stolen property investigation
        """
        return [
            {
                'priority': 'CRITICAL',
                'action': 'Search if stolen property appears as collateral',
                'reason': 'Thieves may use stolen property to secure loans',
                'method': f'Search registry for: "{collateral_description}"'
            },
            {
                'priority': 'HIGH',
                'action': 'Compare registration dates with theft date',
                'reason': 'Property registered AFTER theft is strong evidence',
                'method': 'Note registration date and compare with police report'
            },
            {
                'priority': 'HIGH',
                'action': 'Identify secured party (lender)',
                'reason': 'The lender who accepted stolen collateral may be liable',
                'method': 'Note lender name from registration'
            },
            {
                'priority': 'HIGH',
                'action': 'Report to police',
                'reason': 'Fraudulent collateral registration is a crime',
                'method': 'Provide registry evidence to police'
            }
        ]
    
    def check_statute_of_limitations(self, registration_date):
        """
        Check if registration is still valid (usually 5-10 years)
        """
        try:
            if isinstance(registration_date, str):
                reg_date = datetime.fromisoformat(registration_date)
            else:
                reg_date = registration_date
            
            today = datetime.now()
            age = (today - reg_date).days / 365.25
            
            if age > 10:
                return "EXPIRED (over 10 years)"
            elif age > 7:
                return "EXPIRING SOON (7-10 years)"
            else:
                return "ACTIVE"
        except:
            return "UNKNOWN"
    
    def format_results(self, results):
        """
        Format search results for display
        """
        output = f"\n{'='*60}\n"
        output += f"🔐 COLLATERAL REGISTRY SEARCH RESULTS\n"
        output += f"{'='*60}\n"
        
        if results['search_type'] == 'debtor':
            output += f"Search Type: Debtor (Person giving collateral)\n"
            output += f"Name: {results['query']}\n"
        elif results['search_type'] == 'collateral':
            output += f"Search Type: Collateral (Property description)\n"
            output += f"Property: {results['query']}\n"
            if results.get('owner'):
                output += f"Owner: {results['owner']}\n"
        elif results['search_type'] == 'secured_party':
            output += f"Search Type: Secured Party (Lender)\n"
            output += f"Lender: {results['query']}\n"
        
        output += f"Date: {results['search_date']}\n"
        output += f"{'='*60}\n"
        
        # Registry Information
        output += f"\n📋 REGISTRY INFORMATION\n"
        output += f"{'-'*40}\n"
        output += f"Name: {self.registry_info['name']}\n"
        output += f"Authority: {self.registry_info['authority']}\n"
        output += f"Legal Basis: {self.registry_info['legal_basis']}\n"
        output += f"Website: {self.registry_info['website']}\n"
        output += f"Access: {self.registry_info['access']}\n"
        
        # Warnings
        if results.get('warnings'):
            output += f"\n⚠️  WARNINGS\n"
            output += f"{'-'*40}\n"
            for warning in results['warnings']:
                output += f"• [{warning['type']}] {warning['message']}\n"
                if 'action' in warning:
                    output += f"  Action: {warning['action']}\n"
                if 'significance' in warning:
                    output += f"  Note: {warning['significance']}\n"
        
        # Search Instructions
        output += f"\n🔍 SEARCH INSTRUCTIONS\n"
        output += f"{'-'*40}\n"
        for instruction in results['search_instructions']:
            output += f"\n{instruction['step']}. {instruction['action']}\n"
            if 'url' in instruction:
                output += f"   URL: {instruction['url']}\n"
            if 'details' in instruction:
                output += f"   Details: {instruction['details']}\n"
            if 'tip' in instruction:
                output += f"   💡 Tip: {instruction['tip']}\n"
            if 'significance' in instruction:
                output += f"   ⚠️  Note: {instruction['significance']}\n"
            output += f"   {instruction['instructions']}\n"
        
        # Recommended Actions
        if results.get('actions'):
            output += f"\n📋 RECOMMENDED ACTIONS\n"
            output += f"{'-'*40}\n"
            for action in results['actions']:
                output += f"\n🔴 [{action['priority']}] {action['action']}\n"
                output += f"   Reason: {action['reason']}\n"
                if 'method' in action:
                    output += f"   How: {action['method']}\n"
        
        output += f"\n{'='*60}\n"
        output += f"🤝 Created by techyy1 & DARYL\n"
        output += f"{'='*60}\n"
        
        return output
    
    def save_results(self, results, filename=None):
        """
        Save search results to file
        """
        if not filename:
            safe_name = re.sub(r'[^a-zA-Z0-9]', '_', results.get('query', 'collateral_search')[:30])
            filename = f"collateral_{results['search_type']}_{safe_name}_{datetime.now().strftime('%Y%m%d')}.txt"
        
        report = self.format_results(results)
        
        with open(filename, 'w') as f:
            f.write(report)
        
        print(f"\n💾 Results saved to: {filename}")
        return filename


# For testing
if __name__ == "__main__":
    searcher = CollateralSearch()
    
    # Test different search types
    if len(sys.argv) > 2:
        search_type = sys.argv[1]
        query = sys.argv[2]
        
        if search_type == 'debtor':
            results = searcher.search_by_debtor(query)
        elif search_type == 'collateral':
            owner = sys.argv[3] if len(sys.argv) > 3 else None
            results = searcher.search_by_collateral(query, owner)
        elif search_type == 'lender':
            results = searcher.search_by_secured_party(query)
        else:
            print("Usage: python collateral_search.py [debtor|collateral|lender] 'query' [owner]")
            sys.exit(1)
        
        print(searcher.format_results(results))
        searcher.save_results(results)
    
    else:
        # Demo with examples
        print("\n🔐 DEMO 1: Searching debtor 'John Smith'")
        results = searcher.search_by_debtor("John Smith")
        print(searcher.format_results(results))
        
        print("\n🔐 DEMO 2: Searching collateral 'Blue Toyota Hilux VIN:12345' with owner 'Ray'")
        results = searcher.search_by_collateral("Blue Toyota Hilux VIN:12345", "Ray")
        print(searcher.format_results(results))
        
        print("\n🔐 DEMO 3: Searching lender 'Bank of Guyana'")
        results = searcher.search_by_secured_party("Bank of Guyana")
        print(searcher.format_results(results))
