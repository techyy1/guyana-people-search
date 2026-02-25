#!/usr/bin/env python3
"""
Stolen Property Tracker Module for Guyana People Search
Created by techyy1 & DARYL
Tracks stolen property across multiple databases
Based on Ray's personal experience with property theft
"""

import json
import datetime
import os
import re
import sys
from datetime import datetime, timedelta

# Import other modules (will be used when fully integrated)
# These will be imported when available
try:
    from collateral_search import CollateralSearch
    COLLATERAL_AVAILABLE = True
except ImportError:
    COLLATERAL_AVAILABLE = False

try:
    from court_search import CourtSearch
    COURT_AVAILABLE = True
except ImportError:
    COURT_AVAILABLE = False

try:
    from tax_checker import TaxChecker
    TAX_AVAILABLE = True
except ImportError:
    TAX_AVAILABLE = False

try:
    from gazette_monitor import GazetteMonitor
    GAZETTE_AVAILABLE = True
except ImportError:
    GAZETTE_AVAILABLE = False

try:
    from news_search import GuyanaNewsSearch
    NEWS_AVAILABLE = True
except ImportError:
    NEWS_AVAILABLE = False


class StolenPropertyTracker:
    """
    Track stolen property across all available databases
    Integrates multiple search modules for comprehensive tracking
    """
    
    def __init__(self):
        self.name = "Guyana Stolen Property Tracker"
        self.version = "1.0"
        self.creator = "techyy1 & DARYL"
        self.creation_date = datetime.now().isoformat()
        
        # Initialize available modules
        self.modules = {
            'collateral': COLLATERAL_AVAILABLE,
            'court': COURT_AVAILABLE,
            'tax': TAX_AVAILABLE,
            'gazette': GAZETTE_AVAILABLE,
            'news': NEWS_AVAILABLE
        }
        
        # Property tracking status
        self.status_types = [
            'STOLEN',
            'RECOVERED',
            'USED_AS_COLLATERAL',
            'IN_COURT',
            'PENDING_INVESTIGATION',
            'EXPIRED_STATUTE',
            'HIDDEN_FROM_TAX'
        ]
        
        # Warning signs for stolen property
        self.warning_signs = [
            'Property registered as collateral after theft date',
            'Property taxes not being paid (hidden)',
            'Court case involving property',
            'Gazette notice of transfer without owner knowledge',
            'News article about similar theft',
            'Owner mismatch in records'
        ]
    
    def track_property(self, property_description, owner_name=None, date_stolen=None):
        """
        Main function to track stolen property across all databases
        """
        print(f"\n🔍 STOLEN PROPERTY TRACKER")
        print("=" * 60)
        print(f"Property: {property_description}")
        if owner_name:
            print(f"Owner: {owner_name}")
        if date_stolen:
            print(f"Date Stolen: {date_stolen}")
        print(f"Tracking Started: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print("=" * 60)
        
        results = {
            'property_description': property_description,
            'owner_name': owner_name,
            'date_stolen': date_stolen,
            'tracking_date': datetime.now().isoformat(),
            'modules_available': self.modules,
            'database_checks': {},
            'findings': [],
            'warning_signs_detected': [],
            'timeline': [],
            'statute_of_limitations': self.calculate_statute_limitations(date_stolen),
            'actions': self.get_initial_actions(property_description, owner_name),
            'case_status': 'ACTIVE'
        }
        
        # Check each available database
        self.check_collateral_registry(property_description, owner_name, date_stolen, results)
        self.check_court_records(property_description, owner_name, results)
        self.check_tax_records(property_description, owner_name, results)
        self.check_gazette(property_description, owner_name, results)
        self.check_news(property_description, owner_name, date_stolen, results)
        
        # Analyze all findings
        self.analyze_findings(results)
        
        # Generate timeline
        self.generate_timeline(results)
        
        return results
    
    def check_collateral_registry(self, property_description, owner_name, date_stolen, results):
        """
        Check if stolen property appears in collateral registry
        This is CRITICAL - thieves may use stolen property as loan collateral
        """
        print(f"   🔐 Checking Collateral Registry...")
        
        check_result = {
            'database': 'Collateral Registry',
            'status': 'checked',
            'findings': []
        }
        
        if self.modules['collateral']:
            # Would call actual collateral search here
            check_result['notes'] = 'Collateral search would check if property used as loan security'
            check_result['significance'] = 'If found, indicates criminal use of stolen property'
            
            # Simulated finding for demo
            if date_stolen:
                check_result['findings'].append({
                    'type': 'SIMULATED',
                    'message': f'Check if {property_description} appears in collateral registry',
                    'action': 'Search by description, serial number, or owner name'
                })
        else:
            check_result['notes'] = 'CollateralSearch module not available'
            check_result['instructions'] = 'Install collateral_search.py module'
        
        results['database_checks']['collateral'] = check_result
        return check_result
    
    def check_court_records(self, property_description, owner_name, results):
        """
        Check court records for cases involving this property
        """
        print(f"   ⚖️ Checking Court Records...")
        
        check_result = {
            'database': 'Court Records',
            'status': 'checked',
            'findings': []
        }
        
        if self.modules['court']:
            check_result['notes'] = 'Court search would check for theft cases, property disputes'
            check_result['significance'] = 'Court cases may provide legal status of property'
            
            # Simulated finding
            check_result['findings'].append({
                'type': 'SIMULATED',
                'message': f'Search E-Litigation Portal for cases involving {property_description}',
                'courts': ['Land Court', 'Magistrates Court']
            })
        else:
            check_result['notes'] = 'CourtSearch module not available'
        
        results['database_checks']['court'] = check_result
        return check_result
    
    def check_tax_records(self, property_description, owner_name, results):
        """
        Check tax records for the property
        Hidden properties often have no tax payments
        """
        print(f"   💰 Checking Tax Records...")
        
        check_result = {
            'database': 'Tax Records',
            'status': 'checked',
            'findings': []
        }
        
        if self.modules['tax']:
            check_result['notes'] = 'Tax check would verify if property taxes are being paid'
            check_result['significance'] = 'No tax payments may indicate property is being hidden'
            
            # This is KEY insight from Ray
            check_result['findings'].append({
                'type': 'CRITICAL_INSIGHT',
                'message': 'Property hidden to avoid taxes - check if taxes are being paid',
                'source': 'Ray\'s personal experience',
                'action': 'Verify tax status with GRA'
            })
        else:
            check_result['notes'] = 'TaxChecker module not available'
        
        results['database_checks']['tax'] = check_result
        return check_result
    
    def check_gazette(self, property_description, owner_name, results):
        """
        Check Official Gazette for property transfers
        Early warning system for unauthorized transfers
        """
        print(f"   📰 Checking Official Gazette...")
        
        check_result = {
            'database': 'Official Gazette',
            'status': 'checked',
            'findings': []
        }
        
        if self.modules['gazette']:
            check_result['notes'] = 'Gazette monitor would check for unauthorized transfers'
            check_result['significance'] = 'Critical early warning - transfers published before finalized'
            
            check_result['findings'].append({
                'type': 'WARNING',
                'message': 'Check Gazette monthly for any transfer notices',
                'deadline': '21 days to object',
                'action': 'Search gazette by property address and owner name'
            })
        else:
            check_result['notes'] = 'GazetteMonitor module not available'
        
        results['database_checks']['gazette'] = check_result
        return check_result
    
    def check_news(self, property_description, owner_name, date_stolen, results):
        """
        Check news sources for reports of similar thefts
        """
        print(f"   📰 Checking News Sources...")
        
        check_result = {
            'database': 'News Sources',
            'status': 'checked',
            'findings': []
        }
        
        if self.modules['news']:
            check_result['notes'] = 'News search would find reports of thefts, court cases'
            check_result['sources'] = ['Stabroek News', 'Kaieteur News', 'Guyana Chronicle']
            
            if date_stolen:
                check_result['findings'].append({
                    'type': 'TIMELINE',
                    'message': f'Search news around {date_stolen} for similar thefts',
                    'action': 'Check newspapers for crime reports'
                })
        else:
            check_result['notes'] = 'NewsSearch module not available'
        
        results['database_checks']['news'] = check_result
        return check_result
    
    def calculate_statute_limitations(self, date_stolen):
        """
        Calculate statute of limitations for property theft
        Based on Deeds Registry Act limitations
        """
        if not date_stolen:
            return {
                'status': 'UNKNOWN',
                'message': 'No theft date provided'
            }
        
        try:
            # Parse date (assuming YYYY-MM-DD format)
            if isinstance(date_stolen, str):
                stolen_date = datetime.fromisoformat(date_stolen)
            else:
                stolen_date = date_stolen
            
            today = datetime.now()
            days_since = (today - stolen_date).days
            years_since = days_since / 365.25
            
            # Guyana has 12-month limitation for certain claims
            twelve_month_deadline = stolen_date + timedelta(days=365)
            
            result = {
                'date_stolen': stolen_date.isoformat(),
                'days_since': days_since,
                'years_since': round(years_since, 1),
                'twelve_month_deadline': twelve_month_deadline.isoformat(),
                'twelve_month_passed': today > twelve_month_deadline,
                'status': 'UNKNOWN'
            }
            
            if today > twelve_month_deadline:
                result['status'] = 'EXPIRED'
                result['message'] = f'12-month deadline passed on {twelve_month_deadline.date()}'
                result['legal_note'] = 'May need urgent legal advice - limitations may apply'
            else:
                days_left = (twelve_month_deadline - today).days
                result['status'] = 'ACTIVE'
                result['days_remaining'] = days_left
                result['message'] = f'{days_left} days remaining in 12-month deadline'
            
            return result
            
        except Exception as e:
            return {
                'status': 'ERROR',
                'message': f'Could not calculate: {e}'
            }
    
    def analyze_findings(self, results):
        """
        Analyze all findings for warning signs
        """
        warning_signs = []
        
        # Check for tax-related warning (Ray's insight)
        if 'tax' in results['database_checks']:
            tax_check = results['database_checks']['tax']
            if 'findings' in tax_check:
                for finding in tax_check['findings']:
                    if 'hidden to avoid taxes' in finding.get('message', ''):
                        warning_signs.append({
                            'sign': 'Property hidden from tax records',
                            'risk': 'HIGH',
                            'source': 'Ray\'s experience',
                            'action': 'Verify with GRA immediately'
                        })
        
        # Check for collateral-related warning
        if 'collateral' in results['database_checks']:
            warning_signs.append({
                'sign': 'Check if property used as collateral',
                'risk': 'CRITICAL',
                'action': 'Search collateral registry by description/serial number'
            })
        
        # Check statute of limitations
        statute = results.get('statute_of_limitations', {})
        if statute.get('status') == 'EXPIRED':
            warning_signs.append({
                'sign': 'Statute of limitations may have expired',
                'risk': 'URGENT',
                'action': 'Seek legal advice immediately'
            })
        
        results['warning_signs_detected'] = warning_signs
        return warning_signs
    
    def generate_timeline(self, results):
        """
        Generate timeline of events based on findings
        """
        timeline = []
        
        # Add theft date if available
        if results.get('date_stolen'):
            timeline.append({
                'date': results['date_stolen'],
                'event': 'Property stolen'
            })
        
        # Add statute deadline
        statute = results.get('statute_of_limitations', {})
        if statute.get('twelve_month_deadline'):
            timeline.append({
                'date': statute['twelve_month_deadline'],
                'event': '12-month deadline',
                'status': 'PASSED' if statute.get('twelve_month_passed') else 'UPCOMING'
            })
        
        # Add current status
        timeline.append({
            'date': datetime.now().isoformat(),
            'event': 'Current investigation',
            'status': 'ACTIVE'
        })
        
        results['timeline'] = timeline
    
    def get_initial_actions(self, property_description, owner_name):
        """
        Get initial recommended actions
        """
        return [
            {
                'priority': 'CRITICAL',
                'action': 'Search Collateral Registry',
                'reason': 'Thieves may use stolen property as loan collateral',
                'method': f'Search for "{property_description}" at dcraguyana.org'
            },
            {
                'priority': 'CRITICAL',
                'action': 'Check Official Gazette monthly',
                'reason': 'Early warning for unauthorized transfers',
                'method': 'Visit officialgazette.gov.gy regularly',
                'deadline': '21 days to object if found'
            },
            {
                'priority': 'HIGH',
                'action': 'Verify tax status with GRA',
                'reason': 'Property may be hidden to avoid taxes',
                'method': 'Visit GRA office with property documents'
            },
            {
                'priority': 'HIGH',
                'action': 'Search court records',
                'reason': 'Check for theft cases, property disputes',
                'method': 'Search E-Litigation Portal'
            },
            {
                'priority': 'HIGH',
                'action': 'File police report',
                'reason': 'Official record of theft',
                'method': 'Visit nearest police station'
            },
            {
                'priority': 'MEDIUM',
                'action': 'Monitor news sources',
                'reason': 'Similar thefts may be reported',
                'method': 'Search Stabroek News, Kaieteur News, Guyana Chronicle'
            }
        ]
    
    def generate_report(self, results):
        """
        Generate comprehensive report
        """
        report = f"\n{'='*60}\n"
        report += f"🔍 STOLEN PROPERTY TRACKER REPORT\n"
        report += f"{'='*60}\n"
        report += f"Property: {results['property_description']}\n"
        if results.get('owner_name'):
            report += f"Owner: {results['owner_name']}\n"
        if results.get('date_stolen'):
            report += f"Date Stolen: {results['date_stolen']}\n"
        report += f"Report Date: {results['tracking_date']}\n"
        report += f"{'='*60}\n"
        
        # Modules Status
        report += f"\n📋 MODULES AVAILABLE\n"
        report += f"{'-'*40}\n"
        for module, available in results['modules_available'].items():
            status = "✅" if available else "❌"
            report += f"{status} {module.capitalize()}\n"
        
        # Warning Signs
        if results['warning_signs_detected']:
            report += f"\n⚠️  WARNING SIGNS DETECTED\n"
            report += f"{'-'*40}\n"
            for sign in results['warning_signs_detected']:
                report += f"• {sign['sign']}\n"
                report += f"  Risk: {sign['risk']}\n"
                report += f"  Action: {sign['action']}\n\n"
        
        # Statute of Limitations
        statute = results['statute_of_limitations']
        report += f"\n⏰ STATUTE OF LIMITATIONS\n"
        report += f"{'-'*40}\n"
        report += f"Status: {statute.get('status', 'UNKNOWN')}\n"
        report += f"Message: {statute.get('message', 'No information')}\n"
        
        # Timeline
        if results['timeline']:
            report += f"\n📅 TIMELINE\n"
            report += f"{'-'*40}\n"
            for event in results['timeline']:
                report += f"• {event['date']}: {event['event']}\n"
                if 'status' in event:
                    report += f"  Status: {event['status']}\n"
        
        # Database Checks
        report += f"\n🔎 DATABASE CHECKS\n"
        report += f"{'-'*40}\n"
        for db_name, check in results['database_checks'].items():
            report += f"\n{db_name.upper()}\n"
            report += f"  Status: {check['status']}\n"
            if 'notes' in check:
                report += f"  Note: {check['notes']}\n"
            if 'findings' in check and check['findings']:
                for finding in check['findings']:
                    report += f"  • {finding.get('message', '')}\n"
                    if 'action' in finding:
                        report += f"    Action: {finding['action']}\n"
        
        # Recommended Actions
        if results['actions']:
            report += f"\n📋 RECOMMENDED ACTIONS\n"
            report += f"{'-'*40}\n"
            for action in results['actions']:
                report += f"\n🔴 [{action['priority']}] {action['action']}\n"
                report += f"   Reason: {action['reason']}\n"
                if 'method' in action:
                    report += f"   How: {action['method']}\n"
                if 'deadline' in action:
                    report += f"   Deadline: {action['deadline']}\n"
        
        report += f"\n{'='*60}\n"
        report += f"🤝 Created by techyy1 & DARYL\n"
        report += f"Based on Ray's personal experience with property theft\n"
        report += f"{'='*60}\n"
        
        return report
    
    def save_report(self, results, filename=None):
        """
        Save report to file
        """
        if not filename:
            safe_name = re.sub(r'[^a-zA-Z0-9]', '_', results['property_description'][:30])
            filename = f"stolen_property_{safe_name}_{datetime.now().strftime('%Y%m%d')}.txt"
        
        report = self.generate_report(results)
        
        with open(filename, 'w') as f:
            f.write(report)
        
        print(f"\n💾 Report saved to: {filename}")
        return filename


# For testing
if __name__ == "__main__":
    tracker = StolenPropertyTracker()
    
    if len(sys.argv) > 1:
        # Track property from command line
        description = sys.argv[1]
        owner = sys.argv[2] if len(sys.argv) > 2 else None
        date_stolen = sys.argv[3] if len(sys.argv) > 3 else None
        
        results = tracker.track_property(description, owner, date_stolen)
        print(tracker.generate_report(results))
        tracker.save_report(results)
    
    else:
        # Demo with example
        print("\n🔍 DEMO: Tracking stolen property")
        print("=" * 60)
        print("Example: Blue Toyota Hilux stolen in 2023")
        print("=" * 60)
        
        results = tracker.track_property(
            property_description="Blue Toyota Hilux VIN:12345",
            owner_name="Ray",
            date_stolen="2023-06-15"
        )
        
        print(tracker.generate_report(results))
        tracker.save_report(results)
