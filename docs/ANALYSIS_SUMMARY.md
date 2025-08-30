# UNICHEM Identifier Clique Analysis Summary

## Overview
This analysis examines how chemical compound identifiers from different databases resolve to normalization cliques when they share the same InChI key (chemical structure). We processed UNICHEM files containing mappings between database identifiers and InChI keys.

## Data Processing Pipeline

### Step 1: Initial Data Processing
- **Input**: 8 UNICHEM files (CHEBI, CHEMBL.COMPOUND, DRUGBANK, DrugCentral, GTOPDB, HMDB, KEGG.COMPOUND, PUBCHEM.COMPOUND, UNII)
- **Total original mappings**: ~119M lines across all files
- **Filtered for duplicates**: Identified InChI keys that map to multiple identifiers within the same database

### Step 2: Duplicate Identifier Detection
Created `*_grouped.jsonl` files containing InChI keys with multiple identifiers:

| Database | Grouped Records | Original Lines |
|----------|----------------|----------------|
| CHEBI | 904 | 143,541 |
| CHEMBL.COMPOUND | 0 | 2,473,434 |
| DRUGBANK | 8 | 11,927 |
| DrugCentral | 1 | 4,092 |
| GTOPDB | 217 | 8,635 |
| HMDB | 0 | 217,733 |
| KEGG.COMPOUND | 79 | 14,123 |
| PUBCHEM.COMPOUND | 297,641 | 116,164,164 |
| UNII | 748 | 87,514 |

**Total grouped records**: 299,598

### Step 3: Normalization Clique Analysis
Used the Node Normalization Service API to resolve identifiers to cliques:
- **API endpoint**: `https://nodenormalization-sri.renci.org/get_normalized_nodes`
- **Batch processing**: 1000 records per API call using POST requests
- **Processing time**: ~5 minutes for all 299,598 records

### Step 4: Clique Classification Results

| Category | Count | Percentage | Description |
|----------|-------|------------|-------------|
| **Single Clique** | 197 | 0.1% | All identifiers resolve to the same normalization clique |
| **Multiple Cliques** | 49,534 | 16.5% | Identifiers resolve to different existing cliques |
| **Self-Only Cliques** | 246,961 | 82.4% | Each identifier forms its own singleton clique (isolated) |
| **Has Unresolved** | 2,906 | 1.0% | Some identifiers failed to resolve |
| **All Unresolved** | 14 | 0.0% | No identifiers resolved successfully |

## Key Findings

### 1. Identifier Fragmentation is Severe
- **99.9%** of cases fail to achieve proper identifier consolidation
- Only **0.1%** of InChI keys have all their identifiers properly merged into a single clique

### 2. Isolation is the Dominant Pattern
- **82.4%** of cases show complete isolation - identifiers don't connect to any broader networks
- This suggests major gaps in cross-database identifier linkages

### 3. Cross-Database Conflicts
- **16.5%** of cases show identifiers for the same chemical structure resolving to different, incompatible cliques
- This represents active conflicts in the normalization system

### 4. Database-Specific Patterns

**By source database breakdown of multiple clique cases:**
- **PUBCHEM**: 48,600 cases (98.1% of multiple clique problems)
- **CHEBI**: 579 cases (1.2%)
- **UNII**: 234 cases (0.5%)
- **GTOPDB**: 61 cases (0.1%)
- **KEGG**: 52 cases (0.1%)
- **DRUGBANK**: 7 cases (0.01%)
- **DrugCentral**: 1 case (0.002%)

## Output Files Generated

1. **`multiple_cliques.tsv`** (49,534 rows)
   - Cases where identifiers resolve to different cliques
   - Columns: inchi_key, identifiers, num_identifiers, num_unresolved, num_cliques, clique_member_counts, clique_ids
   - Browseable via Flask web app at http://localhost:5001

2. **`self_only_cliques.tsv`** (246,961 rows)
   - Cases where each identifier forms its own singleton clique
   - Indicates isolated identifiers with no cross-references

3. **`unresolved_identifiers.tsv`** (2,906 rows)
   - Cases where some identifiers failed to resolve through the API
   - May indicate identifiers not present in the normalization service

## Technical Implementation

### Tools Created
- **`process_unichem.py`**: Extracts InChI keys with multiple identifiers
- **`analyze_cliques.py`**: Queries normalization API and analyzes clique membership
- **`summarize_cliques.py`**: Categorizes results and generates output files
- **`app.py`**: Flask web application for browsing multiple clique cases

### Web Application Features
- Sortable, paginated table of multiple clique cases
- Default sorting by total clique member count (highest impact first)
- Interactive column sorting
- Responsive design with tooltips for long identifiers

## Implications

This analysis reveals significant challenges in chemical identifier normalization:

1. **Fragmentation**: The vast majority of chemical identifiers exist in isolation rather than being properly linked across databases

2. **Conflicts**: When identifiers do resolve to existing cliques, they often resolve to different, conflicting cliques rather than merging appropriately

3. **Scale**: PUBCHEM contributes the overwhelming majority of problematic cases, suggesting systematic issues with PUBCHEM identifier integration

4. **Success Rate**: With only 0.1% of cases achieving proper consolidation, there is substantial room for improvement in cross-database identifier mapping

## Next Steps

1. **Deep Dive Analysis**: Examine specific high-impact cases (highest clique member counts) to understand failure patterns
2. **Database-Specific Investigation**: Focus on PUBCHEM integration issues
3. **Manual Validation**: Sample cases for manual verification of expected vs. actual clique assignments
4. **Feedback Loop**: Consider providing findings back to normalization service maintainers

---

*Analysis completed: 2025-08-29*  
*Tools and data available in: `/Users/bizon/Projects/experiments/UNICHEM/`*