#!/usr/bin/env python3
"""
Visualizer Module for Guyana People Search
Created by techyy1 & DARYL
Creates beautiful connection graphs like Maltego
"""

import json
import os
from datetime import datetime

try:
    import matplotlib.pyplot as plt
    import networkx as nx
    VISUALIZATION_AVAILABLE = True
except ImportError:
    VISUALIZATION_AVAILABLE = False
    print("⚠️  matplotlib or networkx not installed. Install with: pip install matplotlib networkx")

class ConnectionVisualizer:
    """
    Creates visual graphs of connections between people, articles, and places
    """
    
    def __init__(self):
        self.graph = None
        self.colors = {
            'person': '#ff6b00',      # Orange for people
            'article': '#3498db',      # Blue for articles
            'location': '#2ecc71',     # Green for locations
            'business': '#9b59b6',     # Purple for businesses
            'default': '#95a5a6'       # Gray for everything else
        }
        
    def create_graph(self, search_results):
        """
        Create a graph from search results
        """
        if not VISUALIZATION_AVAILABLE:
            print("❌ Visualization libraries not available. Run: pip install matplotlib networkx")
            return None
            
        self.graph = nx.Graph()
        
        # Add central node (the person searched)
        person_name = search_results.get('query', 'Unknown')
        self.graph.add_node(person_name, type='person', color=self.colors['person'])
        
        # Add nodes and edges from Guyana Times results
        if 'sources' in search_results and 'guyana_times' in search_results['sources']:
            articles = search_results['sources']['guyana_times']
            
            for article in articles:
                # Add article node
                article_id = article.get('title', 'Unknown Article')[:30] + "..."
                self.graph.add_node(article_id, type='article', color=self.colors['article'])
                
                # Connect person to article
                self.graph.add_edge(person_name, article_id, relation='mentioned_in')
                
                # Extract locations mentioned in article (simplified)
                excerpt = article.get('excerpt', '')
                if 'Malgre Tout' in excerpt or 'West Bank' in excerpt:
                    location = 'West Bank Demerara'
                    if not self.graph.has_node(location):
                        self.graph.add_node(location, type='location', color=self.colors['location'])
                    self.graph.add_edge(article_id, location, relation='mentions')
        
        return self.graph
    
    def draw_graph(self, filename=None):
        """
        Draw the graph and save or display it
        """
        if not self.graph or not VISUALIZATION_AVAILABLE:
            print("No graph to draw or visualization unavailable")
            return
        
        plt.figure(figsize=(12, 8))
        
        # Set up node colors based on type
        node_colors = []
        for node in self.graph.nodes():
            node_type = self.graph.nodes[node].get('type', 'default')
            node_colors.append(self.colors.get(node_type, self.colors['default']))
        
        # Draw the graph
        pos = nx.spring_layout(self.graph, k=1, iterations=50)
        nx.draw(self.graph, pos, 
                with_labels=True, 
                node_color=node_colors,
                node_size=2000,
                font_size=8,
                font_weight='bold',
                edge_color='gray',
                width=1,
                alpha=0.7)
        
        # Add edge labels
        edge_labels = {(u, v): d.get('relation', '') for u, v, d in self.graph.edges(data=True)}
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=edge_labels, font_size=6)
        
        plt.title("Guyana People Search - Connection Graph", fontsize=16, fontweight='bold')
        plt.axis('off')
        
        if filename:
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"💾 Graph saved to {filename}")
        else:
            plt.show()
    
    def generate_html_graph(self, search_results, filename="graph.html"):
        """
        Generate an interactive HTML graph using D3.js (for web interface)
        """
        graph_data = {
            'nodes': [],
            'links': []
        }
        
        # Add central person
        person_name = search_results.get('query', 'Unknown')
        graph_data['nodes'].append({
            'id': person_name,
            'name': person_name,
            'type': 'person',
            'color': self.colors['person']
        })
        
        # Add articles and connections
        if 'sources' in search_results and 'guyana_times' in search_results['sources']:
            articles = search_results['sources']['guyana_times']
            
            for i, article in enumerate(articles):
                article_id = f"article_{i}"
                article_title = article.get('title', 'Unknown Article')[:40]
                
                graph_data['nodes'].append({
                    'id': article_id,
                    'name': article_title,
                    'type': 'article',
                    'color': self.colors['article'],
                    'url': article.get('url', '#')
                })
                
                graph_data['links'].append({
                    'source': person_name,
                    'target': article_id,
                    'relation': 'mentioned_in'
                })
        
        # Convert graph_data to JSON string without f-string interference
        graph_json = json.dumps(graph_data)
        
        # Generate HTML with D3.js - FIXED the JavaScript templating
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Guyana People Search - Connection Graph</title>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        body {{ margin: 0; font-family: Arial, sans-serif; }}
        #graph {{ width: 100%; height: 100vh; }}
        .node {{ cursor: pointer; }}
        .node:hover {{ stroke: black; stroke-width: 2px; }}
        .link {{ stroke: #999; stroke-opacity: 0.6; }}
        .label {{ font-size: 12px; fill: #333; }}
        .tooltip {{
            position: absolute;
            background: white;
            border: 1px solid #ddd;
            padding: 10px;
            border-radius: 5px;
            pointer-events: none;
            font-size: 12px;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        }}
    </style>
</head>
<body>
    <div id="graph"></div>
    
    <script>
        const graphData = {graph_json};
        
        const width = window.innerWidth;
        const height = window.innerHeight;
        
        const svg = d3.select("#graph")
            .append("svg")
            .attr("width", width)
            .attr("height", height);
        
        const simulation = d3.forceSimulation(graphData.nodes)
            .force("link", d3.forceLink(graphData.links).id(d => d.id).distance(150))
            .force("charge", d3.forceManyBody().strength(-400))
            .force("center", d3.forceCenter(width / 2, height / 2));
        
        // Add links
        const link = svg.append("g")
            .selectAll("line")
            .data(graphData.links)
            .enter()
            .append("line")
            .attr("class", "link")
            .attr("stroke-width", 2);
        
        // Add nodes
        const node = svg.append("g")
            .selectAll("circle")
            .data(graphData.nodes)
            .enter()
            .append("circle")
            .attr("class", "node")
            .attr("r", 15)
            .attr("fill", d => d.color)
            .call(d3.drag()
                .on("start", dragstarted)
                .on("drag", dragged)
                .on("end", dragended));
        
        // Add labels
        const label = svg.append("g")
            .selectAll("text")
            .data(graphData.nodes)
            .enter()
            .append("text")
            .attr("class", "label")
            .attr("dy", -20)
            .text(d => d.name.length > 20 ? d.name.substring(0, 20) + "..." : d.name);
        
        // Tooltip
        const tooltip = d3.select("body")
            .append("div")
            .attr("class", "tooltip")
            .style("opacity", 0);
        
        node.on("mouseover", (event, d) => {{
            tooltip.style("opacity", 1)
                .html(`<strong>` + d.name + `</strong><br>Type: ` + d.type + `<br>` + (d.url ? '<a href="' + d.url + '" target="_blank">View Article</a>' : ''))
                .style("left", (event.pageX + 10) + "px")
                .style("top", (event.pageY - 10) + "px");
        }})
        .on("mouseout", () => {{
            tooltip.style("opacity", 0);
        }});
        
        simulation.on("tick", () => {{
            link
                .attr("x1", d => d.source.x)
                .attr("y1", d => d.source.y)
                .attr("x2", d => d.target.x)
                .attr("y2", d => d.target.y);
            
            node
                .attr("cx", d => d.x)
                .attr("cy", d => d.y);
            
            label
                .attr("x", d => d.x)
                .attr("y", d => d.y);
        }});
        
        function dragstarted(event, d) {{
            if (!event.active) simulation.alphaTarget(0.3).restart();
            d.fx = d.x;
            d.fy = d.y;
        }}
        
        function dragged(event, d) {{
            d.fx = event.x;
            d.fy = event.y;
        }}
        
        function dragended(event, d) {{
            if (!event.active) simulation.alphaTarget(0);
            d.fx = null;
            d.fy = null;
        }}
    </script>
</body>
</html>
        """
        
        with open(filename, 'w') as f:
            f.write(html_content)
        
        print(f"💾 Interactive graph saved to {filename}")
        return filename

# For testing
if __name__ == "__main__":
    # Test data
    test_results = {
        'query': 'Rebenaut Tularam',
        'sources': {
            'guyana_times': [
                {
                    'title': 'Tularam\'s Supermarket robbed',
                    'date': 'April 12, 2016',
                    'url': 'https://guyanatimesgy.com/...',
                    'excerpt': 'Bandits broke into Tularam\'s Supermarket at Malgre Tout, West Bank Demerara...'
                },
                {
                    'title': 'Businessman donates to school',
                    'date': 'March 3, 2023',
                    'url': 'https://guyanatimesgy.com/...',
                    'excerpt': 'Rebenaut Tularam, owner of Tularam\'s Supermarket...'
                }
            ]
        }
    }
    
    viz = ConnectionVisualizer()
    
    # Create and show graph
    graph = viz.create_graph(test_results)
    if graph and VISUALIZATION_AVAILABLE:
        viz.draw_graph("test_graph.png")
    
    # Generate HTML interactive graph
    viz.generate_html_graph(test_results, "test_graph.html")
    print("✅ Test complete! Check test_graph.html in your browser")
