#!/usr/bin/env python3
"""
Unified Menu System for Guyana People Search
Created by techyy1 & DARYL
Bridges all modules into one easy-to-use interface
"""

import os
import sys
import time
from datetime import datetime

# Import all modules
try:
    from enhanced_main import GuyanaEnhancedSearch
    ENHANCED_AVAILABLE = True
except ImportError:
    ENHANCED_AVAILABLE = False
    print("⚠️ Enhanced main module not available")

try:
    from court_search import CourtSearch
    COURT_AVAILABLE = True
except ImportError:
    COURT_AVAILABLE = False

try:
    from collateral_search import CollateralSearch
    COLLATERAL_AVAILABLE = True
except ImportError:
    COLLATERAL_AVAILABLE = False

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

try:
    from property_tracker import PropertyTracker
    PROPERTY_AVAILABLE = True
except ImportError:
    PROPERTY_AVAILABLE = False

try:
    from stolen_property_tracker import StolenPropertyTracker
    STOLEN_AVAILABLE = True
except ImportError:
    STOLEN_AVAILABLE = False

try:
    from voter_search import VoterSearch
    VOTER_AVAILABLE = True
except ImportError:
    VOTER_AVAILABLE = False

try:
    from username_search import UsernameSearch
    USERNAME_AVAILABLE = True
except ImportError:
    USERNAME_AVAILABLE = False

try:
    from social_search import SocialSearch
    SOCIAL_AVAILABLE = True
except ImportError:
    SOCIAL_AVAILABLE = False

try:
    from telecom_search import TelecomSearch
    TELECOM_AVAILABLE = True
except ImportError:
    TELECOM_AVAILABLE = False
    print("⚠️ Telecom Search module not available")


class Colors:
    """ANSI color codes for beautiful terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    PURPLE = '\033[95m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'


def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name == 'posix' else 'cls')


def print_banner():
    """Print beautiful banner"""
    banner = f"""
{Colors.CYAN}╔══════════════════════════════════════════════════════════════╗
{Colors.GREEN}║                                                              ║
{Colors.YELLOW}║   ██████  ██    ██ ██    ██  █████  ███    ██  █████       ║
{Colors.YELLOW}║  ██       ██    ██ ██    ██ ██   ██ ████   ██ ██   ██      ║
{Colors.YELLOW}║  ██   ███ ██    ██ ██    ██ ███████ ██ ██  ██ ███████      ║
{Colors.YELLOW}║  ██    ██ ██    ██ ██    ██ ██   ██ ██  ██ ██ ██   ██      ║
{Colors.YELLOW}║   ██████   ██████   ██████  ██   ██ ██   ████ ██   ██      ║
{Colors.GREEN}║                                                              ║
{Colors.BLUE}║   ██████  ███████  ██████  ██████  ██      ███████           ║
{Colors.BLUE}║  ██   ██   ██     ██      ██   ██ ██      ██                ║
{Colors.BLUE}║  ██████    ██     ██      ██████  ██      █████             ║
{Colors.BLUE}║  ██   ██   ██     ██      ██      ██      ██                ║
{Colors.BLUE}║  ██   ██   ██      ██████ ██      ███████ ███████           ║
{Colors.GREEN}║                                                              ║
{Colors.CYAN}║                    PEOPLE SEARCH                            ║
{Colors.GREEN}║                    INVESTIGATION TOOL                       ║
{Colors.GREEN}║                                                              ║
{Colors.PURPLE}║              Created by techyy1 & DARYL                    ║
{Colors.GREEN}║                                                              ║
{Colors.RED}╚══════════════════════════════════════════════════════════════╝{Colors.END}
"""
    print(banner)


def print_menu():
    """Display main menu"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}═══════════════════════════════════════════════════════════════{Colors.END}")
    print(f"{Colors.BOLD}{Colors.GREEN}                    MAIN MENU - SELECT SEARCH TYPE{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}═══════════════════════════════════════════════════════════════{Colors.END}")
    
    print(f"\n{Colors.CYAN}1.{Colors.END} 👤 Person Search")
    print(f"   Find usernames, social media, news mentions")
    
    print(f"\n{Colors.CYAN}2.{Colors.END} 🏠 Property Search")
    print(f"   Check deeds, tax records, gazette notices")
    
    print(f"\n{Colors.CYAN}3.{Colors.END} 🔐 Collateral Registry")
    print(f"   See if property was used as loan collateral")
    
    print(f"\n{Colors.CYAN}4.{Colors.END} ⚖️ Court Records")
    print(f"   Search E-Litigation Portal for cases")
    
    print(f"\n{Colors.CYAN}5.{Colors.END} 📱 Telecom Search")
    print(f"   Look up phone numbers, identify providers")
    
    print(f"\n{Colors.CYAN}6.{Colors.END} 🗳️ Voter Registration")
    print(f"   Verify GECOM registration status")
    
    print(f"\n{Colors.CYAN}7.{Colors.END} 📰 News Search")
    print(f"   Search Guyana news sources")
    
    print(f"\n{Colors.CYAN}8.{Colors.END} 🔍 Stolen Property Tracker")
    print(f"   Track stolen items across all databases")
    
    print(f"\n{Colors.CYAN}9.{Colors.END} 📊 Module Status")
    print(f"   Check which modules are available")
    
    print(f"\n{Colors.CYAN}10.{Colors.END} 🚪 Exit")
    
    print(f"\n{Colors.BOLD}{Colors.BLUE}═══════════════════════════════════════════════════════════════{Colors.END}")


