#!/usr/bin/env python3
"""
Multi-source news search for Guyana
Integrates: Stabroek News, Kaieteur News, Guyana Chronicle
Created for guyana-people-search by techyy1 & DARYL
"""

import sys
import requests
from bs4 import BeautifulSoup
import time
import json
from datetime import datetime
import re

class GuyanaNewsSearch:
    """
    Search multiple Guyanese news sources for mentions of a person
    """
    
    def __init__(self):
        self.sources = {
            'stabroek_news': {
                'name': 'Stabroek News',
                'url': 'https://www.stabroeknews.com',
                'search_url': 'https://www.stabroeknews.com/?s={}',
                'active': True,
                'note': 'Ceasing print March 2026, website may continue',
                'founded': 1986
            },
            'kaieteur_news': {
                'name': 'Kaieteur News',
                'url': 'https://www.kaieteurnewsonline.com',
                'search_url': 'https://www.kaieteurnewsonline.com/?s={}',
                'active': True,
                'note': 'Active, investigative, often controversial',
                'founded': '1990s?'
            },
            'guyana_chronicle': {
                'name': 'Guyana Chronicle',
                'url': 'https://guyanachronicle.com',
                'search_url': 'https://guyanachronicle.com/?s={}',
                'active': True,
                'note': 'State-owned, official government perspective',
                'founded': 1880
            }
        }
        self.results = {}
    
    def search_all(self, query, max_pages=2):
        """
        Search all active news sources
        """
        print(f"\n📰 SEARCHING ALL NEWS SOURCES FOR: {query}")
        print("=" * 60)
        
        results = {}
        
        for source_id, source_info in self.sources.items():
            if source_info['active']:
                print(f"\n🔍 Searching {source_info['name']}...")
                source_results = self.search_source(source_id, query, max_pages)
                results[source_id] = source_results
                print(f"   Found {len(source_results)} articles")
                time.sleep(1)  # Be respectful to servers
        
        self.results = results
        return results
    
    def search_source(self, source_id, query, max_pages=2):
        """
        Search a specific news source
        """
        source = self.sources[source_id]
        search_url_template = source['search_url']
        
        # Format query for URL
        formatted_query = query.replace(' ', '+')
        
        articles = []
        
        for page in range(1, max_pages + 1):
            try:
                # Construct search URL (simplified - real implementation may vary)
                search_url = search_url_template.format(formatted_query)
                if page > 1:
                    search_url += f"&page={page}"
                
                # In real implementation, you'd fetch and parse
                # This is a placeholder for actual scraping logic
                
                # For now, we'll return instructions
                articles.append({
                    'title': f"Search {source['name']} manually",
                    'url': search_url,
                    'date': 'N/A',
                    'source': source['name'],
                    'note': 'Automated search needs implementation'
                })
                
            except Exception as e:
                print(f"   Error searching {source['name']}: {e}")
        
        return articles
    
    def get_source_info(self):
        """
        Return information about all sources
        """
        info = []
        for source_id, source_info in self.sources.items():
            info.append({
                'id': source_id,
                'name': source_info['name'],
                'url': source_info['url'],
                'active': source_info['active'],
                'note': source_info.get('note', ''),
                'founded': source_info.get('founded', 'Unknown')
            })
        return info
    
    def format_results(self, results=None):
        """
        Format search results for display
        """
        if results is None:
            results = self.results
        
        output = "\n📰 NEWS SEARCH RESULTS\n"
        output += "=" * 60 + "\n"
        
        for source_id, articles in results.items():
            source_name = self.sources[source_id]['name']
            output += f"\n🔹 {source_name}\n"
            output += "-" * 40 + "\n"
            
            if articles:
                for i, article in enumerate(articles, 1):
                    output += f"{i}. {article.get('title', 'Untitled')}\n"
                    output += f"   📅 {article.get('date', 'Date unknown')}\n"
                    output += f"   🔗 {article.get('url', '#')}\n"
                    if 'note' in article:
                        output += f"   📝 {article['note']}\n"
                    output += "\n"
            else:
                output += "No articles found.\n\n"
        
        return output

# For testing
if __name__ == "__main__":
    searcher = GuyanaNewsSearch()
    
    # Show available sources
    print("\n📰 AVAILABLE NEWS SOURCES:")
    for source in searcher.get_source_info():
        status = "✅ ACTIVE" if source['active'] else "❌ INACTIVE"
        print(f"• {source['name']} ({source['founded']}) - {status}")
        if source.get('note'):
            print(f"  Note: {source['note']}")
    
    # Search for a person
    if len(sys.argv) > 1:
        results = searcher.search_all(sys.argv[1])
        print(searcher.format_results(results))
    else:
        print("\nUsage: python news_search.py 'Person Name'")
        print("Example: python news_search.py 'Rebenaut Tularam'")
