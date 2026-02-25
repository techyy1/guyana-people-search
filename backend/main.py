#!/usr/bin/env python3
"""
Guyana People Search - Main Application
Created by techyy1 & DARYL
"""

import sys
import argparse
from guyana_times import GuyanaTimesSearch
from username_search import UsernameSearch
from social_search import SocialSearch
from visualizer import ConnectionVisualizer
from property_tracker import PropertyTracker, DeadlineCalculator
from gazette_monitor import GazetteMonitor

import json

class GuyanaPeopleSearch:
    """
    Main search orchestrator
    """
    
    def __init__(self):
        self.guyana_times = GuyanaTimesSearch()
        self.username_search = UsernameSearch()
        self.social_search = SocialSearch()
        
    def search_by_name(self, name, include_social=True, include_news=True):
        """
        Search for a person by name across all sources
        """
        results = {
            'query': name,
            'timestamp': __import__('datetime').datetime.now().isoformat(),
            'sources': {}
        }
        
        print(f"\n🔍 Searching for: {name}\n")
        print("=" * 60)
        
        # Search Guyana Times
        if include_news:
            print("\n📰 Searching Guyana Times...")
            news_results = self.guyana_times.search(name)
            results['sources']['guyana_times'] = news_results
            print(f"   Found {len(news_results)} articles")
        
        # Search social media
        if include_social:
            print("\n🌐 Searching social media...")
            social_results = self.social_search.search(name)
            results['sources']['social'] = social_results
            print(f"   Found {len(social_results)} profiles")
        
        # Try username variations
        print("\n👤 Generating username variations...")
        username_variations = self.username_search.generate_variations(name)
        results['sources']['username_variations'] = username_variations
        
        return results
    
    def search_by_username(self, username):
        """
        Search for a person by username across platforms
        """
        results = {
            'query': username,
            'type': 'username',
            'timestamp': __import__('datetime').datetime.now().isoformat(),
            'sources': {}
        }
        
        print(f"\n🔍 Searching for username: {username}\n")
        print("=" * 60)
        
        # Search platforms for username
        platform_results = self.username_search.search_platforms(username)
        results['sources']['platforms'] = platform_results
        
        return results
    
    def display_results(self, results):
        """
        Display results in a beautiful format
        """
        if 'query' in results:
            print(f"\n{'='*60}")
            print(f"📊 RESULTS FOR: {results['query']}")
            print(f"{'='*60}\n")
        
        # Display Guyana Times results
        if 'sources' in results and 'guyana_times' in results['sources']:
            news = results['sources']['guyana_times']
            if news:
                print(f"\n📰 GUYANA TIMES ({len(news)} articles)")
                print("-" * 40)
                for i, article in enumerate(news[:5], 1):  # Show top 5
                    print(f"{i}. {article['title']}")
                    print(f"   📅 {article['date']}")
                    print(f"   🔗 {article['url']}")
                    print()
            else:
                print("\n📰 No Guyana Times articles found")
        
        # Display social results
        if 'sources' in results and 'social' in results['sources']:
            social = results['sources']['social']
            if social:
                print(f"\n🌐 SOCIAL MEDIA ({len(social)} profiles)")
                print("-" * 40)
                for profile in social:
                    print(f"• {profile['platform']}: {profile['url']}")
            else:
                print("\n🌐 No social media profiles found")
        
        # Display username variations
        if 'sources' in results and 'username_variations' in results['sources']:
            usernames = results['sources']['username_variations']
            if usernames:
                print(f"\n👤 SUGGESTED USERNAMES")
                print("-" * 40)
                print(", ".join(usernames[:10]))
    
    def save_results(self, results, filename="results.json"):
        """
        Save results to JSON file
        """
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n💾 Results saved to {filename}")

def main():
    parser = argparse.ArgumentParser(description='Guyana People Search Tool')
    parser.add_argument('query', help='Name or username to search')
    parser.add_argument('--type', choices=['name', 'username'], default='name',
                       help='Type of search (name or username)')
    parser.add_argument('--no-news', action='store_true',
                       help='Skip Guyana Times search')
    parser.add_argument('--no-social', action='store_true',
                       help='Skip social media search')
    parser.add_argument('--save', '-s', metavar='FILE',
                       help='Save results to JSON file')
    
    args = parser.parse_args()
    
    searcher = GuyanaPeopleSearch()
    
    if args.type == 'username':
        results = searcher.search_by_username(args.query)
    else:
        results = searcher.search_by_name(
            args.query,
            include_social=not args.no_social,
            include_news=not args.no_news
        )
    
    searcher.display_results(results)
    
    if args.save:
        searcher.save_results(results, args.save)

if __name__ == "__main__":
    main()
