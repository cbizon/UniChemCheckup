#!/bin/bash

# Setup and push to GitHub repository
set -e

echo "Initializing git repository..."
git init

echo "Adding remote origin..."
git remote add origin https://github.com/cbizon/UniChemCheckup.git

echo "Adding all files..."
git add .

echo "Creating initial commit..."
git commit -m "Add UNICHEM identifier fragmentation analysis

Complete analysis pipeline including:
- Python scripts for processing UNICHEM data and analyzing clique patterns
- Interactive Flask web interface with database prefix filtering
- Comprehensive documentation with case studies and recommendations
- Database-specific policies: 99.4% of cases safe to merge
- Integration with Node Normalization Service API

Key findings:
✅ Safe to merge: PUBCHEM (48,600), CHEBI (579), GTOPDB (61), DRUGBANK (7)
❌ Do not merge: UNII (234), KEGG (52), DrugCentral (1)

🤖 Generated with Claude Code"

echo "Pushing to GitHub..."
git push -u origin main

echo ""
echo "🎉 Repository successfully pushed to GitHub!"
echo "View at: https://github.com/cbizon/UniChemCheckup"