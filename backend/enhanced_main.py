#!/usr/bin/env python3
"""
Enhanced Main Module for Guyana People Search
Created by techyy1 & DARYL
Integrates all search modules into one unified tool
"""

import sys
import re
import json
import datetime
from datetime import datetime

# Import all modules (with error handling)
try:
    from court_search import CourtSearch
    COURT_AVAILABLE = True
except ImportError:
    COURT_AVAILABLE = False
    print("⚠️ CourtSearch module not available")

try:
    from collateral_search import CollateralSearch
    COLLATERAL_AVAILABLE = True
except ImportError:
    COLLATERAL_AVAILABLE = False
    print("⚠️ CollateralSearch module not available")

try:
    from tax_checker import TaxChecker
    TAX_AVAILABLE = True
except ImportError:
    TAX_AVAILABLE = False
    print("⚠️ TaxChecker module not available")

try:
    from gazette_monitor import GazetteMonitor
    GAZETTE_AVAILABLE = True
except ImportError:
    GAZETTE_AVAILABLE = False
    print("⚠️ GazetteMonitor module not available")

try:
    from news_search import GuyanaNewsSearch
    NEWS_AVAILABLE = True
except ImportError:
    NEWS_AVAILABLE = False
    print("⚠️ NewsSearch module not available")

try:
    from property_tracker import PropertyTracker
    PROPERTY_AVAILABLE = True
except ImportError:
    PROPERTY_AVAILABLE = False
    print("⚠️ PropertyTracker module not available")

try:
    from stolen_property_tracker import StolenPropertyTracker
    STOLEN_AVAILABLE = True
except ImportError:
    STOLEN_AVAILABLE = False
    print("⚠️ StolenPropertyTracker module not available")

try:
    from voter_search import VoterSearch
    VOTER_AVAILABLE = True
except ImportError:
    VOTER_AVAILABLE = False
    print("⚠️ VoterSearch module not available")

try:
    from username_search import UsernameSearch
    USERNAME_AVAILABLE = True
except ImportError:
    USERNAME_AVAILABLE = False
    print("⚠️ UsernameSearch module not available")

try:
    from social_search import SocialSearch
    SOCIAL_AVAILABLE = True
except ImportError:
    SOCIAL_AVAILABLE = False
    print("⚠️ SocialSearch module not available")


