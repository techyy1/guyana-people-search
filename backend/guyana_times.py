#!/usr/bin/env python3
"""
Guyana Times Search Module
Part of Guyana People Search - Created by techyy1 & DARYL
Searches Guyana Times news archive for mentions of a person
"""

import requests
from bs4 import BeautifulSoup
import time
import json
from datetime import datetime
import re

class GuyanaTimesSearch:
    """
    Search Guyana Times for articles mentioning a person
    """
    
    def __init__(self):
        self.base_url = "https://guyanatimesgy.com"
        self.search_url = f"{self.base_url}/?s="
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.results = []
    
    def search(self, query, max_pages=3):
        """
        Search for a person by name
        """
        print(f"🔍 Searching Guyana Times for: {query}")
        
        # Format query for URL
        formatted_query = query.replace(' ', '+')
        
        results = []
        
        # Search through pages
        for page in range(1, max_pages + 1):
            url = f"{self.search_url}{formatted_query}&page={page}"
            
            try:
                response = requests.get(url, headers=self.headers, timeout=10)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Find article articles (adjust selectors based on actual site structure)
                articles = soup.find_all('article')
                
                if not articles:
                    # Try alternative selectors
                    articles = soup.find_all('div', class_='post-item')
                
                for article in articles:
                    # Extract title
                    title_elem = article.find('h2') or article.find('h3') or article.find('h1')
                    title = title_elem.text.strip() if title_elem else "No title"
                    
                    # Extract link
                    link_elem = article.find('a')
                    link = link_elem.get('href') if link_elem else None
                    if link and not link.startswith('http'):
                        link = self.base_url + link
                    
                    # Extract date
                    date_elem = article.find('time') or article.find('span', class_='date')
                    date = date_elem.text.strip() if date_elem else "Unknown date"
                    
                    # Extract excerpt/snippet
                    excerpt_elem = article.find('div', class_='excerpt') or article.find('p')
                    excerpt = excerpt_elem.text.strip() if excerpt_elem else ""
                    
                    # Check if the article actually mentions the person (case insensitive)
                    if query.lower() in title.lower() or query.lower() in excerpt.lower():
                        results.append({
                            'title': title,
                            'date': date,
                            'url': link,
                            'excerpt': excerpt[:200] + '...' if len(excerpt) > 200 else excerpt,
                            'source': 'Guyana Times'
                        })
                
                # Don't overwhelm the server
                time.sleep(1)
                
            except Exception as e:
                print(f"Error on page {page}: {e}")
                continue
        
        self.results = results
        return results
    
    def format_results(self):
        """
        Return formatted results for display
        """
        if not self.results:
            return "No results found in Guyana Times."
        
        output = "\n📰 GUYANA TIMES RESULTS\n"
        output += "=" * 50 + "\n\n"
        
        for i, result in enumerate(self.results, 1):
            output += f"{i}. {result['title']}\n"
            output += f"   📅 {result['date']}\n"
            output += f"   🔗 {result['url']}\n"
            if result['excerpt']:
                output += f"   📝 {result['excerpt']}\n"
            output += "\n"
        
        return output
    
    def to_json(self):
        """
        Return results as JSON for API
        """
        return json.dumps({
            'query': self.query if hasattr(self, 'query') else '',
            'timestamp': datetime.now().isoformat(),
            'results': self.results
        }, indent=2)

# For testing
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        searcher = GuyanaTimesSearch()
        results = searcher.search(sys.argv[1])
        print(searcher.format_results())
    else:
        print("Usage: python guyana_times.py 'Person Name'")
