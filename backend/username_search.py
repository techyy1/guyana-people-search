#!/usr/bin/env python3
"""
Username Search Module for Guyana People Search
Created by techyy1 & DARYL
Generates username variations and searches platforms
"""

import re
import json
from datetime import datetime

class UsernameSearch:
    """
    Generate username variations from a person's name
    and search for them across platforms
    """
    
    def __init__(self):
        self.platforms = [
            {"name": "Facebook", "url": "https://facebook.com/{}"},
            {"name": "Twitter", "url": "https://twitter.com/{}"},
            {"name": "Instagram", "url": "https://instagram.com/{}"},
            {"name": "LinkedIn", "url": "https://linkedin.com/in/{}"},
            {"name": "GitHub", "url": "https://github.com/{}"},
            {"name": "YouTube", "url": "https://youtube.com/@{}"},
            {"name": "TikTok", "url": "https://tiktok.com/@{}"},
            {"name": "Snapchat", "url": "https://snapchat.com/add/{}"},
            {"name": "Reddit", "url": "https://reddit.com/user/{}"},
            {"name": "Pinterest", "url": "https://pinterest.com/{}"}
        ]
        
    def generate_variations(self, name):
        """
        Generate common username variations from a full name
        """
        # Clean the name
        name = name.lower().strip()
        
        # Remove special characters and extra spaces
        name = re.sub(r'[^\w\s]', '', name)
        parts = name.split()
        
        variations = []
        
        if len(parts) >= 2:
            first = parts[0]
            last = parts[-1]
            middle = parts[1] if len(parts) > 2 else ''
            
            # Common patterns
            variations.extend([
                f"{first}{last}",           # johnsmith
                f"{first}.{last}",          # john.smith
                f"{first}_{last}",           # john_smith
                f"{first}-{last}",           # john-smith
                f"{first}{last[0]}",         # johns
                f"{first[0]}{last}",         # jsmith
                f"{first[0]}.{last}",        # j.smith
                f"{first[0]}_{last}",        # j_smith
                f"{last}{first}",            # smithjohn
                f"{last}.{first}",           # smith.john
                f"{last}_{first}",           # smith_john
                f"{first}{last}1",           # johnsmith1
                f"{first}{last}123",         # johnsmith123
                f"_{first}{last}",           # _johnsmith
                f"{first}{last}_",           # johnsmith_
            ])
            
            # With middle initial
            if middle:
                variations.extend([
                    f"{first}{middle[0]}{last}",    # jmsmith
                    f"{first}.{middle[0]}.{last}",  # j.m.smith
                    f"{first}_{middle[0]}_{last}",  # j_m_smith
                ])
            
            # Just first name
            variations.append(first)                 # john
            
            # Just last name
            variations.append(last)                  # smith
            
            # With birth year (if we had it, but generate anyway)
            variations.append(f"{first}{last}74")    # johnsmith74
            variations.append(f"{first}{last}1974")  # johnsmith1974
            
        elif len(parts) == 1:
            # Single name
            variations.extend([
                parts[0],
                f"_{parts[0]}",
                f"{parts[0]}_",
                f"{parts[0]}1",
                f"{parts[0]}123",
            ])
        
        # Remove duplicates and sort
        variations = list(dict.fromkeys(variations))
        variations.sort()
        
        return variations
    
    def search_platforms(self, username):
        """
        Check if username exists on various platforms
        Note: This is a placeholder - actual checking would require API calls
        """
        results = []
        
        for platform in self.platforms:
            profile_url = platform['url'].format(username)
            results.append({
                'platform': platform['name'],
                'username': username,
                'url': profile_url,
                'status': 'potential_match'  # Would need actual checking
            })
        
        return results
    
    def format_results(self, results):
        """
        Format platform search results for display
        """
        if not results:
            return "No username searches performed."
        
        output = "\n🌐 PLATFORM SEARCH RESULTS\n"
        output += "=" * 50 + "\n\n"
        
        for result in results:
            output += f"• {result['platform']}: {result['url']}\n"
        
        return output

# For testing
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        searcher = UsernameSearch()
        variations = searcher.generate_variations(sys.argv[1])
        print(f"\n👤 Username variations for: {sys.argv[1]}")
        print("=" * 50)
        for i, var in enumerate(variations[:20], 1):
            print(f"{i:2d}. {var}")
    else:
        print("Usage: python username_search.py 'Full Name'")