class GuyanaEnhancedSearch:
    """
    Unified search interface for all Guyana People Search modules
    """
    
    def __init__(self):
        self.name = "Guyana Enhanced People Search"
        self.version = "2.0"
        self.creator = "techyy1 & DARYL"
        
        # Initialize modules
        self.modules = {}
        
        if COURT_AVAILABLE:
            self.modules['court'] = CourtSearch()
        if COLLATERAL_AVAILABLE:
            self.modules['collateral'] = CollateralSearch()
        if TAX_AVAILABLE:
            self.modules['tax'] = TaxChecker()
        if GAZETTE_AVAILABLE:
            self.modules['gazette'] = GazetteMonitor()
        if NEWS_AVAILABLE:
            self.modules['news'] = GuyanaNewsSearch()
        if PROPERTY_AVAILABLE:
            self.modules['property'] = PropertyTracker()
        if STOLEN_AVAILABLE:
            self.modules['stolen'] = StolenPropertyTracker()
        if VOTER_AVAILABLE:
            self.modules['voter'] = VoterSearch()
        if USERNAME_AVAILABLE:
            self.modules['username'] = UsernameSearch()
        if SOCIAL_AVAILABLE:
            self.modules['social'] = SocialSearch()
    
    def search_person(self, name, detailed=False):
        """
        Search for a person across all available modules
        """
        print(f"\n{'='*60}")
        print(f"🔍 GUYANA ENHANCED PEOPLE SEARCH")
        print(f"{'='*60}")
        print(f"Searching for: {name}")
        print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Modules available: {len(self.modules)}")
        print(f"{'='*60}\n")
        
        results = {
            'query': name,
            'timestamp': datetime.now().isoformat(),
            'modules_used': list(self.modules.keys()),
            'results': {}
        }
        
        # Court Records
        if 'court' in self.modules:
            print("\n⚖️ Searching Court Records...")
            try:
                court_results = self.modules['court'].search_by_name(name)
                results['results']['court'] = {
                    'status': 'completed',
                    'summary': f"Search instructions for {name}",
                    'details': court_results.get('search_instructions', [])
                }
                print(f"   ✓ Court search completed")
            except Exception as e:
                results['results']['court'] = {'status': 'error', 'message': str(e)}
                print(f"   ✗ Error: {e}")
        
        # Username Generation
        if 'username' in self.modules:
            print("\n👤 Generating username variations...")
            try:
                username_results = self.modules['username'].generate_variations(name)
                results['results']['username'] = {
                    'status': 'completed',
                    'variations': username_results[:10]  # First 10
                }
                print(f"   ✓ Generated {len(username_results)} variations")
            except Exception as e:
                results['results']['username'] = {'status': 'error', 'message': str(e)}
                print(f"   ✗ Error: {e}")
        
        # Social Media
        if 'social' in self.modules:
            print("\n🌐 Searching Social Media...")
            try:
                social_results = self.modules['social'].search(name)
                results['results']['social'] = {
                    'status': 'completed',
                    'platforms': social_results
                }
                print(f"   ✓ Social media search completed")
            except Exception as e:
                results['results']['social'] = {'status': 'error', 'message': str(e)}
                print(f"   ✗ Error: {e}")
        
        # Voter Registration
        if 'voter' in self.modules:
            print("\n🗳️ Checking Voter Registration...")
            try:
                voter_results = self.modules['voter'].verify_registration(name)
                results['results']['voter'] = {
                    'status': 'completed',
                    'summary': 'Voter registration check',
                    'statistics': voter_results.get('statistics', {})
                }
                print(f"   ✓ Voter check completed")
            except Exception as e:
                results['results']['voter'] = {'status': 'error', 'message': str(e)}
                print(f"   ✗ Error: {e}")
        
        # News Search
        if 'news' in self.modules:
            print("\n📰 Searching News Sources...")
            try:
                news_results = self.modules['news'].search_all(name)
                results['results']['news'] = {
                    'status': 'completed',
                    'sources': list(news_results.keys()) if news_results else []
                }
                print(f"   ✓ News search completed")
            except Exception as e:
                results['results']['news'] = {'status': 'error', 'message': str(e)}
                print(f"   ✗ Error: {e}")
        
        print(f"\n{'='*60}")
        print(f"✅ Search completed")
        print(f"{'='*60}")
        
        return results
    
    def search_property(self, address, owner=None):
        """
        Search for property information
        """
        print(f"\n{'='*60}")
        print(f"🏠 PROPERTY SEARCH")
        print(f"{'='*60}")
        print(f"Address: {address}")
        if owner:
            print(f"Owner: {owner}")
        print(f"{'='*60}\n")
        
        results = {
            'address': address,
            'owner': owner,
            'timestamp': datetime.now().isoformat(),
            'results': {}
        }
        
        if 'property' in self.modules:
            print("\n🏠 Searching Property Records...")
            try:
                property_results = self.modules['property'].search_property(address, owner)
                results['results']['property'] = {
                    'status': 'completed',
                    'actions': property_results.get('actions', [])
                }
                print(f"   ✓ Property search completed")
            except Exception as e:
                results['results']['property'] = {'status': 'error', 'message': str(e)}
                print(f"   ✗ Error: {e}")
        
        if 'tax' in self.modules:
            print("\n💰 Checking Tax Records...")
            try:
                tax_results = self.modules['tax'].check_property_tax(address, owner)
                results['results']['tax'] = {
                    'status': 'completed',
                    'verification_steps': tax_results.get('verification_steps', [])
                }
                print(f"   ✓ Tax check completed")
            except Exception as e:
                results['results']['tax'] = {'status': 'error', 'message': str(e)}
                print(f"   ✗ Error: {e}")
        
        if 'gazette' in self.modules:
            print("\n📰 Checking Official Gazette...")
            try:
                gazette_results = self.modules['gazette'].check_now(address, owner)
                results['results']['gazette'] = {
                    'status': 'completed',
                    'instructions': 'Manual check required'
                }
                print(f"   ✓ Gazette check completed")
            except Exception as e:
                results['results']['gazette'] = {'status': 'error', 'message': str(e)}
                print(f"   ✗ Error: {e}")
        
        return results
    
    def track_stolen_property(self, description, owner=None, date_stolen=None):
        """
        Track stolen property across all databases
        """
        print(f"\n{'='*60}")
        print(f"🔍 STOLEN PROPERTY TRACKER")
        print(f"{'='*60}")
        print(f"Property: {description}")
        if owner:
            print(f"Owner: {owner}")
        if date_stolen:
            print(f"Date Stolen: {date_stolen}")
        print(f"{'='*60}\n")
        
        results = {}
        
        if 'stolen' in self.modules:
            try:
                results = self.modules['stolen'].track_property(description, owner, date_stolen)
                print(f"\n✅ Tracking completed")
            except Exception as e:
                print(f"\n❌ Error: {e}")
                results = {'error': str(e)}
        else:
            print("\n❌ Stolen Property Tracker module not available")
            results = {'error': 'Module not available'}
        
        return results
    
    def print_person_results(self, results):
        """
        Print person search results in a readable format
        """
        print(f"\n{'='*60}")
        print(f"📊 SEARCH RESULTS FOR: {results['query']}")
        print(f"{'='*60}")
        
        if 'username' in results['results']:
            print(f"\n👤 Username Variations:")
            variations = results['results']['username'].get('variations', [])
            for i, var in enumerate(variations[:5], 1):
                print(f"  {i}. {var}")
        
        if 'social' in results['results']:
            print(f"\n🌐 Social Media:")
            platforms = results['results']['social'].get('platforms', [])
            for p in platforms[:3]:
                print(f"  • {p.get('platform', 'Unknown')}: {p.get('url', '#')}")
        
        if 'voter' in results['results']:
            print(f"\n🗳️ Voter Registration:")
            stats = results['results']['voter'].get('statistics', {})
            print(f"  • Registered voters: {stats.get('total_registered', 'Unknown')}")
        
        print(f"\n{'='*60}")
    
    def save_results(self, results, filename=None):
        """
        Save results to JSON file
        """
        if not filename:
            query = results.get('query') or results.get('address') or 'search'
            safe_name = re.sub(r'[^a-zA-Z0-9]', '_', str(query)[:30])
            filename = f"search_{safe_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        
        print(f"\n💾 Results saved to: {filename}")
        return filename


