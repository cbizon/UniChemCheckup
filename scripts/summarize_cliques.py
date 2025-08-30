#!/usr/bin/env python3
import csv
import glob
from collections import defaultdict

def analyze_clique_file(filepath: str):
    """Analyze a clique TSV file and return statistics and categorized rows"""
    stats = {
        'total_rows': 0,
        'single_clique': 0,           # All identifiers resolve to 1 clique
        'multiple_cliques': 0,        # All identifiers resolve to >1 cliques
        'has_unresolved': 0,          # Some identifiers don't resolve
        'all_unresolved': 0,          # No identifiers resolve
        'self_only_cliques': 0        # Each identifier forms its own singleton clique
    }
    
    unresolved_rows = []
    multiple_clique_rows = []
    self_only_rows = []
    
    with open(filepath, 'r', newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        for row in reader:
            stats['total_rows'] += 1
            
            num_unresolved = int(row['num_unresolved'])
            num_cliques = int(row['num_cliques'])
            num_identifiers = int(row['num_identifiers'])
            
            # Parse clique member counts to check if each clique has only 1 member
            clique_member_counts = row['clique_member_counts']
            
            if num_unresolved > 0:
                stats['has_unresolved'] += 1
                if num_unresolved == num_identifiers:
                    stats['all_unresolved'] += 1
                unresolved_rows.append(row)
            elif num_cliques == num_identifiers and clique_member_counts:
                # Check if all cliques are singletons (each has member count of 1)
                member_counts = [int(x) for x in clique_member_counts.split(',')]
                if all(count == 1 for count in member_counts):
                    stats['self_only_cliques'] += 1
                    self_only_rows.append(row)
                elif num_cliques == 1:
                    stats['single_clique'] += 1
                else:
                    stats['multiple_cliques'] += 1
                    multiple_clique_rows.append(row)
            elif num_cliques == 1:
                stats['single_clique'] += 1
            elif num_cliques > 1:
                stats['multiple_cliques'] += 1
                multiple_clique_rows.append(row)
    
    return stats, unresolved_rows, multiple_clique_rows, self_only_rows

def main():
    clique_files = sorted(glob.glob('UNICHEM_*_cliques.tsv'))
    
    # Overall statistics
    overall_stats = defaultdict(int)
    all_unresolved_rows = []
    all_multiple_clique_rows = []
    all_self_only_rows = []
    
    print("File-by-file summary:")
    print("=" * 100)
    
    for filepath in clique_files:
        stats, unresolved_rows, multiple_clique_rows, self_only_rows = analyze_clique_file(filepath)
        
        # Add to overall stats
        for key, value in stats.items():
            overall_stats[key] += value
        
        # Collect rows for output files
        all_unresolved_rows.extend(unresolved_rows)
        all_multiple_clique_rows.extend(multiple_clique_rows)
        all_self_only_rows.extend(self_only_rows)
        
        # Print file summary
        source = filepath.replace('_cliques.tsv', '').replace('UNICHEM_', '')
        print(f"{source:20} | Total: {stats['total_rows']:6} | "
              f"Single: {stats['single_clique']:6} | "
              f"Multiple: {stats['multiple_cliques']:6} | "
              f"Self-Only: {stats['self_only_cliques']:6} | "
              f"Unresolved: {stats['has_unresolved']:6} | "
              f"All Unres: {stats['all_unresolved']:6}")
    
    print("=" * 100)
    print(f"{'TOTAL':20} | Total: {overall_stats['total_rows']:6} | "
          f"Single: {overall_stats['single_clique']:6} | "
          f"Multiple: {overall_stats['multiple_cliques']:6} | "
          f"Self-Only: {overall_stats['self_only_cliques']:6} | "
          f"Unresolved: {overall_stats['has_unresolved']:6} | "
          f"All Unres: {overall_stats['all_unresolved']:6}")
    
    # Write unresolved rows
    if all_unresolved_rows:
        with open('unresolved_identifiers.tsv', 'w', newline='') as f:
            if all_unresolved_rows:
                fieldnames = all_unresolved_rows[0].keys()
                writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter='\t')
                writer.writeheader()
                for row in all_unresolved_rows:
                    writer.writerow(row)
        print(f"\nWrote {len(all_unresolved_rows)} rows with unresolved identifiers to unresolved_identifiers.tsv")
    
    # Write multiple clique rows
    if all_multiple_clique_rows:
        with open('multiple_cliques.tsv', 'w', newline='') as f:
            if all_multiple_clique_rows:
                fieldnames = all_multiple_clique_rows[0].keys()
                writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter='\t')
                writer.writeheader()
                for row in all_multiple_clique_rows:
                    writer.writerow(row)
        print(f"Wrote {len(all_multiple_clique_rows)} rows with multiple cliques to multiple_cliques.tsv")
    
    # Write self-only clique rows
    if all_self_only_rows:
        with open('self_only_cliques.tsv', 'w', newline='') as f:
            if all_self_only_rows:
                fieldnames = all_self_only_rows[0].keys()
                writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter='\t')
                writer.writeheader()
                for row in all_self_only_rows:
                    writer.writerow(row)
        print(f"Wrote {len(all_self_only_rows)} rows with self-only cliques to self_only_cliques.tsv")
    
    # Print percentages
    total = overall_stats['total_rows']
    if total > 0:
        print(f"\nPercentage breakdown:")
        print(f"  Single clique:     {overall_stats['single_clique']/total*100:.1f}%")
        print(f"  Multiple cliques:  {overall_stats['multiple_cliques']/total*100:.1f}%")
        print(f"  Self-only cliques: {overall_stats['self_only_cliques']/total*100:.1f}%")
        print(f"  Has unresolved:    {overall_stats['has_unresolved']/total*100:.1f}%")
        print(f"  All unresolved:    {overall_stats['all_unresolved']/total*100:.1f}%")

if __name__ == '__main__':
    main()