def check_module_status():
    """Display which modules are available"""
    clear_screen()
    print_banner()
    print(f"\n{Colors.BOLD}{Colors.BLUE}📊 MODULE STATUS REPORT{Colors.END}")
    print(f"{Colors.BLUE}═══════════════════════════════════════════════════════════════{Colors.END}\n")
    
    modules = [
        ("Enhanced Main", ENHANCED_AVAILABLE),
        ("Court Search", COURT_AVAILABLE),
        ("Collateral Search", COLLATERAL_AVAILABLE),
        ("Tax Checker", TAX_AVAILABLE),
        ("Gazette Monitor", GAZETTE_AVAILABLE),
        ("News Search", NEWS_AVAILABLE),
        ("Property Tracker", PROPERTY_AVAILABLE),
        ("Stolen Property Tracker", STOLEN_AVAILABLE),
        ("Voter Search", VOTER_AVAILABLE),
        ("Username Search", USERNAME_AVAILABLE),
        ("Social Search", SOCIAL_AVAILABLE),
        ("Telecom Search", TELECOM_AVAILABLE),
    ]
    
    for name, available in modules:
        status = f"{Colors.GREEN}✅ Available{Colors.END}" if available else f"{Colors.RED}❌ Not Available{Colors.END}"
        print(f"  {name:<25} {status}")
    
    print(f"\n{Colors.BLUE}═══════════════════════════════════════════════════════════════{Colors.END}")
    input(f"\n{Colors.GREEN}Press Enter to return to menu...{Colors.END}")


def person_search_menu():
    """Handle person search"""
    clear_screen()
    print_banner()
    print(f"\n{Colors.BOLD}{Colors.CYAN}👤 PERSON SEARCH{Colors.END}")
    print(f"{Colors.CYAN}═══════════════════════════════════════════════════════════════{Colors.END}\n")
    
    name = input(f"{Colors.YELLOW}Enter person's name: {Colors.END}").strip()
    
    if not name:
        print(f"\n{Colors.RED}No name entered. Returning to menu.{Colors.END}")
        time.sleep(2)
        return
    
    print(f"\n{Colors.GREEN}Searching for: {name}{Colors.END}")
    print(f"{Colors.CYAN}This may take a moment...{Colors.END}\n")
    
    if ENHANCED_AVAILABLE:
        searcher = GuyanaEnhancedSearch()
        results = searcher.search_person(name)
        searcher.print_person_results(results)
        searcher.save_results(results)
    else:
        # Fallback to individual modules
        print(f"{Colors.YELLOW}Enhanced module not available. Using individual modules...{Colors.END}")
        
        if USERNAME_AVAILABLE:
            username_search = UsernameSearch()
            variations = username_search.generate_variations(name)
            print(f"\n{Colors.CYAN}Username variations:{Colors.END}")
            for i, var in enumerate(variations[:10], 1):
                print(f"  {i}. {var}")
        
        if SOCIAL_AVAILABLE:
            social_search = SocialSearch()
            results = social_search.search(name)
            print(f"\n{Colors.CYAN}Social media search:{Colors.END}")
            for platform in results:
                print(f"  • {platform['platform']}: {platform['url']}")
    
    input(f"\n{Colors.GREEN}Press Enter to return to menu...{Colors.END}")


