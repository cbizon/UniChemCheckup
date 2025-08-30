#!/usr/bin/env python3
from flask import Flask, render_template, request, jsonify
import pandas as pd
import json

app = Flask(__name__)

# Load data on startup
data = None

def load_data():
    global data
    df = pd.read_csv('multiple_cliques.tsv', sep='\t')
    
    # Calculate sum of clique member counts for default sorting
    def calc_member_sum(row):
        if pd.isna(row['clique_member_counts']) or row['clique_member_counts'] == '':
            return 0
        try:
            counts = [int(x) for x in str(row['clique_member_counts']).split(',')]
            return sum(counts)
        except:
            return 0
    
    df['member_sum'] = df.apply(calc_member_sum, axis=1)
    
    # Convert to list of dicts for JSON serialization
    data = df.to_dict('records')
    
    print(f"Loaded {len(data)} records from multiple_cliques.tsv")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 50))
    sort_by = request.args.get('sort_by', 'member_sum')
    sort_order = request.args.get('sort_order', 'desc')
    prefix_filter = request.args.get('prefix_filter', '')
    
    # Filter data by prefix if specified
    filtered_data = data
    if prefix_filter:
        filtered_data = []
        for row in data:
            identifiers = str(row.get('identifiers', ''))
            if prefix_filter in identifiers:
                filtered_data.append(row)
    
    # Sort data
    reverse = sort_order == 'desc'
    
    if sort_by == 'member_sum':
        sorted_data = sorted(filtered_data, key=lambda x: x['member_sum'], reverse=reverse)
    elif sort_by == 'num_identifiers':
        sorted_data = sorted(filtered_data, key=lambda x: x['num_identifiers'], reverse=reverse)
    elif sort_by == 'num_cliques':
        sorted_data = sorted(filtered_data, key=lambda x: x['num_cliques'], reverse=reverse)
    elif sort_by == 'inchi_key':
        sorted_data = sorted(filtered_data, key=lambda x: x['inchi_key'], reverse=reverse)
    else:
        sorted_data = filtered_data
    
    # Paginate
    start = (page - 1) * per_page
    end = start + per_page
    page_data = sorted_data[start:end]
    
    return jsonify({
        'data': page_data,
        'total': len(filtered_data),
        'page': page,
        'per_page': per_page,
        'total_pages': (len(filtered_data) + per_page - 1) // per_page
    })

@app.route('/api/clique_details')
def get_clique_details():
    clique_ids = request.args.get('clique_ids', '').split(',')
    
    if not clique_ids or clique_ids == ['']:
        return jsonify({'error': 'No clique IDs provided'}), 400
    
    try:
        import requests
        
        # Query the normalization service
        url = "https://nodenormalization-sri.renci.org/get_normalized_nodes"
        payload = {
            "curies": clique_ids,
            "conflate": True,
            "drug_chemical_conflate": False
        }
        
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    load_data()
    app.run(debug=True, host='0.0.0.0', port=5001)