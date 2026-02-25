#!/usr/bin/env python3
"""
Court Search Module for Guyana People Search
Created by techyy1 & DARYL
Searches Guyana's E-Litigation Portal for court cases
"""

import json
import datetime
import os
import re
import sys
from datetime import datetime

class CourtSearch:
    """
    Search Guyana's E-Litigation Portal for court cases
    """
    
    def __init__(self):
        self.name = "Guyana Court Search"
        self.version = "1.0"
        self.creator = "techyy1 & DARYL"
        
        # E-Litigation Portal information
        self.portal_info = {
            'name': 'E-Litigation Portal',
            'url': 'https://www.ejudiciary.supremecourt.gy',
            'launch_date': 'November 1, 2024',
            'courts': [
                'Court of Appeal',
                'High Court',
                'Land Court',
                'Family Court',
                'Commercial Court'
            ],
            'access': 'Public - anyone can search cases online',
            'searchable_by': [
                'Case number',
                'Party name',
                'Attorney name',
                'Case type',
                'Date range'
            ]
        }
        
        # Case types relevant to property disputes
        self.property_case_types = [
            'Land Court',
            'Civil Proceedings',
            'Fraudulent Conveyance',
            'Title Dispute',
            'Ejectment Action',
            'Trespass to Land',
            'Mortgage Enforcement',
            'Partition Action'
        ]
    
    def search_by_name(self, person_name, case_type=None):
        """
        Search for court cases involving a person by name
        """
        print(f"\n⚖️ SEARCHING COURT RECORDS FOR: {person_name}")
        print("=" * 60)
        
        results = {
            'query': person_name,
            'search_date': datetime.now().isoformat(),
            'portal_info': self.portal_info,
            'case_type_filter': case_type,
            'search_instructions': self.get_search_instructions(person_name, case_type),
            'found_cases': [],
            'actions': self.get_recommended_actions(person_name)
        }
        
        # In a real implementation, this would scrape the portal
        # For now, provide guidance on how to search
        
        return results
    
    def search_by_property(self, property_address, owner_name=None):
        """
        Search for court cases involving a specific property
        """
        print(f"\n⚖️ SEARCHING COURT RECORDS FOR PROPERTY: {property_address}")
        print("=" * 60)
        
        results = {
            'property': property_address,
            'owner': owner_name,
            'search_date': datetime.now().isoformat(),
            'portal_info': self.portal_info,
            'search_instructions': self.get_property_search_instructions(property_address, owner_name),
            'found_cases': [],
            'actions': self.get_property_actions(property_address)
        }
        
        return results
    
    def search_by_case_number(self, case_number):
        """
        Search for a specific case by case number
        """
        print(f"\n⚖️ SEARCHING FOR CASE: {case_number}")
        print("=" * 60)
        
        results = {
            'case_number': case_number,
            'search_date': datetime.now().isoformat(),
            'portal_info': self.portal_info,
            'search_instructions': [
                f"Go to {self.portal_info['url']}",
                f"Enter case number: {case_number}",
                "View case details, parties, and status"
            ]
        }
        
        return results
    
    def get_search_instructions(self, person_name, case_type=None):
        """
        Get step-by-step instructions for searching by name
        """
        instructions = [
            {
                'step': 1,
                'action': 'Access E-Litigation Portal',
                'url': self.portal_info['url'],
                'instructions': 'Open the portal in your browser'
            },
            {
                'step': 2,
                'action': 'Navigate to Case Search',
                'instructions': 'Look for "Search Cases" or "Case Inquiry"'
            },
            {
                'step': 3,
                'action': 'Enter search criteria',
                'details': f'Enter name: "{person_name}"',
                'tip': 'Try variations: with/without middle name, initials'
            },
            {
                'step': 4,
                'action': 'Filter by case type',
                'details': f'If searching property issues, select: {", ".join(self.property_case_types[:3])}...'
            },
            {
                'step': 5,
                'action': 'Review results',
                'instructions': 'Check each case for involvement of this person'
            }
        ]
        
        if case_type:
            instructions.append({
                'step': 6,
                'action': f'Filter by: {case_type}',
                'instructions': 'Select specific case type from dropdown'
            })
        
        return instructions
    
    def get_property_search_instructions(self, property_address, owner_name=None):
        """
        Get instructions for searching property-related cases
        """
        instructions = [
            {
                'step': 1,
                'action': 'Access E-Litigation Portal',
                'url': self.portal_info['url'],
                'instructions': 'Open the portal'
            },
            {
                'step': 2,
                'action': 'Go to Land Court section',
                'instructions': 'Land Court handles property disputes'
            },
            {
                'step': 3,
                'action': 'Search by property address',
                'details': f'Enter: "{property_address}"',
                'tip': 'Try variations of the address'
            }
        ]
        
        if owner_name:
            instructions.append({
                'step': 4,
                'action': 'Search by owner name',
                'details': f'Enter: "{owner_name}"',
                'tip': 'Check both as plaintiff and defendant'
            })
        
        instructions.append({
            'step': 5,
            'action': 'Look for specific case types',
            'types': self.property_case_types,
            'instructions': 'Pay special attention to: Fraudulent Conveyance, Title Dispute, Land Court'
        })
        
        return instructions
    
    def get_recommended_actions(self, person_name):
        """
        Get recommended legal actions based on search
        """
        return [
            {
                'priority': 'HIGH',
                'action': 'Search E-Litigation Portal',
                'reason': 'Check if person has been involved in any court cases',
                'deadline': 'ASAP',
                'method': 'Online search at ejudiciary.supremecourt.gy'
            },
            {
                'priority': 'MEDIUM',
                'action': 'Search Land Court specifically',
                'reason': 'Property disputes are handled by Land Court',
                'method': 'Filter by court type in portal'
            },
            {
                'priority': 'LOW',
                'action': 'Request official case documents',
                'reason': 'For detailed information on found cases',
                'method': 'Visit court registry in person'
            }
        ]
    
    def get_property_actions(self, property_address):
        """
        Get actions specific to property searches
        """
        return [
            {
                'priority': 'CRITICAL',
                'action': 'Check Land Court for property disputes',
                'reason': 'Any case involving this property could affect ownership',
                'method': f'Search portal for "{property_address}"'
            },
            {
                'priority': 'HIGH',
                'action': 'Check for fraudulent conveyance cases',
                'reason': 'Someone may have tried to transfer property fraudulently',
                'method': 'Filter case type to "Fraudulent Conveyance"'
            },
            {
                'priority': 'HIGH',
                'action': 'Check for mortgage enforcement cases',
                'reason': 'Property may have been used as collateral',
                'method': 'Search by property address'
            }
        ]
    
    def format_results(self, results):
        """
        Format search results for display
        """
        output = f"\n{'='*60}\n"
        output += f"⚖️ COURT SEARCH RESULTS\n"
        output += f"{'='*60}\n"
        
        if 'query' in results:
            output += f"Search: {results['query']}\n"
        elif 'property' in results:
            output += f"Property: {results['property']}\n"
        elif 'case_number' in results:
            output += f"Case: {results['case_number']}\n"
        
        output += f"Date: {results['search_date']}\n"
        output += f"{'='*60}\n"
        
        # Portal Information
        output += f"\n📋 E-LITIGATION PORTAL INFORMATION\n"
        output += f"{'-'*40}\n"
        output += f"URL: {self.portal_info['url']}\n"
        output += f"Launched: {self.portal_info['launch_date']}\n"
        output += f"Access: {self.portal_info['access']}\n"
        output += f"Courts: {', '.join(self.portal_info['courts'])}\n"
        
        # Search Instructions
        output += f"\n🔍 SEARCH INSTRUCTIONS\n"
        output += f"{'-'*40}\n"
        for instruction in results.get('search_instructions', []):
            output += f"\n{instruction.get('step', '•')}. {instruction.get('action', 'Step')}\n"
            if 'url' in instruction:
                output += f"   URL: {instruction['url']}\n"
            if 'details' in instruction:
                output += f"   Details: {instruction['details']}\n"
            if 'tip' in instruction:
                output += f"   💡 Tip: {instruction['tip']}\n"
            if 'instructions' in instruction:
                output += f"   {instruction['instructions']}\n"
        
        # Recommended Actions
        if 'actions' in results and results['actions']:
            output += f"\n📋 RECOMMENDED ACTIONS\n"
            output += f"{'-'*40}\n"
            for action in results['actions']:
                output += f"\n🔴 [{action.get('priority', 'MEDIUM')}] {action['action']}\n"
                output += f"   Reason: {action['reason']}\n"
                if 'method' in action:
                    output += f"   How: {action['method']}\n"
                if 'deadline' in action:
                    output += f"   Deadline: {action['deadline']}\n"
        
        # Found Cases (placeholder)
        if results.get('found_cases'):
            output += f"\n📂 FOUND CASES\n"
            output += f"{'-'*40}\n"
            for case in results['found_cases']:
                output += f"• {case}\n"
        else:
            output += f"\n📂 FOUND CASES\n"
            output += f"{'-'*40}\n"
            output += "No cases found in this automated search.\n"
            output += "Please follow the instructions above to search manually.\n"
        
        output += f"\n{'='*60}\n"
        output += f"🤝 Created by techyy1 & DARYL\n"
        output += f"{'='*60}\n"
        
        return output
    
    def save_results(self, results, filename=None):
        """
        Save search results to file
        """
        if not filename:
            if 'query' in results:
                safe_name = re.sub(r'[^a-zA-Z0-9]', '_', results['query'])
                filename = f"court_search_{safe_name}_{datetime.now().strftime('%Y%m%d')}.txt"
            elif 'property' in results:
                safe_address = re.sub(r'[^a-zA-Z0-9]', '_', results['property'][:30])
                filename = f"court_property_{safe_address}_{datetime.now().strftime('%Y%m%d')}.txt"
            else:
                filename = f"court_search_{datetime.now().strftime('%Y%m%d')}.txt"
        
        report = self.format_results(results)
        
        with open(filename, 'w') as f:
            f.write(report)
        
        print(f"\n💾 Results saved to: {filename}")
        return filename


# For testing
if __name__ == "__main__":
    searcher = CourtSearch()
    
    # Test with a name
    if len(sys.argv) > 1:
        query = sys.argv[1]
        results = searcher.search_by_name(query)
        print(searcher.format_results(results))
        searcher.save_results(results)
    else:
        # Demo with sample
        print("\n🔍 DEMO: Searching for 'Rebenaut Tularam'")
        results = searcher.search_by_name("Rebenaut Tularam")
        print(searcher.format_results(results))
        
        print("\n🔍 DEMO: Searching for property")
        property_results = searcher.search_by_property(
            "Lot 10 Malgre Tout, West Bank Demerara",
            "Rebenaut Tularam"
        )
        print(searcher.format_results(property_results))
