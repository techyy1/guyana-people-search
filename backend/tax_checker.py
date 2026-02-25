#!/usr/bin/env python3
"""
Tax Checker Module for Guyana People Search
Created by techyy1 & DARYL
Checks property tax status with Guyana Revenue Authority (GRA)
"""

import json
import datetime
import os
import re
from datetime import datetime

class TaxChecker:
    """
    Check property tax status with GRA
    Provides guidance on how to verify property tax payments
    """
    
    def __init__(self):
        self.name = "GRA Tax Checker"
        self.version = "1.0"
        self.creator = "techyy1 & DARYL"
        
        # GRA official information
        self.gra_info = {
            'website': 'https://www.gra.gov.gy',
            'property_tax_url': 'https://www.gra.gov.gy/property-tax-individuals/',
            'filing_info_url': 'https://www.gra.gov.gy/business/tax-operations-and-services/property-tax/submitting-your-returns/',
            'payment_methods': [
                'MMG (Mobile Money Guyana)',
                'Bill Express',
                'Banks (various)',
                'GRA online portal'
            ],
            'head_office': 'GRA Head Office, Camp Street, Georgetown',
            'phone': '+592 223-7501'
        }
        
        # Warning signs for property tax issues
        self.warning_signs = [
            'No tax records found for address',
            'Property not listed under owner name',
            'Taxes unpaid for multiple years',
            'Owner mismatch between deeds and tax records',
            'Property listed as "inactive" or "removed"'
        ]
    
    def check_property_tax(self, property_address, owner_name=None):
        """
        Main function - provides guidance on checking property tax status
        """
        print(f"\n💰 PROPERTY TAX CHECKER")
        print("=" * 60)
        print(f"Property: {property_address}")
        if owner_name:
            print(f"Owner: {owner_name}")
        print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print("=" * 60)
        
        results = {
            'property_address': property_address,
            'owner_name': owner_name,
            'check_date': datetime.now().isoformat(),
            'gra_contact': self.gra_info,
            'verification_steps': self.get_verification_steps(property_address, owner_name),
            'red_flags': [],
            'actions': self.get_recommended_actions(property_address)
        }
        
        # Analyze for potential issues
        self.analyze_tax_situation(results)
        
        return results
    
    def get_verification_steps(self, property_address, owner_name=None):
        """
        Get step-by-step instructions for tax verification
        """
        steps = [
            {
                'step': 1,
                'action': 'Visit GRA website',
                'url': self.gra_info['property_tax_url'],
                'instructions': 'Check online portal for property tax information'
            },
            {
                'step': 2,
                'action': 'Call GRA',
                'phone': self.gra_info['phone'],
                'instructions': f'Ask about property tax status for: {property_address}'
            },
            {
                'step': 3,
                'action': 'Visit GRA Head Office',
                'address': self.gra_info['head_office'],
                'instructions': 'Bring: ID card, property documents, address details'
            },
            {
                'step': 4,
                'action': 'Request property tax history',
                'instructions': 'Ask for: Payment history, current balance, owner of record'
            }
        ]
        
        if owner_name:
            steps.append({
                'step': 5,
                'action': 'Verify owner name',
                'instructions': f'Confirm if {owner_name} is listed as property owner for tax purposes'
            })
        
        return steps
    
    def get_recommended_actions(self, property_address):
        """
        Get recommended actions based on property address
        """
        return [
            {
                'priority': 'HIGH',
                'action': 'Check if property taxes are being paid',
                'reason': 'If no taxes paid, property may be intentionally hidden',
                'deadline': 'ASAP',
                'method': 'Call GRA or visit in person'
            },
            {
                'priority': 'MEDIUM',
                'action': 'Request official tax certificate',
                'reason': 'Provides legal proof of tax status',
                'cost': 'May have small fee',
                'method': 'Apply at GRA office'
            },
            {
                'priority': 'HIGH',
                'action': 'Compare owner name on tax records vs deeds registry',
                'reason': 'Mismatch could indicate fraudulent transfer',
                'method': 'Check both GRA and Deeds Registry'
            },
            {
                'priority': 'URGENT',
                'action': 'Check for outstanding tax liabilities',
                'reason': 'Unpaid taxes could lead to property auction',
                'method': 'Request full tax history'
            }
        ]
    
    def analyze_tax_situation(self, results):
        """
        Analyze for potential tax-related issues
        """
        red_flags = []
        
        # Generic red flags that apply to any property
        red_flags.append({
            'flag': 'No tax records found',
            'risk': 'HIGH',
            'meaning': 'Property may be intentionally kept off tax rolls to avoid detection',
            'action': 'Visit GRA in person with property documents'
        })
        
        red_flags.append({
            'flag': 'Unpaid taxes for multiple years',
            'risk': 'HIGH',
            'meaning': 'Property may be abandoned or owner may be avoiding attention',
            'action': 'Request full payment history'
        })
        
        red_flags.append({
            'flag': 'Owner mismatch',
            'risk': 'CRITICAL',
            'meaning': 'Different owner on tax records than deeds registry could indicate fraud',
            'action': 'Urgently verify both records'
        })
        
        results['red_flags'] = red_flags
        return red_flags
    
    def format_report(self, results):
        """
        Format results as a readable report
        """
        report = f"\n{'='*60}\n"
        report += f"💰 GRA PROPERTY TAX REPORT\n"
        report += f"{'='*60}\n"
        report += f"Property: {results['property_address']}\n"
        if results.get('owner_name'):
            report += f"Owner: {results['owner_name']}\n"
        report += f"Check Date: {results['check_date']}\n"
        report += f"{'='*60}\n"
        
        # Red Flags
        if results['red_flags']:
            report += f"\n⚠️  POTENTIAL RED FLAGS\n"
            report += f"{'-'*40}\n"
            for flag in results['red_flags']:
                report += f"• {flag['flag']}\n"
                report += f"  Risk: {flag['risk']}\n"
                report += f"  Meaning: {flag['meaning']}\n"
                report += f"  Action: {flag['action']}\n\n"
        
        # Recommended Actions
        report += f"\n📋 RECOMMENDED ACTIONS\n"
        report += f"{'-'*40}\n"
        for action in results['actions']:
            report += f"\n🔴 [{action['priority']}] {action['action']}\n"
            report += f"   Reason: {action['reason']}\n"
            if 'deadline' in action:
                report += f"   Deadline: {action['deadline']}\n"
            if 'method' in action:
                report += f"   How: {action['method']}\n"
            if 'cost' in action:
                report += f"   Cost: {action['cost']}\n"
        
        # Verification Steps
        report += f"\n✅ VERIFICATION STEPS\n"
        report += f"{'-'*40}\n"
        for step in results['verification_steps']:
            report += f"\n{step['step']}. {step['action']}\n"
            if 'url' in step:
                report += f"   URL: {step['url']}\n"
            if 'phone' in step:
                report += f"   Phone: {step['phone']}\n"
            if 'address' in step:
                report += f"   Address: {step['address']}\n"
            report += f"   Instructions: {step['instructions']}\n"
        
        # GRA Contact Info
        report += f"\n📞 GRA CONTACT INFORMATION\n"
        report += f"{'-'*40}\n"
        report += f"Website: {self.gra_info['website']}\n"
        report += f"Property Tax Page: {self.gra_info['property_tax_url']}\n"
        report += f"Phone: {self.gra_info['phone']}\n"
        report += f"Head Office: {self.gra_info['head_office']}\n"
        report += f"\nPayment Methods: {', '.join(self.gra_info['payment_methods'])}\n"
        
        report += f"\n{'='*60}\n"
        report += f"🤝 Created by techyy1 & DARYL\n"
        report += f"{'='*60}\n"
        
        return report
    
    def save_report(self, results, filename=None):
        """
        Save report to file
        """
        if not filename:
            # Generate filename from property address
            safe_address = re.sub(r'[^a-zA-Z0-9]', '_', results['property_address'])
            filename = f"tax_report_{safe_address}_{datetime.now().strftime('%Y%m%d')}.txt"
        
        report = self.format_report(results)
        
        with open(filename, 'w') as f:
            f.write(report)
        
        print(f"\n💾 Report saved to: {filename}")
        return filename


