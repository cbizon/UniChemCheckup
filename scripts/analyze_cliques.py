#!/usr/bin/env python3
import json
import requests
import glob
import csv
import time
from typing import Dict, List, Set

def get_normalized_nodes_batch(identifier_batches: List[List[str]]) -> Dict:
    """Query the node normalization service for multiple batches of identifiers"""
    url = "https://nodenormalization-sri.renci.org/get_normalized_nodes"
    
    # Flatten all identifiers into one list
    all_identifiers = []
    for batch in identifier_batches:
        all_identifiers.extend(batch)
    
    # Use POST for large batches
    payload = {
        "curies": all_identifiers,
        "conflate": True,
        "drug_chemical_conflate": False
    }
    
    try:
        response = requests.post(url, json=payload, timeout=60)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"    Error querying API for {len(all_identifiers)} identifiers: {e}")
        return {}

def extract_clique_info(response_data: Dict, identifiers: List[str]) -> tuple:
    """Extract clique information from the normalization response"""
    cliques = {}  # clique_id -> member_count
    clique_names = {}  # clique_id -> name/label
    unresolved_count = 0
    
    # The response contains data for each identifier
    for identifier in identifiers:
        if identifier in response_data:
            node_data = response_data[identifier]
            if isinstance(node_data, dict) and node_data and 'id' in node_data:
                # Clique ID is in the 'id' -> 'identifier' field
                clique_id = node_data['id'].get('identifier')
                if clique_id:
                    # Count members in equivalent_identifiers
                    equiv_ids = node_data.get('equivalent_identifiers', [])
                    member_count = len(equiv_ids)
                    cliques[clique_id] = member_count
                    
                    # Extract clique leader name/label
                    clique_label = node_data['id'].get('label', '')
                    clique_names[clique_id] = clique_label
            else:
                unresolved_count += 1
        else:
            unresolved_count += 1
    
    return cliques, clique_names, unresolved_count

def process_jsonl_file(filepath: str, output_filepath: str, batch_size: int = 1000):
    """Process a JSONL file and create TSV with clique analysis using batching"""
    print(f"Processing {filepath}...")
    
    # Read all records first
    records = []
    with open(filepath, 'r') as f:
        for line_num, line in enumerate(f, 1):
            if line.strip():
                try:
                    record = json.loads(line)
                    records.append(record)
                except json.JSONDecodeError:
                    print(f"  Skipping malformed JSON on line {line_num}")
    
    print(f"  Processing {len(records)} records in batches of {batch_size}")
    
    results = []
    
    # Process in batches
    for i in range(0, len(records), batch_size):
        batch_records = records[i:i+batch_size]
        batch_identifiers = [record['identifiers'] for record in batch_records]
        
        print(f"  Batch {i//batch_size + 1}: processing {len(batch_records)} records")
        
        # Query API for entire batch
        response = get_normalized_nodes_batch(batch_identifiers)
        
        # Process each record in the batch
        for record in batch_records:
            inchi_key = record['inchi_key']
            identifiers = record['identifiers']
            
            cliques, clique_names, unresolved_count = extract_clique_info(response, identifiers)
            
            # Prepare clique data for output
            clique_ids = list(cliques.keys())
            member_counts = [str(cliques[cid]) for cid in clique_ids]
            names = [clique_names.get(cid, '') for cid in clique_ids]
            
            results.append({
                'inchi_key': inchi_key,
                'identifiers': ','.join(identifiers),
                'num_identifiers': len(identifiers),
                'num_unresolved': unresolved_count,
                'num_cliques': len(cliques),
                'clique_member_counts': ','.join(member_counts) if member_counts else '',
                'clique_ids': ','.join(clique_ids) if clique_ids else '',
                'clique_names': ','.join(names) if names else ''
            })
        
        # Be nice to the API between batches
        time.sleep(0.5)
    
    # Write results to TSV
    with open(output_filepath, 'w', newline='') as csvfile:
        fieldnames = ['inchi_key', 'identifiers', 'num_identifiers', 'num_unresolved', 'num_cliques', 'clique_member_counts', 'clique_ids', 'clique_names']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, delimiter='\t')
        
        writer.writeheader()
        for result in results:
            writer.writerow(result)
    
    print(f"  -> Created {output_filepath} with {len(results)} entries\n")

def main():
    jsonl_files = sorted(glob.glob('*_grouped.jsonl'))
    
    for jsonl_file in jsonl_files:
        # Create output filename
        base_name = jsonl_file.replace('_grouped.jsonl', '')
        output_file = f"{base_name}_cliques.tsv"
        
        process_jsonl_file(jsonl_file, output_file)

if __name__ == '__main__':
    main()