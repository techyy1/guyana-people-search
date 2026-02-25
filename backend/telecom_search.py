#!/usr/bin/env python3
"""
Telecom Provider Search Module for Guyana People Search
Created by techyy1 & DARYL
Searches One Communications (GTT) and Digicel Guyana records
"""

import json
import datetime
import re
import sys
from datetime import datetime

class TelecomSearch:
    """
    Search telecom provider records for people and numbers
    Covers: One Communications (formerly GTT) and Digicel Guyana
    """
    
    def __init__(self):
        self.name = "Guyana Telecom Search"
        self.version = "1.0"
        self.creator = "techyy1 & DARYL"
        
        # Provider information
        self.providers = {
            'one_communications': {
                'name': 'One Communications',
                'former_name': 'Guyana Telephone and Telegraph (GTT)',
                'headquarters': '55 Brickdam Street, Georgetown [citation:2]',
                'founded': 1991,
                'services': ['Mobile', 'Fixed line', 'Fixed wireless', 'WiMax', 'IP', 'MPLS'],
                'prefix': '+592',
                'customer_service': '488 (from GTT line)',
                'balance_check': '*100*2*4#',
                'subsidiaries': ['GTT+', 'GTT Fibre', 'MMG', 'ATOC'],
                'note': 'Rebranded from GTT to One Communications in 2024'
            },
            'digicel': {
                'name': 'Digicel Guyana',
                'full_name': 'Digicel Guyana Limited',
                'headquarters': 'New Pegasus Corporate Office, Seawall Road, Georgetown [citation:4]',
                'customer_service': {
                    'from_mobile': '100',
                    'from_fixed': '+592-660-1000'
                },
                'email': 'Guyana.Customercare@digicelgroup.com [citation:4]',
                'stores': [
                    {'name': 'Digicel Guyana Limited', 'address': 'Seawall Road, Georgetown'},
                    {'name': 'The Cell', 'address': '7-9 Strand, New Amsterdam Berbice'},
                    {'name': 'Cellular Plus', 'address': '111-112 Regent and Camp Street, Georgetown'},
                    {'name': 'Speedtalk', 'address': '31 First Avenue Bartica, Essequibo River'},
                    {'name': 'Cellsmart', 'address': '13-15 Republic Avenue McKenzie, Linden'}
                ],
                'mcc_mnc': '738 01 [citation:7]',
                'prefix': '+592600 [citation:7]',
                'balance_check': '*120#',
                'data_check': '*141#'
            }
        }
        
        # Guyana country code info
        self.guyana_info = {
            'country_code': '+592',
            'mcc_mnc_codes': 5,
            'total_routes': 18,
            'operators': ['Digicel', 'Cellink Plus', 'Roc (fixed)']
        }
    
    def search_by_name(self, name):
        """
        Search for a person in telecom records (simulated)
        In real implementation, this would require legal access
        """
        print(f"\n📱 SEARCHING TELECOM RECORDS FOR: {name}")
        print("=" * 60)
        
        results = {
            'query': name,
            'search_date': datetime.now().isoformat(),
            'providers': {},
            'disclaimer': 'Full name searches require legal authorization',
            'public_info': self.get_public_info(name),
            'ussd_codes': self.get_ussd_codes(),
            'actions': self.get_recommended_actions(name)
        }
        
        return results
    
    def search_by_number(self, phone_number):
        """
        Look up information about a phone number
        Identify provider and provide basic info
        """
        print(f"\n📱 LOOKING UP NUMBER: {phone_number}")
        print("=" * 60)
        
        # Clean the number
        cleaned = re.sub(r'[^0-9+]', '', phone_number)
        
        results = {
            'query': phone_number,
            'cleaned': cleaned,
            'search_date': datetime.now().isoformat(),
            'provider': self.identify_provider(cleaned),
            'formatting': self.get_formatting_info(cleaned),
            'actions': self.get_number_actions(cleaned)
        }
        
        return results
    
    def identify_provider(self, number):
        """
        Identify which provider a number belongs to
        Based on prefixes [citation:7]
        """
        provider_info = {
            'provider': 'Unknown',
            'confidence': 'Low',
            'possible_providers': []
        }
        
        # Remove non-digits for checking
        digits = re.sub(r'[^0-9]', '', number)
        
        # Check for Digicel prefix (600)
        if digits.startswith('592600') or '600' in digits[-7:]:
            provider_info = {
                'provider': 'Digicel',
                'confidence': 'Medium',
                'prefix': '+592600',
                'mcc_mnc': '738 01',
                'note': 'Digicel mobile numbers typically start with 600 [citation:7]'
            }
        
        # Check for Cellink Plus (609)
        elif digits.startswith('592609') or '609' in digits[-7:]:
            provider_info = {
                'provider': 'Cellink Plus',
                'confidence': 'Medium',
                'prefix': '+592609',
                'mcc_mnc': '738 02',
                'note': 'Cellink Plus mobile numbers typically start with 609 [citation:7]'
            }
        
        # Check for fixed lines
        elif len(digits) <= 7 or digits.startswith('5922'):
            provider_info = {
                'provider': 'Fixed line (likely One Communications)',
                'confidence': 'Medium',
                'note': 'Fixed lines are typically provided by One Communications (formerly GTT)'
            }
        
        return provider_info
    
    def get_formatting_info(self, number):
        """
        Get proper formatting for Guyana numbers
        """
        digits = re.sub(r'[^0-9]', '', number)
        
        info = {
            'country_code': '+592',
            'local_format': '',
            'international_format': '',
            'examples': [
                '+592 600 1234 (Digicel mobile)',
                '+592 609 1234 (Cellink Plus)',
                '+592 225 1234 (Georgetown fixed line)'
            ]
        }
        
        # Format based on length
        if len(digits) == 7:
            info['local_format'] = f"{digits[:3]} {digits[3:]}"
            info['international_format'] = f"+592 {digits[:3]} {digits[3:]}"
        elif len(digits) == 10 and digits.startswith('592'):
            info['local_format'] = f"{digits[3:6]} {digits[6:]}"
            info['international_format'] = f"+{digits[:3]} {digits[3:6]} {digits[6:]}"
        
        return info
    
    def get_public_info(self, name):
        """
        Get publicly available information (not private account data)
        """
        return {
            'note': 'Direct subscriber information is private',
            'public_sources': [
                'Business directories (if business owner)',
                'News articles mentioning the person',
                'Court records (if involved in cases)',
                'Property records (if property owner)'
            ],
            'suggestions': [
                'Search news sources for mentions',
                'Check court records for cases',
                'Look up property records',
                'Use our other search modules'
            ]
        }
    
    def get_ussd_codes(self):
        """
        Get USSD codes for checking your own account [citation:10]
        """
        return {
            'digicel': {
                'balance': '*120#',
                'data': '*141#'
            },
            'one_communications': {
                'balance': '*100*2*4#',
                'customer_service': '488'
            },
            'note': 'These codes work ONLY from your own phone on the respective network'
        }
    
    def get_recommended_actions(self, name):
        """
        Get recommended actions for person search
        """
        return [
            {
                'priority': 'MEDIUM',
                'action': 'Check if person owns a business',
                'reason': 'Business owners may be listed in directories',
                'method': 'Search business registry'
            },
            {
                'priority': 'LOW',
                'action': 'Search news for mentions',
                'reason': 'Newspapers may reference people',
                'method': 'Use news_search.py module'
            },
            {
                'priority': 'INFO',
                'action': 'Private information',
                'note': 'Telecom subscriber data is protected by privacy laws'
            }
        ]
    
    def get_number_actions(self, number):
        """
        Get actions for number lookup
        """
        return [
            {
                'priority': 'HIGH',
                'action': 'Verify formatting',
                'method': f'Use international format: +592 XXX XXXX'
            },
            {
                'priority': 'MEDIUM',
                'action': 'Check if business line',
                'method': 'Business numbers may be listed publicly'
            },
            {
                'priority': 'INFO',
                'action': 'Privacy notice',
                'note': 'Reverse lookup of private numbers requires legal authorization'
            }
        ]
    
    def format_results(self, results):
        """
        Format search results for display
        """
        output = f"\n{'='*60}\n"
        output += f"📱 TELECOM SEARCH RESULTS\n"
        output += f"{'='*60}\n"
        
        if 'query' in results:
            output += f"Query: {results['query']}\n"
        output += f"Date: {results['search_date']}\n"
        output += f"{'='*60}\n"
        
        # Provider information
        if 'provider' in results:
            provider = results['provider']
            output += f"\n📋 PROVIDER INFORMATION\n"
            output += f"{'-'*40}\n"
            output += f"Provider: {provider.get('provider', 'Unknown')}\n"
            output += f"Confidence: {provider.get('confidence', 'N/A')}\n"
            if 'prefix' in provider:
                output += f"Prefix: {provider['prefix']}\n"
            if 'mcc_mnc' in provider:
                output += f"MCC/MNC: {provider['mcc_mnc']}\n"
            if 'note' in provider:
                output += f"Note: {provider['note']}\n"
        
        # Formatting info
        if 'formatting' in results:
            fmt = results['formatting']
            output += f"\n📞 NUMBER FORMATTING\n"
            output += f"{'-'*40}\n"
            output += f"Country code: {fmt.get('country_code', '+592')}\n"
            if 'local_format' in fmt and fmt['local_format']:
                output += f"Local format: {fmt['local_format']}\n"
            if 'international_format' in fmt and fmt['international_format']:
                output += f"International: {fmt['international_format']}\n"
            output += f"\nExamples:\n"
            for ex in fmt.get('examples', []):
                output += f"  • {ex}\n"
        
        # USSD Codes
        if 'ussd_codes' in results:
            ussd = results['ussd_codes']
            output += f"\n📲 USSD CODES (for your own phone) [citation:10]\n"
            output += f"{'-'*40}\n"
            output += f"Digicel:\n"
            output += f"  • Balance: {ussd['digicel']['balance']}\n"
            output += f"  • Data: {ussd['digicel']['data']}\n"
            output += f"One Communications (GTT):\n"
            output += f"  • Balance: {ussd['one_communications']['balance']}\n"
            output += f"  • Customer service: {ussd['one_communications']['customer_service']}\n"
            output += f"\nNote: {ussd['note']}\n"
        
        # Recommended actions
        if 'actions' in results:
            output += f"\n📋 RECOMMENDED ACTIONS\n"
            output += f"{'-'*40}\n"
            for action in results['actions']:
                priority = action.get('priority', 'INFO')
                output += f"\n🔴 [{priority}] {action['action']}\n"
                if 'method' in action:
                    output += f"   How: {action['method']}\n"
                if 'note' in action:
                    output += f"   Note: {action['note']}\n"
                if 'reason' in action:
                    output += f"   Reason: {action['reason']}\n"
        
        output += f"\n{'='*60}\n"
        output += f"🤝 Created by techyy1 & DARYL\n"
        output += f"Data sources: One Communications, Digicel Guyana, TelecomsXChange [citation:7]\n"
        output += f"{'='*60}\n"
        
        return output
    
    def save_results(self, results, filename=None):
        """
        Save results to file
        """
        if not filename:
            query = str(results.get('query', 'telecom_search'))
            safe_name = re.sub(r'[^a-zA-Z0-9]', '_', query[:30])
            filename = f"telecom_{safe_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        report = self.format_results(results)
        
        with open(filename, 'w') as f:
            f.write(report)
        
        print(f"\n💾 Results saved to: {filename}")
        return filename


# For testing
if __name__ == "__main__":
    searcher = TelecomSearch()
    
    if len(sys.argv) > 2:
        if sys.argv[1] == 'name':
            results = searcher.search_by_name(sys.argv[2])
            print(searcher.format_results(results))
            searcher.save_results(results)
        elif sys.argv[1] == 'number':
            results = searcher.search_by_number(sys.argv[2])
            print(searcher.format_results(results))
            searcher.save_results(results)
    else:
        print("\n📱 TELECOM SEARCH MODULE")
        print("=" * 60)
        print("Usage:")
        print("  python telecom_search.py name 'Person Name'")
        print("  python telecom_search.py number '+5926001234'")
        print("\nExamples:")
        print("  python telecom_search.py number '6001234'")
        print("  python telecom_search.py number '+592 600 1234'")
        print("=" * 60)
