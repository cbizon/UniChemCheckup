#!/usr/bin/env python3
import json
import glob
from collections import defaultdict, Counter

def process_unichem_file(filepath):
    """Process a UNICHEM file and group identifiers by InChI key"""
    print(f"  Reading {filepath}...")
    inchi_count = Counter()
    inchi_groups = defaultdict(list)
    
    # First pass: count occurrences
    with open(filepath, 'r') as f:
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) >= 3:
                inchi_key = parts[2]
                inchi_count[inchi_key] += 1
    
    # Second pass: collect only duplicates
    duplicates = {k for k, v in inchi_count.items() if v > 1}
    if not duplicates:
        return {}
    
    print(f"  Found {len(duplicates)} InChI keys with duplicates, collecting...")
    with open(filepath, 'r') as f:
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) >= 3:
                source_id = parts[0]
                inchi_key = parts[2]
                if inchi_key in duplicates:
                    inchi_groups[inchi_key].append(source_id)
    
    return dict(inchi_groups)

def main():
    unichem_files = sorted(glob.glob('UNICHEM_*'))
    
    for filepath in unichem_files:
        print(f"Processing {filepath}...")
        
        grouped_data = process_unichem_file(filepath)
        
        if grouped_data:
            output_file = f"{filepath}_grouped.jsonl"
            with open(output_file, 'w') as f:
                for inchi_key, identifiers in grouped_data.items():
                    record = {
                        'inchi_key': inchi_key,
                        'identifiers': identifiers
                    }
                    f.write(json.dumps(record) + '\n')
            
            print(f"  -> Created {output_file} with {len(grouped_data)} groups")
        else:
            print(f"  -> No duplicate mappings found")
        print()

if __name__ == '__main__':
    main()