#!/usr/bin/env python3
"""
Social Media Search Module for Guyana People Search
Created by techyy1 & DARYL
"""

import re
import json
from datetime import datetime

class SocialSearch:
    """
    Search for social media profiles by name
    """
    
    def __init__(self):
        self.platforms = [
            {"name": "Facebook", "url_pattern": "https://facebook.com/search/top?q={}"},
            {"name": "Twitter", "url_pattern": "https://twitter.com/search?q={}"},
            {"name": "Instagram", "url_pattern": "https://instagram.com/web/search/topsearch/?query={}"},
            {"name": "LinkedIn", "url_pattern": "https://linkedin.com/search/results/all/?keywords={}"},
        ]
    
    def search(self, name):
        """
        Generate search URLs for social media platforms
        """
        results = []
        
        # Format name for URL (replace spaces with +)
        formatted_name = name.strip().replace(' ', '+')
        
        for platform in self.platforms:
            search_url = platform['url_pattern'].format(formatted_name)
            results.append({
                'platform': platform['name'],
                'url': search_url,
                'query': name
            })
        
        return results
    
    def format_results(self, results):
        """
        Format results for display
        """
        if not results:
            return "No social media searches performed."
        
        output = "\n🌐 SOCIAL MEDIA SEARCH LINKS\n"
        output += "=" * 50 + "\n\n"
        
        for result in results:
            output += f"• {result['platform']}: {result['url']}\n"
        
        return output

# For testing
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        searcher = SocialSearch()
        results = searcher.search(sys.argv[1])
        print(searcher.format_results(results))
    else:
        print("Usage: python social_search.py 'Person Name'")