def main():
    """Main entry point"""
    
    if len(sys.argv) < 2:
        print("\n🔍 GUYANA PEOPLE SEARCH - ENHANCED EDITION")
        print("=" * 60)
        print("Created by techyy1 & DARYL")
        print("=" * 60)
        print("\nUsage:")
        print("  python enhanced_main.py person 'Name'")
        print("  python enhanced_main.py property 'Address' [owner]")
        print("  python enhanced_main.py stolen 'Description' [owner] [date]")
        print("\nExamples:")
        print("  python enhanced_main.py person 'Malia Tulloch'")
        print("  python enhanced_main.py property 'Lot 10 Malgre Tout' 'Ray'")
        print("  python enhanced_main.py stolen 'Blue Toyota' 'Ray' '2023-06-15'")
        print("=" * 60)
        return
    
    search_type = sys.argv[1].lower()
    
    searcher = GuyanaEnhancedSearch()
    
    if search_type == 'person' and len(sys.argv) > 2:
        name = sys.argv[2]
        results = searcher.search_person(name)
        searcher.print_person_results(results)
        searcher.save_results(results)
        
    elif search_type == 'property' and len(sys.argv) > 2:
        address = sys.argv[2]
        owner = sys.argv[3] if len(sys.argv) > 3 else None
        results = searcher.search_property(address, owner)
        searcher.save_results(results)
        
    elif search_type == 'stolen' and len(sys.argv) > 2:
        description = sys.argv[2]
        owner = sys.argv[3] if len(sys.argv) > 3 else None
        date_stolen = sys.argv[4] if len(sys.argv) > 4 else None
        results = searcher.track_stolen_property(description, owner, date_stolen)
        if 'error' not in results:
            if hasattr(searcher.modules['stolen'], 'generate_report'):
                print(searcher.modules['stolen'].generate_report(results))
            searcher.save_results(results)
    
    else:
        print("❌ Invalid command. Use: person, property, or stolen")


if __name__ == "__main__":
    main()
