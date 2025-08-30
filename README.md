# UniChemCheckup

Analysis of chemical identifier fragmentation in UNICHEM data using the Node Normalization Service API.

## Overview

This project analyzes how chemical compound identifiers from different databases resolve to normalization cliques when they share the same InChI key (chemical structure). The analysis reveals patterns of identifier fragmentation and provides database-specific recommendations for systematic identifier consolidation.

## Key Findings

- **99.4% of cases are safe to merge** using InChI key consolidation
- **0.6% contain systematic errors** that should be excluded from merging
- **Database-specific patterns** identified for reliable vs. problematic sources

### Safe to Merge (99.4% of cases)
- **PUBCHEM**: Over-conservative splitting patterns (48,600 cases)
- **CHEBI**: Systematic ionization state pairs (579 cases)  
- **GTOPDB**: Minor isotope variant splitting (61 cases)
- **DRUGBANK**: Legitimate duplicates (7 cases)

### Do Not Merge (0.6% of cases)
- **UNII**: UNICHEM stereochemistry mapping errors (234 cases)
- **KEGG**: Database annotation inconsistencies (52 cases)
- **DrugCentral**: Clear mapping error (1 case)

## Scripts

### 1. `process_unichem.py`
Processes UNICHEM mapping files to identify InChI keys that map to multiple identifiers within the same database.

**Usage:**
```bash
python process_unichem.py
```

**Input:** UNICHEM_*.txt files
**Output:** UNICHEM_*_grouped.jsonl files

### 2. `analyze_cliques.py`
Queries the Node Normalization Service API to resolve identifiers to cliques and analyzes clique membership patterns.

**Usage:**
```bash
python analyze_cliques.py
```

**Input:** UNICHEM_*_grouped.jsonl files
**Output:** UNICHEM_*_cliques.tsv files (with clique names)

### 3. `summarize_cliques.py`
Categorizes clique analysis results and generates summary output files.

**Usage:**
```bash
python summarize_cliques.py
```

**Input:** UNICHEM_*_cliques.tsv files
**Output:** 
- `multiple_cliques.tsv` - Cases where identifiers resolve to different cliques
- `self_only_cliques.tsv` - Cases where each identifier forms its own singleton clique  
- `unresolved_identifiers.tsv` - Cases with unresolved identifiers

### 4. `app.py`
Flask web application for browsing and analyzing multiple clique cases with interactive filtering.

**Usage:**
```bash
python app.py
```

**Features:**
- Sortable, paginated table of multiple clique cases
- Database prefix filtering (CHEBI, PUBCHEM, GTOPDB, etc.)
- Click-to-examine detailed clique information
- External database links for identifiers

**Access:** http://localhost:5001

## Installation

```bash
pip install -r requirements.txt
```

## Data Processing Pipeline

1. **Extract duplicates**: `process_unichem.py` finds InChI keys with multiple identifiers per database
2. **Analyze cliques**: `analyze_cliques.py` queries normalization API for clique membership  
3. **Categorize results**: `summarize_cliques.py` classifies patterns and generates output files
4. **Browse results**: `app.py` provides web interface for analysis

## Documentation

- [`docs/ANALYSIS_SUMMARY.md`](docs/ANALYSIS_SUMMARY.md) - High-level overview and statistics
- [`docs/CLIQUE_ANALYSIS_NOTES.md`](docs/CLIQUE_ANALYSIS_NOTES.md) - Detailed case studies and database recommendations

## API Integration

The analysis uses the [Node Normalization Service](https://nodenormalization-sri.renci.org/) to resolve chemical identifiers to equivalent cliques:

- **Endpoint**: `https://nodenormalization-sri.renci.org/get_normalized_nodes`
- **Method**: POST with batch processing (1000 identifiers per request)
- **Parameters**: `conflate=True`, `drug_chemical_conflate=False`

## Contributing

This analysis framework can be extended to:
- Analyze additional UNICHEM database mappings
- Investigate other normalization service endpoints  
- Develop systematic identifier consolidation workflows
- Create validation datasets for chemical identifier resolution

## License

[Add your preferred license here]