class TaxDeadlineChecker:
    """
    Check tax deadlines and calculate potential issues
    """
    
    def __init__(self):
        self.tax_year = datetime.now().year
        self.deadlines = {
            'property_tax_filing': f'March 31, {self.tax_year}',
            'property_tax_payment': f'April 30, {self.tax_year}',
            'late_penalty': '10% per annum'
        }
    
    def check_deadlines(self):
        """
        Check upcoming tax deadlines
        """
        today = datetime.now()
        
        results = {
            'current_date': today.isoformat(),
            'deadlines': self.deadlines,
            'alerts': []
        }
        
        # Parse deadlines and check proximity
        for deadline_name, deadline_str in self.deadlines.items():
            try:
                # Simple parsing - in real implementation would use proper date parsing
                if 'March 31' in deadline_str:
                    deadline_date = datetime(today.year, 3, 31)
                    days_until = (deadline_date - today).days
                    
                    if days_until < 0:
                        results['alerts'].append({
                            'deadline': deadline_name,
                            'status': 'PAST DUE',
                            'message': f'{deadline_name} was {abs(days_until)} days ago'
                        })
                    elif days_until < 30:
                        results['alerts'].append({
                            'deadline': deadline_name,
                            'status': 'APPROACHING',
                            'message': f'{deadline_name} is in {days_until} days'
                        })
            except:
                pass
        
        return results
    
    def calculate_penalty(self, unpaid_amount, days_late):
        """
        Calculate penalty for late payment
        """
        annual_rate = 0.10  # 10% per annum
        daily_rate = annual_rate / 365
        penalty = unpaid_amount * daily_rate * days_late
        return round(penalty, 2)


# For testing
if __name__ == "__main__":
    # Test the tax checker
    checker = TaxChecker()
    
    # Test with a sample property
    results = checker.check_property_tax(
        property_address="Lot 10 Malgre Tout, West Bank Demerara",
        owner_name="Ray"
    )
    
    # Print report
    print(checker.format_report(results))
    
    # Save report to file
    checker.save_report(results)
    
    # Test deadline checker
    deadline_checker = TaxDeadlineChecker()
    deadline_results = deadline_checker.check_deadlines()
    
    print(f"\n⏰ TAX DEADLINE CHECK")
    print("=" * 60)
    for alert in deadline_results['alerts']:
        print(f"• {alert['message']}")
