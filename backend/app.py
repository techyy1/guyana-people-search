#!/usr/bin/env python3
"""
Guyana People Search - Web Interface
Created by techyy1 & DARYL
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from guyana_times import GuyanaTimesSearch
import json

app = Flask(__name__,
            static_folder='../frontend',
            template_folder='../frontend')
CORS(app)

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/api/search', methods=['POST'])
def search():
    data = request.json
    query = data.get('query', '')
    search_type = data.get('type', 'name')
    
    if not query:
        return jsonify({'error': 'No query provided'}), 400
    
    results = {'query': query, 'type': search_type, 'results': {}}
    
    if search_type == 'name':
        # Search Guyana Times
        gt = GuyanaTimesSearch()
        news_results = gt.search(query)
        results['results']['guyana_times'] = news_results
    
    return jsonify(results)

@app.route('/api/health')
def health():
    return jsonify({'status': 'alive', 'message': 'Guyana People Search API is running'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

