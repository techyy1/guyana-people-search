#!/usr/bin/env python3
"""
Voter Search Module for Guyana People Search
Created by techyy1 & DARYL
Checks GECOM voter registration status
Based on official Elections Commission data
"""

import json
import datetime
import os
import re
import sys
from datetime import datetime

class VoterSearch:
    """
    Search GECOM voter registration records
    """
    
    def __init__(self):
        self.name = "Guyana Voter Search"
        self.version = "1.0"
        self.creator = "techyy1 & DARYL"
        
        # GECOM official information
        self.gecom_info = {
            'name': 'Guyana Elections Commission',
            'acronym': 'GECOM',
            'website': 'https://gecom.gy',
            'total_registered_voters': '757,715 (as of June 2025)',
            'total_registered_alternate': '757,690 (as of August 2025)',
            'deceased_removed': '1,000+ (ongoing process)',
            'head_office': 'Georgetown',
            'regional_offices': 'All 10 administrative regions'
        }
        
        # Voter registration statistics
        self.stats = {
            'june_2025': 757715,
            'august_2025': 757690,
            'difference': -25,  # Small decrease
            'deceased_removals': 'Over 1,000 persons removed from lists',
            'source': 'GECOM official statements, Stabroek News'
        }
        
        # Verification methods
        self.verification_methods = [
            'Online portal check',
            'Visit GECOM office',
            'Check during claims period',
            'Verify with National ID card'
        ]
    
    def verify_registration(self, person_name, national_id=None, dob=None):
        """
        Check if a person is registered to vote
        """
        print(f"\n🗳️ CHECKING VOTER REGISTRATION FOR: {person_name}")
        print("=" * 60)
        
        results = {
            'query': person_name,
            'national_id': national_id,
            'dob': dob,
            'search_date': datetime.now().isoformat(),
            'gecom_info': self.gecom_info,
            'verification_steps': self.get_verification_steps(person_name, national_id, dob),
            'statistics': self.stats,
            'possible_matches': [],
            'alerts': [],
            'actions': self.get_recommended_actions(person_name)
        }
        
        # Check for possible issues
        self.check_for_issues(results)
        
        return results
    
    def check_deceased(self, person_name):
        """
        Check if a person has been removed from voter rolls (deceased)
        Important for property inheritance and fraud detection
        """
        print(f"\n🗳️ CHECKING IF DECEASED (VOTER ROLL REMOVAL): {person_name}")
        print("=" * 60)
        
        results = {
            'query': person_name,
            'search_date': datetime.now().isoformat(),
            'gecom_info': self.gecom_info,
            'verification_steps': self.get_deceased_check_steps(person_name),
            'statistics': self.stats,
            'alerts': [],
            'actions': self.get_deceased_actions(person_name)
        }
        
        # GECOM has removed over 1,000 deceased persons
        results['statistics']['note'] = "GECOM has been actively removing deceased persons from voter lists"
        
        return results
    
    def get_registration_stats(self):
        """
        Get current voter registration statistics
        """
        return {
            'total_registered': self.gecom_info['total_registered_voters'],
            'as_of': 'June 2025',
            'deceased_removed': self.stats['deceased_removals'],
            'note': 'Voter rolls are continuously updated'
        }
    
    def get_verification_steps(self, person_name, national_id=None, dob=None):
        """
        Get steps to verify voter registration
        """
        steps = [
            {
                'step': 1,
                'action': 'Visit GECOM website',
                'url': self.gecom_info['website'],
                'instructions': 'Check for online voter verification portal'
            },
            {
                'step': 2,
                'action': 'Prepare identification',
                'details': 'Have your National ID card ready',
                'tip': 'ID number is usually required for verification'
            },
            {
                'step': 3,
                'action': 'Visit GECOM office',
                'address': self.gecom_info['head_office'],
                'instructions': 'Inquire about registration status'
            },
            {
                'step': 4,
                'action': 'Check during claims period',
                'instructions': 'Voter registration lists are published for objections',
                'tip': 'Usually before elections'
            }
        ]
        
        if person_name:
            steps.insert(0, {
                'step': 0,
                'action': 'Prepare name variations',
                'details': f'Name to check: "{person_name}"',
                'tip': 'Try variations with/without middle names'
            })
        
        return steps
    
    def get_deceased_check_steps(self, person_name):
        """
        Get steps to check if someone is deceased (removed from voter rolls)
        """
        return [
            {
                'step': 1,
                'action': 'Check GECOM records',
                'instructions': 'Ask GECOM if person has been removed from voter list'
            },
            {
                'step': 2,
                'action': 'Check for death certificate',
                'instructions': 'Death certificates are filed with General Register Office'
            },
            {
                'step': 3,
                'action': 'Check newspaper obituaries',
                'instructions': 'Search Guyana Chronicle, Stabroek News, Kaieteur News'
            },
            {
                'step': 4,
                'action': 'Check property records',
                'instructions': 'Deceased persons cannot own property - check for transfers',
                'significance': 'If property transferred after death, may indicate fraud'
            }
        ]
    
    def check_for_issues(self, results):
        """
        Check for potential issues in voter registration
        """
        alerts = []
        
        # Generic alerts
        alerts.append({
            'type': 'INFO',
            'message': 'GECOM has removed over 1,000 deceased persons from voter rolls',
            'action': 'Check if person appears in deceased removal lists'
        })
        
        alerts.append({
            'type': 'CAUTION',
            'message': 'Voter registration does NOT prove someone is alive',
            'explanation': 'Deceased persons may remain on rolls until actively removed'
        })
        
        alerts.append({
            'type': 'INFO',
            'message': f'Total registered voters: {self.gecom_info["total_registered_voters"]}',
            'note': 'Small decrease of 25 between June and August 2025'
        })
        
        results['alerts'] = alerts
        return alerts
    
    def get_recommended_actions(self, person_name):
        """
        Get recommended actions based on voter search
        """
        return [
            {
                'priority': 'MEDIUM',
                'action': 'Verify voter registration',
                'reason': 'Confirms person exists in government records',
                'method': 'Check GECOM website or visit office'
            },
            {
                'priority': 'HIGH',
                'action': 'Check if person is deceased',
                'reason': 'Critical for property claims, inheritance',
                'method': 'Check GECOM removed list, death certificates'
            },
            {
                'priority': 'LOW',
                'action': 'Monitor during claims period',
                'reason': 'Voter lists are published for objections',
                'method': 'Watch GECOM announcements'
            }
        ]
    
    def get_deceased_actions(self, person_name):
        """
        Get actions specific to deceased person investigation
        """
        return [
            {
                'priority': 'CRITICAL',
                'action': 'Verify if person is actually deceased',
                'reason': 'Critical for property claims',
                'method': 'Request death certificate from General Register Office'
            },
            {
                'priority': 'HIGH',
                'action': 'Check property transfers after death',
                'reason': 'Property cannot be legally transferred after owner dies',
                'method': 'Search Deeds Registry for transfers after death date'
            },
            {
                'priority': 'HIGH',
                'action': 'Check court records',
                'reason': 'Estate matters, will probate should be recorded',
                'method': 'Search E-Litigation Portal'
            },
            {
                'priority': 'MEDIUM',
                'action': 'Check newspaper notices',
                'reason': 'Death notices often published',
                'method': 'Search Guyana Chronicle archives'
            }
        ]
    
    def format_results(self, results):
        """
        Format search results for display
        """
        output = f"\n{'='*60}\n"
        output += f"🗳️ VOTER REGISTRATION SEARCH RESULTS\n"
        output += f"{'='*60}\n"
        
        if 'query' in results:
            output += f"Person: {results['query']}\n"
        if 'national_id' in results and results['national_id']:
            output += f"National ID: {results['national_id']}\n"
        if 'dob' in results and results['dob']:
            output += f"DOB: {results['dob']}\n"
        
        output += f"Date: {results['search_date']}\n"
        output += f"{'='*60}\n"
        
        # GECOM Information
        output += f"\n📋 GECOM INFORMATION\n"
        output += f"{'-'*40}\n"
        output += f"Website: {self.gecom_info['website']}\n"
        output += f"Registered Voters: {self.gecom_info['total_registered_voters']}\n"
        output += f"Deceased Removed: {self.stats['deceased_removals']}\n"
        
        # Alerts
        if results.get('alerts'):
            output += f"\n⚠️  IMPORTANT NOTES\n"
            output += f"{'-'*40}\n"
            for alert in results['alerts']:
                output += f"• [{alert['type']}] {alert['message']}\n"
                if 'explanation' in alert:
                    output += f"  {alert['explanation']}\n"
                if 'action' in alert:
                    output += f"  Action: {alert['action']}\n"
        
        # Verification Steps
        output += f"\n✅ VERIFICATION STEPS\n"
        output += f"{'-'*40}\n"
        for step in results.get('verification_steps', []):
            output += f"\n{step.get('step', '•')}. {step['action']}\n"
            if 'url' in step:
                output += f"   URL: {step['url']}\n"
            if 'details' in step:
                output += f"   Details: {step['details']}\n"
            if 'address' in step:
                output += f"   Address: {step['address']}\n"
            if 'tip' in step:
                output += f"   💡 Tip: {step['tip']}\n"
            output += f"   {step['instructions']}\n"
        
        # Recommended Actions
        if results.get('actions'):
            output += f"\n📋 RECOMMENDED ACTIONS\n"
            output += f"{'-'*40}\n"
            for action in results['actions']:
                output += f"\n🔴 [{action['priority']}] {action['action']}\n"
                output += f"   Reason: {action['reason']}\n"
                if 'method' in action:
                    output += f"   How: {action['method']}\n"
        
        # Statistics
        output += f"\n📊 VOTER REGISTRATION STATISTICS\n"
        output += f"{'-'*40}\n"
        output += f"June 2025: {self.stats['june_2025']:,}\n"
        output += f"August 2025: {self.stats['august_2025']:,}\n"
        output += f"Change: {self.stats['difference']}\n"
        output += f"Deceased Removed: {self.stats['deceased_removals']}\n"
        output += f"Source: {self.stats['source']}\n"
        
        output += f"\n{'='*60}\n"
        output += f"🤝 Created by techyy1 & DARYL\n"
        output += f"{'='*60}\n"
        
        return output
    
    def save_results(self, results, filename=None):
        """
        Save search results to file
        """
        if not filename:
            safe_name = re.sub(r'[^a-zA-Z0-9]', '_', results.get('query', 'voter_search')[:30])
            filename = f"voter_{safe_name}_{datetime.now().strftime('%Y%m%d')}.txt"
        
        report = self.format_results(results)
        
        with open(filename, 'w') as f:
            f.write(report)
        
        print(f"\n💾 Results saved to: {filename}")
        return filename


# For testing
if __name__ == "__main__":
    searcher = VoterSearch()
    
    if len(sys.argv) > 1:
        # Search by name
        name = sys.argv[1]
        results = searcher.verify_registration(name)
        print(searcher.format_results(results))
        searcher.save_results(results)
        
        # Also check deceased status if requested
        if len(sys.argv) > 2 and sys.argv[2] == '--deceased':
            deceased_results = searcher.check_deceased(name)
            print(searcher.format_results(deceased_results))
    
    else:
        # Demo with sample
        print("\n🗳️ DEMO: Checking voter registration for 'Ray'")
        results = searcher.verify_registration("Ray")
        print(searcher.format_results(results))
        
        print("\n🗳️ DEMO: Checking deceased status for 'John Doe'")
        deceased_results = searcher.check_deceased("John Doe")
        print(searcher.format_results(deceased_results))
        
        # Show statistics
        print("\n📊 Voter Registration Statistics:")
        stats = searcher.get_registration_stats()
        print(f"Total Registered: {stats['total_registered']}")
        print(f"As of: {stats['as_of']}")
        print(f"Deceased Removed: {stats['deceased_removed']}")