def property_search_menu():
    """Handle property search"""
    clear_screen()
    print_banner()
    print(f"\n{Colors.BOLD}{Colors.CYAN}🏠 PROPERTY SEARCH{Colors.END}")
    print(f"{Colors.CYAN}═══════════════════════════════════════════════════════════════{Colors.END}\n")
    
    address = input(f"{Colors.YELLOW}Enter property address: {Colors.END}").strip()
    owner = input(f"{Colors.YELLOW}Enter owner name (optional): {Colors.END}").strip()
    
    if not address:
        print(f"\n{Colors.RED}No address entered. Returning to menu.{Colors.END}")
        time.sleep(2)
        return
    
    print(f"\n{Colors.GREEN}Searching property: {address}{Colors.END}")
    
    if ENHANCED_AVAILABLE:
        searcher = GuyanaEnhancedSearch()
        results = searcher.search_property(address, owner if owner else None)
        searcher.save_results(results)
    else:
        print(f"{Colors.YELLOW}Enhanced module not available. Using individual modules...{Colors.END}")
        
        if PROPERTY_AVAILABLE:
            property_tracker = PropertyTracker()
            results = property_tracker.search_property(address, owner if owner else None)
            property_tracker.print_report(results)
        
        if TAX_AVAILABLE:
            tax_checker = TaxChecker()
            results = tax_checker.check_property_tax(address, owner if owner else None)
            print(tax_checker.format_report(results))
    
    input(f"\n{Colors.GREEN}Press Enter to return to menu...{Colors.END}")


def collateral_search_menu():
    """Handle collateral registry search"""
    clear_screen()
    print_banner()
    print(f"\n{Colors.BOLD}{Colors.CYAN}🔐 COLLATERAL REGISTRY SEARCH{Colors.END}")
    print(f"{Colors.CYAN}═══════════════════════════════════════════════════════════════{Colors.END}\n")
    
    if not COLLATERAL_AVAILABLE:
        print(f"{Colors.RED}Collateral Search module not available.{Colors.END}")
        input(f"\n{Colors.GREEN}Press Enter to return to menu...{Colors.END}")
        return
    
    print(f"{Colors.YELLOW}Search by:{Colors.END}")
    print(f"  1. Debtor name (person giving collateral)")
    print(f"  2. Collateral description (property/vehicle)")
    print(f"  3. Secured party (lender)")
    
    choice = input(f"\n{Colors.GREEN}Select [1-3]: {Colors.END}").strip()
    
    collateral = CollateralSearch()
    
    if choice == '1':
        name = input(f"{Colors.YELLOW}Enter debtor name: {Colors.END}").strip()
        results = collateral.search_by_debtor(name)
        print(collateral.format_results(results))
        collateral.save_results(results)
    
    elif choice == '2':
        desc = input(f"{Colors.YELLOW}Enter collateral description: {Colors.END}").strip()
        owner = input(f"{Colors.YELLOW}Enter owner name (optional): {Colors.END}").strip()
        results = collateral.search_by_collateral(desc, owner if owner else None)
        print(collateral.format_results(results))
        collateral.save_results(results)
    
    elif choice == '3':
        lender = input(f"{Colors.YELLOW}Enter lender name: {Colors.END}").strip()
        results = collateral.search_by_secured_party(lender)
        print(collateral.format_results(results))
        collateral.save_results(results)
    
    else:
        print(f"{Colors.RED}Invalid choice.{Colors.END}")
    
    input(f"\n{Colors.GREEN}Press Enter to return to menu...{Colors.END}")


def telecom_search_menu():
    """Handle telecom provider search"""
    clear_screen()
    print_banner()
    print(f"\n{Colors.BOLD}{Colors.CYAN}📱 TELECOM PROVIDER SEARCH{Colors.END}")
    print(f"{Colors.CYAN}═══════════════════════════════════════════════════════════════{Colors.END}\n")
    
    if not TELECOM_AVAILABLE:
        print(f"{Colors.RED}Telecom Search module not available.{Colors.END}")
        input(f"\n{Colors.GREEN}Press Enter to return to menu...{Colors.END}")
        return
    
    print(f"{Colors.YELLOW}Search by:{Colors.END}")
    print(f"  1. Phone number (identify provider)")
    print(f"  2. Person name (public information)")
    
    choice = input(f"\n{Colors.GREEN}Select [1-2]: {Colors.END}").strip()
    
    telecom = TelecomSearch()
    
    if choice == '1':
        number = input(f"{Colors.YELLOW}Enter phone number: {Colors.END}").strip()
        results = telecom.search_by_number(number)
        print(telecom.format_results(results))
        telecom.save_results(results)
    
    elif choice == '2':
        name = input(f"{Colors.YELLOW}Enter person name: {Colors.END}").strip()
        results = telecom.search_by_name(name)
        print(telecom.format_results(results))
        telecom.save_results(results)
    
    else:
        print(f"{Colors.RED}Invalid choice.{Colors.END}")
    
    input(f"\n{Colors.GREEN}Press Enter to return to menu...{Colors.END}")


def stolen_property_menu():
    """Handle stolen property tracking"""
    clear_screen()
    print_banner()
    print(f"\n{Colors.BOLD}{Colors.CYAN}🔍 STOLEN PROPERTY TRACKER{Colors.END}")
    print(f"{Colors.CYAN}═══════════════════════════════════════════════════════════════{Colors.END}\n")
    
    if not STOLEN_AVAILABLE:
        print(f"{Colors.RED}Stolen Property Tracker module not available.{Colors.END}")
        input(f"\n{Colors.GREEN}Press Enter to return to menu...{Colors.END}")
        return
    
    print(f"{Colors.YELLOW}Enter details of stolen property:{Colors.END}\n")
    
    description = input(f"  Description: {Colors.CYAN}{Colors.END}").strip()
    owner = input(f"  Owner name (optional): {Colors.CYAN}{Colors.END}").strip()
    date_stolen = input(f"  Date stolen (YYYY-MM-DD, optional): {Colors.CYAN}{Colors.END}").strip()
    
    if not description:
        print(f"\n{Colors.RED}No description entered. Returning to menu.{Colors.END}")
        time.sleep(2)
        return
    
    tracker = StolenPropertyTracker()
    results = tracker.track_property(
        description,
        owner if owner else None,
        date_stolen if date_stolen else None
    )
    
    print(tracker.generate_report(results))
    tracker.save_report(results)
    
    input(f"\n{Colors.GREEN}Press Enter to return to menu...{Colors.END}")


def main():
    """Main menu loop"""
    while True:
        clear_screen()
        print_banner()
        print_menu()
        
        try:
            choice = input(f"\n{Colors.GREEN}Enter your choice [1-10]: {Colors.END}").strip()
            
            if choice == '1':
                person_search_menu()
            elif choice == '2':
                property_search_menu()
            elif choice == '3':
                collateral_search_menu()
            elif choice == '4':
                print(f"\n{Colors.YELLOW}Court Records module - Coming soon{Colors.END}")
                input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.END}")
            elif choice == '5':
                telecom_search_menu()
            elif choice == '6':
                print(f"\n{Colors.YELLOW}Voter Registration module - Coming soon{Colors.END}")
                input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.END}")
            elif choice == '7':
                print(f"\n{Colors.YELLOW}News Search module - Coming soon{Colors.END}")
                input(f"\n{Colors.GREEN}Press Enter to continue...{Colors.END}")
            elif choice == '8':
                stolen_property_menu()
            elif choice == '9':
                check_module_status()
            elif choice == '10':
                print(f"\n{Colors.PURPLE}Thank you for using Guyana People Search!{Colors.END}")
                print(f"{Colors.PURPLE}Created by techyy1 & DARYL{Colors.END}")
                print(f"{Colors.PURPLE}Exiting...{Colors.END}")
                sys.exit(0)
            else:
                print(f"{Colors.RED}Invalid choice. Please enter 1-10.{Colors.END}")
                time.sleep(2)
                
        except KeyboardInterrupt:
            print(f"\n\n{Colors.YELLOW}Exiting...{Colors.END}")
            sys.exit(0)


if __name__ == "__main__":
    main()
