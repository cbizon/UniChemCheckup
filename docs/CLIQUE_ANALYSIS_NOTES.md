# Clique Analysis Notes

## Observations on Identifier Fragmentation and Normalization Issues

### Case Study: INCHIKEY:QIVBCDIJIAJPQS-SECBINFHSA-N (Tryptophan)

This InChI key represents tryptophan stereoisomers but demonstrates significant normalization problems.

**Input Identifiers**: 
- CHEBI:16296, CHEBI:57719 (from CHEBI database)
- PUBCHEM.COMPOUND:6923517, PUBCHEM.COMPOUND:9060 (from PUBCHEM database)

**Overview**: 2 cliques identified, but with problematic mixing of stereochemistry and ionization states.

#### Clique 1: CHEBI:16296 (D-Tryptophan) - **CORRECT**
- **Clique ID**: CHEBI:16296
- **Primary Label**: "D-Tryptophan"  
- **Size**: 10 members
- **Assessment**: ✅ This clique appears properly structured with consistent D-tryptophan identifiers

**Members:**
1. CHEBI:16296 (D-tryptophan)
2. UNII:7NS97N9H1G (TRYPTOPHAN, D-)
3. PUBCHEM.COMPOUND:9060 (D-Tryptophan)
4. CHEMBL.COMPOUND:CHEMBL292303 (D-TRYPTOPHAN)
5. DRUGBANK:DB03225 (D-Tryptophan)
6. CAS:153-94-6
7. GTOPDB:5798 (D-tryptophan)
8. HMDB:HMDB0013609 (D-Tryptophan)
9. KEGG.COMPOUND:C00525 (D-Tryptophan)
10. INCHIKEY:QIVBCDIJIAJPQS-SECBINFHSA-N

#### Clique 2: CHEBI:16828 (Tryptophan) - **PROBLEMATIC MIX**
- **Clique ID**: CHEBI:16828
- **Primary Label**: "Tryptophan"
- **Size**: 19 members  
- **Assessment**: ❌ **Big mess** - conflates different stereoisomers and ionization states

**Problems Identified:**
1. **Stereochemistry confusion**: Mixes L-tryptophan with D-tryptophan zwitterion
2. **Ionization state mixing**: Combines neutral and zwitterionic forms
3. **Inconsistent database entries**: Different PubChem compounds for same/different structures

**Complete Member List:**
1. CHEBI:16828 (L-tryptophan)
2. **CHEBI:57719 (D-tryptophan zwitterion)** ⚠️ *Should not be with L-tryptophan*
3. CHEBI:57912 (L-tryptophan zwitterion)
4. UNII:8DUH1N11BX (TRYPTOPHAN)
5. PUBCHEM.COMPOUND:6305 (Tryptophan)
6. PUBCHEM.COMPOUND:6923516 ((2S)-2-ammonio-3-(1H-indol-3-yl)propanoate)
7. **PUBCHEM.COMPOUND:6923517 ((2R)-2-ammonio-3-(1H-indol-3-yl)propanoate)** ⚠️ *R-stereoisomer mixed with S*
8. CHEMBL.COMPOUND:CHEMBL54976 (TRYPTOPHAN)
9. DRUGBANK:DB00150 (Tryptophan)
10. MESH:D014364 (Tryptophan)
11. CAS:200-795-6
12. CAS:73-22-3
13. DrugCentral:2780 (tryptophan)
14. GTOPDB:717 (L-tryptophan)
15. HMDB:HMDB0000929 (L-Tryptophan)
16. KEGG.COMPOUND:C00078 (L-Tryptophan)
17. INCHIKEY:QIVBCDIJIAJPQS-VIFPVBQESA-N ⚠️ *Different InChI key from input*
18. UMLS:C0041249 (tryptophan)
19. RXCUI:10898

**Key Issues:**
- **CHEBI:57719** (D-tryptophan zwitterion) should logically be with D-tryptophan, not L-tryptophan
- **PUBCHEM.COMPOUND:6923517** is labeled as R-stereoisomer but grouped with S-stereoisomers
- Different **InChI keys** within same clique suggests structural inconsistencies
- Generic "tryptophan" entries may be conflating stereoisomers

**Impact**: This demonstrates how normalization can fail when:
1. Stereochemistry distinctions are not properly maintained
2. Ionization states are inconsistently handled  
3. Generic vs. specific identifiers are mixed inappropriately

---

### Case Study: INCHIKEY:KDXKERNSBIXSRK-YFKPBYRVSA-N (L-Lysine)

This InChI key represents L-lysine and demonstrates a **reasonably acceptable merge** despite some structural complexity.

**Input Identifiers**: 
- PUBCHEM.COMPOUND:5962, PUBCHEM.COMPOUND:71774817, PUBCHEM.COMPOUND:168007633, PUBCHEM.COMPOUND:122198194 (from PUBCHEM database)

**Overview**: 3 cliques with 28 total members (12+1+15), but potential for consolidation.

#### Clique 1: CHEBI:61488 (hydrolysin/poly(lysine)) - **POLYMER CONFUSION**
- **Primary Label**: "hydrolysin" 
- **Size**: 12 members
- **Assessment**: ❌ **Incorrectly mixed** - contains polylysine polymers with monomeric lysine
- **Problem**: PUBCHEM.COMPOUND:5962 labeled as "Lysine" but grouped with polymers
- **Different InChI Key**: NSFPJVJQYCOMBV-UHFFFAOYSA-N (polymer structure)

#### Clique 2: PUBCHEM.COMPOUND:71774817 - **SINGLETON**
- **Primary Label**: "(2S)-2,6-diaminohexanoate;hydron"
- **Size**: 1 member (isolated)
- **Assessment**: ⚠️ Should probably merge with main L-lysine clique

#### Clique 3: CHEBI:133538 (L-lysine) - **MOSTLY GOOD**
- **Primary Label**: "Lysine"  
- **Size**: 15 members
- **Assessment**: ✅ **This merge would be acceptable** - consistently L-lysine identifiers

**Clique 3 Analysis - Acceptable Merge:**
1. **CHEBI:133538** (L-lysine zwitterion) ✅
2. **CHEBI:18019** (L-lysine) ✅ 
3. **CHEBI:194466** (L-Lysine zwitterion) ✅
4. **UNII:K3Z4F929H6** (LYSINE) ✅ *Generic but actually L-lysine*
5. **PUBCHEM.COMPOUND:122198194** ((2S)-6-amino-2-azaniumylhexanoate) ✅ *L-stereochemistry*
6. **PUBCHEM.COMPOUND:168007633** ((2S)-2-amino-6-azaniumylhexanoate) ✅ *L-stereochemistry*
7. **CHEMBL.COMPOUND:CHEMBL8085** (LYSINE) ✅ *Generic but actually L-lysine*
8. **DRUGBANK:DB00123** (Lysine) ✅ *Generic but actually L-lysine*
9. **MESH:D014364** (Lysine) ✅ *Generic but actually L-lysine*
10. **DrugCentral:1622** (lysine) ✅ *Generic but actually L-lysine*
11. **GTOPDB:724** (L-lysine) ✅
12. **HMDB:HMDB0000182** (L-Lysine) ✅
13. **KEGG.COMPOUND:C00047** (L-Lysine) ✅
14. **INCHIKEY:KDXKERNSBIXSRK-YFKPBYRVSA-N** ✅ *Matches input*
15. **RXCUI:6536** ✅

**Key Observations:**
- **Generic "Lysine" terms are actually L-lysine**: In biological contexts, unspecified "lysine" almost always refers to the L-isomer
- **Stereochemistry consistency**: All specific stereochemical designations are (2S) = L-configuration
- **Ionization state mixing is acceptable**: Neutral vs. zwitterionic forms of same compound are reasonable to group
- **Singleton should merge**: PUBCHEM.COMPOUND:71774817 is just another representation of L-lysine zwitterion

**Recommendation**: ✅ **Merge would be appropriate** - Cliques 2 and 3 should be combined. Clique 1 should be separated as it contains polymers.

---

### Case Study: INCHIKEY:BPZSYCZIITTYBL-YJYMSZOUSA-N (Arformoterol/Formoterol)

This InChI key demonstrates **inappropriate enantiomer/racemer conflation** with UNII source identifiers.

**Input Identifiers**: 
- UNII:F91H02EBWT, UNII:5ZZ84GCW8B (from UNII database)

**Overview**: 2 cliques with 28 total members (12+16), **should NOT be merged**.

#### Clique 1: CHEBI:408174 (Arformoterol) - **SPECIFIC ENANTIOMER** ✅
- **Primary Label**: "Arformoterol"
- **Size**: 12 members  
- **Assessment**: ✅ **Clique is internally consistent** - all refer to (R,R)-formoterol
- **Input UNII**: UNII:F91H02EBWT

**Members (all correctly arformoterol):**
1. CHEBI:408174 (arformoterol)
2. UNII:F91H02EBWT (ARFORMOTEROL) ✅ *Input identifier*
3. PUBCHEM.COMPOUND:3083544 (Arformoterol)
4. CHEMBL.COMPOUND:CHEMBL1363 (ARFORMOTEROL)
5. DRUGBANK:DB01274 (Arformoterol)
6. CAS:67346-49-0
7. DrugCentral:4943 (arformoterol)
8. GTOPDB:7479 (arformoterol)
9. HMDB:HMDB0015399 (Arformoterol)
10. INCHIKEY:BPZSYCZIITTYBL-YJYMSZOUSA-N ✅ *Matches input*
11. UMLS:C0969589 (arformoterol)
12. RXCUI:304962

#### Clique 2: CHEBI:5147 (Formoterol) - **RACEMIC MIXTURE** ✅
- **Primary Label**: "Formoterol"  
- **Size**: 16 members
- **Assessment**: ✅ **Clique is internally consistent** - all refer to racemic formoterol
- **Input UNII**: UNII:5ZZ84GCW8B
- **Different InChI Key**: BPZSYCZIITTYBL-UHFFFAOYSA-N (racemic, no stereochemistry)

**Members (all correctly formoterol racemic):**
1. CHEBI:5147 (formoterol)
2. CHEBI:63082 (N-[2-hydroxy-5-(1-hydroxy-2-{[1-(4-methoxyphenyl)propan-2-yl]amino}ethyl)phenyl]formamide)
3. UNII:5ZZ84GCW8B (FORMOTEROL) ✅ *Input identifier*
4. PUBCHEM.COMPOUND:3410 (Formoterol)
5. CHEMBL.COMPOUND:CHEMBL1256786 (FORMOTEROL)
6. DRUGBANK:DB00983 (Formoterol)
7. MESH:C012629 ([OBSOLETE] formoterol)
8. CAS:126587-85-7
9. CAS:128954-45-0
10. DrugCentral:1239 (formoterol)
11. GTOPDB:3465 (formoterol)
12. HMDB:HMDB0015118 (Formoterol)
13. KEGG.COMPOUND:C07805
14. INCHIKEY:BPZSYCZIITTYBL-UHFFFAOYSA-N ⚠️ *Racemic InChI key*
15. UMLS:C0060657 (formoterol)
16. RXCUI:25255

**Key Problem - UNII Database Error:**
- **Both UNIIs map to same InChI key**: This is the source of the problem
- **UNII:F91H02EBWT** (arformoterol) should have stereochemical InChI key: BPZSYCZIITTYBL-YJYMSZOUSA-N ✅
- **UNII:5ZZ84GCW8B** (formoterol racemic) should have racemic InChI key: BPZSYCZIITTYBL-UHFFFAOYSA-N ✅
- **But UNICHEM mapped both to the stereochemical key** ❌

**Assessment**: ❌ **Should NOT merge** - Each clique is internally correct, but they represent different compounds:
- **Arformoterol**: Specific (R,R)-enantiomer used therapeutically  
- **Formoterol**: Racemic mixture of both enantiomers

**Recommendation**: ❌ **Do not merge** - The issue is likely in UNICHEM's UNII→InChI key mapping, where the racemic formoterol was incorrectly assigned the stereochemical InChI key.

---

### Case Study: INCHIKEY:DSSYKIVIOFKYAU-XCBNKYQSSA-N (Camphor)

This InChI key demonstrates **another UNII stereochemistry mapping error** with natural vs. synthetic camphor.

**Input Identifiers**: 
- UNII:N20HL7Q941, UNII:5TJD82A1ET (from UNII database)

**Overview**: 2 cliques with 28 total members (12+16), **should NOT be merged**.

#### Clique 1: CHEBI:15396 (Natural Camphor) - **(R)-ENANTIOMER** ✅
- **Primary Label**: "Camphor"
- **Size**: 12 members  
- **Assessment**: ✅ **Clique is internally consistent** - all refer to (R)-camphor (natural)
- **Input UNII**: UNII:N20HL7Q941 (CAMPHOR (NATURAL))

**Members (all correctly (R)-camphor):**
1. CHEBI:15396 ((R)-camphor) ✅
2. UNII:N20HL7Q941 (CAMPHOR (NATURAL)) ✅ *Input identifier*
3. PUBCHEM.COMPOUND:159055 (Camphor (synthetic)) ⚠️ *Misleading label*
4. CHEMBL.COMPOUND:CHEMBL504760 (CAMPHOR)
5. DRUGBANK:DB01744 (Camphor)
6. MESH:C436264 (camphora)
7. CAS:464-49-3
8. HMDB:HMDB0059838 (Camphor)
9. INCHIKEY:DSSYKIVIOFKYAU-XCBNKYQSSA-N ✅ *Stereochemical InChI matches input*
10. UMLS:C0006809 (camphor)
11. UMLS:C1101425 (camphora (pharmacologic substance))
12. RXCUI:1952

#### Clique 2: CHEBI:36773 (Synthetic Camphor) - **RACEMIC/NON-STEREO** ✅
- **Primary Label**: "camphor"  
- **Size**: 16 members
- **Assessment**: ✅ **Clique is internally consistent** - all refer to synthetic/racemic camphor
- **Input UNII**: UNII:5TJD82A1ET (CAMPHOR (SYNTHETIC))
- **Different InChI Key**: DSSYKIVIOFKYAU-UHFFFAOYSA-N (non-stereochemical)

**Members (all correctly synthetic/racemic camphor):**
1. CHEBI:36773 (camphor) ✅ *Generic, non-stereospecific*
2. UNII:5TJD82A1ET (CAMPHOR (SYNTHETIC)) ✅ *Input identifier*
3. PUBCHEM.COMPOUND:2537 (Camphor)
4. CHEMBL.COMPOUND:CHEMBL15768 (CHEMBL15768)
5. DRUGBANK:DB14156 (Synthetic camphor) ✅ *Explicitly synthetic*
6. MESH:D002164 (Camphor)
7. CAS:200-945-0
8. CAS:21368-68-3
9. CAS:76-22-2
10. DrugCentral:470 (camphor)
11. GTOPDB:2422 (camphor)
12. HMDB:HMDB0303206 (D-Camphor) ⚠️ *Confusing - D could mean dextro or synthetic*
13. KEGG.COMPOUND:C00809C18369
14. INCHIKEY:DSSYKIVIOFKYAU-UHFFFAOYSA-N ⚠️ *Non-stereochemical InChI key*
15. UMLS:C2948080 (synthetic camphor)
16. RXCUI:1371994

**Key Problem - Same UNII Mapping Error Pattern:**
- **Both UNIIs incorrectly map to stereochemical InChI key**: DSSYKIVIOFKYAU-XCBNKYQSSA-N
- **UNII:N20HL7Q941** (natural (R)-camphor) correctly gets stereochemical InChI ✅
- **UNII:5TJD82A1ET** (synthetic camphor) should get non-stereochemical InChI: DSSYKIVIOFKYAU-UHFFFAOYSA-N ✅
- **But UNICHEM mapped both to the (R)-stereochemical key** ❌

**Chemical Distinction:**
- **Natural camphor**: Always (R)-enantiomer from plants
- **Synthetic camphor**: Usually racemic mixture or non-stereospecific

**Assessment**: ❌ **Should NOT merge** - Each clique correctly segregates the compounds:
- **Clique 1**: Natural (R)-camphor with specific stereochemistry
- **Clique 2**: Synthetic/racemic camphor without stereochemistry

**Clique Quality**: ✅ **Both cliques are doing an excellent job** segregating natural vs. synthetic forms

**Recommendation**: ❌ **Do not merge** - Another case of UNICHEM's UNII→InChI key mapping error. The synthetic camphor UNII was incorrectly assigned the natural camphor's stereochemical InChI key.

---

### Case Study: INCHIKEY:QNAYBMKLOCPYGJ-REOHCLBHSA-N (L-Alanine)

This InChI key demonstrates **unnecessary fragmentation of isotopically labeled compounds** with GTOPDB source identifiers.

**Input Identifiers**: 
- GTOPDB:720, GTOPDB:4542, GTOPDB:4543 (from GTOPDB database)

**Overview**: 3 cliques with 27 total members (25+1+1), **should be merged**.

#### Clique 1: CHEBI:16977 (L-alanine) - **MAIN COMPOUND** ✅
- **Primary Label**: "Alanine"
- **Size**: 25 members  
- **Assessment**: ✅ **Well-formed clique** - comprehensive L-alanine identifiers
- **Input GTOPDB**: GTOPDB:720 (L-alanine)

**Members (all correctly L-alanine):**
1. CHEBI:16977 (L-alanine) ✅
2. CHEBI:57972 (L-alanine zwitterion) ✅
3. UNII:OF5P57N2ZX (ALANINE) ✅ 
4. PUBCHEM.COMPOUND:5950 (Alanine) ✅
5. PUBCHEM.COMPOUND:7311724 ((2S)-2-azaniumylpropanoate) ✅
6. CHEMBL.COMPOUND:CHEMBL279597 (L-ALANINE) ✅
7. DRUGBANK:DB00160 (Alanine) ✅
8. MESH:C019529 (polyalanine) ⚠️ *Polymer, similar to lysine case*
9. MESH:D000409 (Alanine) ✅
10. [Multiple CAS numbers] ✅
11. DrugCentral:4255 (alanine) ✅
12. **GTOPDB:720 (L-alanine)** ✅ *Input identifier*
13. HMDB:HMDB0000161 (L-Alanine) ✅
14. KEGG.COMPOUND:C00041 (L-Alanine) ✅
15. INCHIKEY:QNAYBMKLOCPYGJ-REOHCLBHSA-N ✅ *Matches input*
16. UMLS:C0001898 (alanine) ✅
17. RXCUI:426 ✅

#### Clique 2: GTOPDB:4542 ([14C]alanine) - **ISOLATED ISOTOPE** ❌
- **Primary Label**: "[14C]alanine"
- **Size**: 1 member (singleton)
- **Assessment**: ❌ **Unnecessarily isolated** - should be with main L-alanine clique
- **Input GTOPDB**: GTOPDB:4542 ([14C]alanine)

#### Clique 3: GTOPDB:4543 ([3H]alanine) - **ISOLATED ISOTOPE** ❌  
- **Primary Label**: "[3H]alanine"
- **Size**: 1 member (singleton)
- **Assessment**: ❌ **Unnecessarily isolated** - should be with main L-alanine clique  
- **Input GTOPDB**: GTOPDB:4543 ([3H]alanine)

**Chemical Analysis:**
- **All compounds have same molecular skeleton**: L-alanine
- **Only difference is isotopic labeling**: 
  - Regular: Carbon-12, Hydrogen-1
  - [14C]: Carbon-14 label (radioactive)
  - [3H]: Tritium label (radioactive)
- **Same InChI key**: All should have identical connectivity and stereochemistry

**Assessment**: ✅ **Should be merged** - Isotopically labeled compounds are chemically equivalent:
- **Same stereochemistry**: All L-alanine  
- **Same connectivity**: Identical molecular framework
- **Only isotopic difference**: Doesn't change chemical identity for most purposes

**Normalization Service Issue**: ❌ **Over-conservative splitting** - treating isotopic variants as distinct compounds when they should be grouped together for most biological and chemical purposes.

**Recommendation**: ✅ **Merge recommended** - All three cliques should be combined. The isotopically labeled versions ([14C] and [3H]) are functionally equivalent to regular L-alanine for identifier normalization purposes.

**Pattern**: Unlike UNII mapping errors, this shows the **normalization service being overly strict** about isotopic distinctions that don't warrant separate cliques.

---

### Case Study: INCHIKEY:WWYNJERNGUHSAO-XUDSTZEESA-N (Norgestrel/Levonorgestrel)

This InChI key demonstrates **KEGG database annotation errors** where enantiomer structures are mislabeled with racemic names.

**Input Identifiers**: 
- KEGG.COMPOUND:C08149, KEGG.COMPOUND:C08153 (from KEGG database)  
- UNII:5W7SIA7YZW, UNII:3J8Q1747Z2 (from UNII database)

**Overview**: 2 cliques with 27 total members (15+12), **should NOT be merged**.

#### Clique 1: CHEBI:6443 (Levonorgestrel) - **SPECIFIC ENANTIOMER** ✅
- **Primary Label**: "Levonorgestrel"
- **Size**: 15 members  
- **Assessment**: ✅ **Clique correctly represents** the (-)-enantiomer (active form)
- **Input KEGG**: KEGG.COMPOUND:C08149
- **Input UNII**: UNII:5W7SIA7YZW (LEVONORGESTREL)

**Members (all correctly levonorgestrel enantiomer):**
1. CHEBI:6443 (levonorgestrel) ✅
2. UNII:5W7SIA7YZW (LEVONORGESTREL) ✅ *Input identifier*
3. **PUBCHEM.COMPOUND:13109 (Norgestrel)** ⚠️ *Confusing label - actually levonorgestrel*
4. CHEMBL.COMPOUND:CHEMBL1389 (LEVONORGESTREL) ✅
5. DRUGBANK:DB00367 (Levonorgestrel) ✅
6. MESH:D016912 (Levonorgestrel) ✅
7. CAS:229-433-5, CAS:797-63-7 ✅
8. DrugCentral:1572 (levonorgestrel) ✅
9. GTOPDB:2881 (levonorgestrel) ✅
10. HMDB:HMDB0014511 (Levonorgestrel) ✅
11. **KEGG.COMPOUND:C08149** ✅ *Input identifier*
12. INCHIKEY:WWYNJERNGUHSAO-XUDSTZEESA-N ✅ *Stereochemical, matches input*
13. UMLS:C0023566 (levonorgestrel) ✅
14. RXCUI:6373 ✅

#### Clique 2: CHEBI:231594 (Norgestrel) - **RACEMIC MIXTURE** ✅
- **Primary Label**: "Norgestrel"  
- **Size**: 12 members
- **Assessment**: ✅ **Clique correctly represents** the racemic mixture
- **Input KEGG**: KEGG.COMPOUND:C08153
- **Input UNII**: UNII:3J8Q1747Z2 (NORGESTREL)
- **Different InChI Key**: WWYNJERNGUHSAO-UHFFFAOYSA-N (racemic, no stereochemistry)

**Members (all correctly norgestrel racemic):**
1. CHEBI:231594 (17-ethynyl-17-hydroxy-18a-homoestr-4-en-3-one) ✅
2. CHEBI:7630 (norgestrel) ✅
3. UNII:3J8Q1747Z2 (NORGESTREL) ✅ *Input identifier*
4. PUBCHEM.COMPOUND:4542 (Ovrette) ✅ *Brand name for racemic form*
5. CHEMBL.COMPOUND:CHEMBL3184827 (CHEMBL3184827) ✅
6. DRUGBANK:DB09389 (Norgestrel) ✅
7. MESH:D009644 (Norgestrel) ✅
8. HMDB:HMDB0242257 ((+)-Norgestrel) ✅ *Explicitly racemic*
9. **KEGG.COMPOUND:C08153** ✅ *Input identifier*
10. INCHIKEY:WWYNJERNGUHSAO-UHFFFAOYSA-N ✅ *Non-stereochemical InChI*
11. UMLS:C0028368 (norgestrel) ✅
12. RXCUI:7518 ✅

**Key Problem - Multiple Database Mapping Errors:**

**KEGG Database Annotation Error:**
- **Both KEGGs map to stereochemical InChI**: Both should have different InChI keys
- **KEGG.COMPOUND:C08149** should map to stereochemical InChI: WWYNJERNGUHSAO-XUDSTZEESA-N ✅ *Actually correct*
- **KEGG.COMPOUND:C08153** should map to racemic InChI: WWYNJERNGUHSAO-UHFFFAOYSA-N ❌ *But maps to stereochemical*
- **Problem**: KEGG.COMPOUND:C08153 likely has **enantiomer structure but racemic name**

**UNII Mapping Error (Same Pattern as Formoterol/Camphor):**
- **Both UNIIs incorrectly map to stereochemical InChI**: WWYNJERNGUHSAO-XUDSTZEESA-N
- **UNII:5W7SIA7YZW** (levonorgestrel enantiomer) correctly gets stereochemical InChI ✅
- **UNII:3J8Q1747Z2** (norgestrel racemic) should get non-stereochemical InChI: WWYNJERNGUHSAO-UHFFFAOYSA-N ❌
- **But UNICHEM mapped both to the enantiomer's stereochemical key** ❌

**Chemical Distinction:**
- **Levonorgestrel**: (-)-enantiomer, the biologically active form used in contraceptives
- **Norgestrel**: Racemic mixture of both enantiomers (levonorgestrel + dextronorgestrel)

**Assessment**: ❌ **Should NOT merge** - Each clique represents chemically distinct entities:
- **Clique 1**: Pure (-)-enantiomer (levonorgestrel) 
- **Clique 2**: Racemic mixture (norgestrel)

**Clique Quality**: ✅ **Both cliques are internally excellent** and properly segregated

**Root Problems**: **Multiple systematic mapping errors** affecting same compound pair:

1. **KEGG database inconsistency** - KEGG.COMPOUND:C08153 has enantiomer structure but racemic name
2. **UNICHEM's UNII mapping pattern** - same systematic error as Formoterol and Camphor cases

**Recommendation**: ❌ **Do not merge** - This case shows **error cascade effect**:
- **KEGG annotation error** (source database level)
- **UNICHEM UNII mapping error** (mapping layer) 
- Both errors independently cause same inappropriate InChI key assignment

**Pattern**: **Multiple error sources converging** - when both source database annotation errors AND mapping layer errors independently produce the same incorrect result. This suggests the **UNII stereochemistry mapping problem is systematic** across many racemic/enantiomer pairs.

**Remediation requires**: 
1. **Fix KEGG.COMPOUND:C08153** structure or name
2. **Fix UNICHEM's UNII→InChI mapping** for racemic compounds

---

### Case Study: INCHIKEY:KRKNYBCHXYNGOX-UHFFFAOYSA-N (Citric Acid)

This InChI key demonstrates **acceptable PubChem ionization state fragmentation** that could be reasonably merged.

**Input Identifiers**: 
- PUBCHEM.COMPOUND:19782904, PUBCHEM.COMPOUND:311, PUBCHEM.COMPOUND:88113319 (from PUBCHEM database)

**Overview**: 3 cliques with 27 total members (8+18+1), **could be merged**.

#### Clique 1: PUBCHEM.COMPOUND:19782904 (Citrate Salt) - **SPECIFIC IONIZATION** ✅
- **Primary Label**: "Hydron;2-hydroxypropane-1,2,3-tricarboxylate"
- **Size**: 8 members (mostly CAS numbers)
- **Assessment**: ✅ **Represents specific salt/ionization form**
- **Input PubChem**: PUBCHEM.COMPOUND:19782904

**Members:**
1. PUBCHEM.COMPOUND:19782904 (Hydron;2-hydroxypropane-1,2,3-tricarboxylate) ✅ *Input*
2-8. Multiple CAS numbers for salt forms ✅

#### Clique 2: CHEBI:30769 (Citric Acid) - **MAIN COMPOUND** ✅
- **Primary Label**: "Citric acid"  
- **Size**: 18 members
- **Assessment**: ✅ **Well-established, comprehensive citric acid clique**
- **Input PubChem**: PUBCHEM.COMPOUND:311

**Members (all correctly citric acid):**
1. CHEBI:30769 (citric acid) ✅
2. UNII:XF417D3PSL (ANHYDROUS CITRIC ACID) ✅
3. **PUBCHEM.COMPOUND:311 (Citric Acid)** ✅ *Input identifier*
4. CHEMBL.COMPOUND:CHEMBL1261 (CITRIC ACID) ✅
5. DRUGBANK:DB04272 (Citric acid) ✅
6. MESH:D019343 (Citric Acid) ✅
7. Multiple CAS numbers ✅
8. DrugCentral:666 (citric acid) ✅
9. GTOPDB:2478 (citric acid) ✅
10. HMDB:HMDB0000094 (Citric acid) ✅
11. KEGG.COMPOUND:C00158 (Citrate) ✅
12. INCHIKEY:KRKNYBCHXYNGOX-UHFFFAOYSA-N ✅ *Matches input*
13. UMLS:C0055819 (citric acid) ✅
14. RXCUI:21183 ✅

#### Clique 3: PUBCHEM.COMPOUND:88113319 (Citrate Ion) - **SINGLETON IONIZATION** ❌
- **Primary Label**: "2-(Carboxymethyl)-2-hydroxybutanedioate;hydron"
- **Size**: 1 member (singleton)
- **Assessment**: ❌ **Unnecessarily isolated** - should be with main clique
- **Input PubChem**: PUBCHEM.COMPOUND:88113319

**Chemical Analysis:**
- **Same molecular skeleton**: All forms of citric acid/citrate
- **Different ionization/protonation states**: 
  - Citric acid: Neutral form with -COOH groups
  - Citrate: Deprotonated form with -COO⁻ groups  
  - Salt forms: Various counterions (Na⁺, K⁺, etc.)
- **Same InChI key**: All have identical connectivity

**Assessment**: ✅ **Should be merged** - Ionization state differences are minor:
- **Same core structure**: Citric acid backbone
- **Different charge states**: Normal for biological compounds
- **Same biological function**: All represent "citrate" in metabolic contexts
- **KEGG already groups them**: KEGG.COMPOUND:C00158 labeled as "Citrate" in main clique

**Normalization Service Issue**: ❌ **Over-conservative about ionization states** - treating different protonation forms as distinct when they're functionally equivalent.

**Recommendation**: ✅ **Merge recommended** - All three cliques should be combined. The different ionization states (citric acid, citrate ion, citrate salts) are chemically and biologically equivalent representations of the same compound.

**Pattern**: Similar to isotopic splitting but for **ionization states** - the normalization service is too strict about charge/protonation differences that don't warrant separate cliques for most applications.

**Biological Context**: In biochemistry, "citrate" and "citric acid" are used interchangeably depending on pH context, making the split counterproductive.

---

### Case Study: INCHIKEY:UCNNJGDEJXIUCC-UHFFFAOYSA-L (Iron Oxide/Magnetite)

This InChI key demonstrates **acceptable merging potential despite non-structural terminology issues** with iron oxide compounds.

**Input Identifiers**: 
- PUBCHEM.COMPOUND:14789, PUBCHEM.COMPOUND:49868115 (from PUBCHEM database)

**Overview**: 2 cliques with 26 total members (6+20), **could be merged**.

#### Clique 1: CHEBI:50821 (Iron Black) - **SIMPLE FORM** ✅
- **Primary Label**: "Iron Black"
- **Size**: 6 members  
- **Assessment**: ✅ **Basic iron oxide representation**
- **Input PubChem**: PUBCHEM.COMPOUND:14789
- **Different InChI Key**: SZVJSHCCFOBDDC-UHFFFAOYSA-N ⚠️ *Doesn't match input*

**Members:**
1. CHEBI:50821 (ferrosoferric oxide) ✅
2. PUBCHEM.COMPOUND:14789 (Iron Black) ✅ *Input identifier*
3. PUBCHEM.COMPOUND:16211978 (Iron Oxide Black) ✅
4. CAS:120899-48-1, CAS:12227-89-3 ✅
5. INCHIKEY:SZVJSHCCFOBDDC-UHFFFAOYSA-N ⚠️ *Inconsistent with input*

#### Clique 2: CHEBI:46726 (Ferumoxytol) - **COMPLEX DRUG FORMULATIONS** ✅
- **Primary Label**: "Ferumoxytol"  
- **Size**: 20 members
- **Assessment**: ✅ **Comprehensive magnetite/ferumoxytol pharmaceutical representations**
- **Input PubChem**: PUBCHEM.COMPOUND:49868115
- **Different InChI Key**: WTFXARWRTYJXII-UHFFFAOYSA-N ⚠️ *Doesn't match input either*

**Members (mix of chemical and pharmaceutical terms):**
1. CHEBI:46726 (magnetite) ✅
2. Multiple UNII entries for pharmaceutical forms ✅
3. **PUBCHEM.COMPOUND:49868115** ✅ *Input - complex drug formulation*
4. CHEMBL.COMPOUND:CHEMBL1201867 (FERUMOXYTOL) ✅
5. Multiple DRUGBANK entries ✅
6. MESH entries for various forms ✅
7. CAS:119683-68-0 ✅
8. DrugCentral:5204 (ferumoxytol) ✅
9. Multiple UMLS and RXCUI pharmaceutical terms ✅
10. INCHIKEY:WTFXARWRTYJXII-UHFFFAOYSA-N ⚠️ *Third different InChI key*

**Chemical Analysis - Non-Structural Terminology Issues:**
- **Core compound**: All represent Fe₃O₄ (magnetite/ferrosoferric oxide)
- **Different formulations**: 
  - Basic iron oxide (Iron Black)
  - Pharmaceutical formulations (Ferumoxytol, Ferumoxides)
  - Different particle sizes, coatings, delivery methods
- **Three different InChI keys**: Shows structural representation inconsistencies
- **Non-structural terms**: "Iron Black" is a commercial/descriptive name, not chemical

**Assessment**: ✅ **Should be merged** - Despite structural representation issues:
- **Same core chemical**: All Fe₃O₄ magnetite 
- **Different formulations**: Pharmaceutical vs. basic forms are functionally related
- **Clique contamination**: Both cliques already contain **non-structural terms**
  - Clique 1: "Iron Black" (commercial name)
  - Clique 2: "Ferumoxytol", "Rienso" (pharmaceutical names)

**Normalization Service Issue**: ❌ **InChI key inconsistencies** - three different InChI keys for same basic compound suggests structural representation problems at source level.

**Recommendation**: ✅ **Merge acceptable** - The cliques are **already contaminated with non-structural terminology**, so merging them would not introduce new problems. The pharmaceutical and basic forms represent the same core chemical entity (magnetite) in different applications.

**Pattern**: **Non-structural terminology contamination** - when cliques already contain commercial names, brand names, and descriptive terms alongside chemical identifiers, making strict chemical distinction less meaningful.

**Practical Impact**: For most chemical informatics purposes, all forms of magnetite/ferrosoferric oxide should be grouped together regardless of commercial formulation details.

---

## Systematic Pattern Summary & Decision

### **Database-Specific Reliability Assessment:**

Based on the case studies, different source databases show distinct error patterns when using InChI keys for merging:

| Database | Reliability for InChI Merging | Primary Issues | Decision |
|----------|-------------------------------|----------------|----------|
| **UNII** | ❌ **Systematically unreliable** | UNICHEM stereochemistry mapping errors | **DO NOT USE** |
| **KEGG** | ❌ **Unreliable** | Source database annotation inconsistencies | **DO NOT USE** |
| **DrugCentral** | ❌ **Unreliable** | UNICHEM mapping errors (limited data) | **DO NOT USE** |
| **CHEBI** | ✅ **Reliable** | Systematic ionization state over-specification | **SAFE TO MERGE** |
| **PUBCHEM** | ✅ **Reliable** | Over-conservative splitting (safer than errors) | **SAFE TO MERGE** |
| **GTOPDB** | ✅ **Reliable** | Minor over-conservative isotope splitting | **SAFE TO MERGE** |
| **DRUGBANK** | ✅ **Reliable** | Legitimate duplicate entries for same compounds | **SAFE TO MERGE** |

### **Key Decision: UNII, KEGG, and DrugCentral Exclusion**

**❌ We will NOT use InChI key matching to merge UNII, KEGG, or DrugCentral identifiers** due to:

1. **UNII**: Systematic UNICHEM mapping errors for stereochemistry (demonstrated in Formoterol, Camphor, Norgestrel)
2. **KEGG**: Source database structure-name annotation inconsistencies (demonstrated in Norgestrel)
3. **DrugCentral**: UNICHEM mapping error in single available case (Sotorasib/Ibrexafungerp)

**Rationale**: The error rate is too high and the patterns are systematic rather than isolated cases. Using InChI key merging for these databases would introduce more errors than it resolves.

### **Alternative Strategies for UNII/KEGG/DrugCentral:**
- Use direct cross-database mappings when available
- Rely on other identifier types for merging these databases
- Fix upstream mapping/annotation issues before attempting InChI-based integration

## Database-Specific Merging Policy Summary

Based on the case studies conducted, here are the recommended merging policies for each database prefix:

### ❌ **DO NOT MERGE** (High Error Rate)
- **UNII**: Systematic UNICHEM stereochemistry mapping errors
  - Examples: Formoterol, Camphor cases show incorrect InChI key assignments
  - Pattern: Different stereoisomers incorrectly mapped to same InChI key
  - Error rate: Too high for systematic merging
  
- **KEGG**: Source database annotation inconsistencies  
  - Example: Norgestrel case shows racemic names with enantiomeric structures
  - Pattern: Database contains conflicting structure-name relationships
  - Risk: Propagates annotation errors from source database

- **DrugCentral**: Clear mapping error in single available case
  - Example: One clear mapping error case (Sotorasib/Ibrexafungerp - unrelated drugs)
  - Pattern: Only 1 case total, but it's a definitive UNICHEM mapping error
  - Risk: Even with limited data, the error is severe enough to avoid systematic merging

### ✅ **SAFE TO MERGE** (Reliable Patterns)
- **PUBCHEM**: Generally reliable with acceptable over-conservative splitting
  - Examples: Lysine polymers, Citric acid ionization, Iron oxide commercial names, Teriparatide fragments
  - Pattern: Tends to over-split rather than incorrectly merge different compounds
  - Rationale: Over-conservative splitting is safer than incorrect merging
  
- **CHEBI**: Excellent candidates, especially for ionization states
  - Examples: Systematic zwitterion/neutral form pairs across 5+ cases
  - Pattern: ChEBI maintains detailed chemical distinctions appropriately
  - Systematic approval: All ChEBI ionization state pairs can be auto-merged
  
- **GTOPDB**: Reliable with minor over-conservative isotope splitting
  - Examples: L-Alanine isotopes, Ascorbic acid radiolabel
  - Pattern: Pharmacological research focus leads to isotope variant tracking
  - Rationale: Isotopic variants represent same chemical entity for consolidation

- **DRUGBANK**: Reliable with duplicate entries for same compounds
  - Examples: AZD2066/AZD-2066, Domatinostat/4SC-202, Dextilidine/Tilidine
  - Pattern: Same structure appears twice with different names or research codes
  - Rationale: Database contains legitimate duplicates rather than mapping errors

**Implementation Priority**: Focus InChI-based merging efforts on PUBCHEM, CHEBI, GTOPDB, and DRUGBANK identifiers while developing alternative integration strategies for UNII, KEGG, and DrugCentral databases.

**Case Distribution by Policy:**
- ✅ **Safe to merge**: 49,247 cases (99.4% of total)
  - PUBCHEM: 48,600 cases (98.1%)
  - CHEBI: 579 cases (1.2%) 
  - GTOPDB: 61 cases (0.1%)
  - DRUGBANK: 7 cases (<0.01%)
- ❌ **Do not merge**: 287 cases (0.6% of total)
  - UNII: 234 cases (0.5%)
  - KEGG: 52 cases (0.1%)
  - DrugCentral: 1 case (<0.01%)

## Next Investigation Priorities

1. **Systematic stereochemistry analysis**: How often do D/L isomers get inappropriately merged?
2. **Ionization state handling**: Pattern analysis of neutral vs. zwitterionic form mixing
3. **InChI key consistency**: Cases where same clique contains different InChI keys
4. **Generic vs. specific identifier conflicts**: When broad terms inappropriately capture specific structures
5. **Polymer vs. monomer distinction**: How often are polymers incorrectly grouped with monomers?

### Case Study: INCHIKEY:UCNNJGDEJXIUCC-UHFFFAOYSA-L (Iron Oxide/Magnetite)

This InChI key represents iron oxide compounds with commercially related identifiers showing acceptable merging potential despite non-structural terminology.

**Input Identifiers**: 
- PUBCHEM.COMPOUND:14789, PUBCHEM.COMPOUND:49868115 (from PUBCHEM database)

**Overview**: 2 cliques identified (6 + 20 = 26 total members), **acceptable for merging**.

#### Clique 1: CHEBI:50821 (Iron Black) - **CHEMICAL FOCUS**
- **Clique ID**: CHEBI:50821
- **Primary Label**: "ferrosoferric oxide" (CHEBI:50821)
- **Size**: 6 members
- **Assessment**: ✅ Chemical-focused clique with consistent iron oxide terminology

**Members:**
1. CHEBI:50821 (ferrosoferric oxide)
2. PUBCHEM.COMPOUND:14789 (Iron Black)
3. PUBCHEM.COMPOUND:16211978 (Iron Oxide Black)
4. CAS:120899-48-1
5. CAS:12227-89-3  
6. INCHIKEY:SZVJSHCCFOBDDC-UHFFFAOYSA-N

#### Clique 2: CHEBI:46726 (Magnetite/Ferumoxytol) - **PHARMACEUTICAL/COMMERCIAL FOCUS**
- **Clique ID**: CHEBI:46726
- **Primary Label**: "magnetite" (CHEBI:46726)
- **Size**: 20 members
- **Assessment**: ✅ Mixed chemical and pharmaceutical identifiers - already contains non-structural terms

**Members:**
1. CHEBI:46726 (magnetite)
2. UNII:CLH5FT6412 (FERUMOXYTOL NON-STOICHIOMETRIC MAGNETITE)
3. UNII:G6N3J05W84 (FERUMOXIDES NON-STOICHIOMETRIC MAGNETITE)
4. UNII:XM0M87F357 (FERROSOFERRIC OXIDE)
5. PUBCHEM.COMPOUND:6432052 (Ferumoxides)
6. PUBCHEM.COMPOUND:49868115 (Rienso;Hydroxy(oxo)iron,iron;C 7228;Code 7228;Cytogen;Ferrheme)
7. CHEMBL.COMPOUND:CHEMBL1201867 (FERUMOXYTOL)
8. DRUGBANK:DB06215 (Ferumoxytol)
9. DRUGBANK:DB09508 (Ferumoxides)
10. MESH:C065507 (ferumoxides)
11. MESH:D052203 (Ferrosoferric Oxide)
12. CAS:119683-68-0
13. DrugCentral:5204 (ferumoxytol)
14. INCHIKEY:WTFXARWRTYJXII-UHFFFAOYSA-N
15. UMLS:C0060274 (ferumoxytol)
16. UMLS:C0246249 (ferumoxides)
17. UMLS:C3256111 (ferrosoferric oxide)
18. RXCUI:1310708, RXCUI:473387, RXCUI:72901

#### Analysis: **✅ ACCEPTABLE FOR MERGING**

**Rationale for acceptance:**
1. **Chemical equivalence**: Both cliques refer to iron oxide (Fe₃O₄/magnetite/ferrosoferric oxide)
2. **Already mixed terminology**: Clique 2 already contains commercial names (Rienso, Cytogen, Ferrheme) alongside chemical identifiers
3. **Non-structural contamination precedent**: Both cliques contain non-structural terms, so merging doesn't introduce new problems
4. **Related pharmaceutical context**: Iron oxide nanoparticles used in medical applications (MRI contrast agents, iron supplements)

**Pattern Type**: **Non-structural terminology contamination** - merging acceptable because strict chemical distinction is already lost in both cliques.

**Decision**: ✅ **MERGE RECOMMENDED** - consolidation would improve identifier coverage without compromising chemical specificity since both cliques already contain mixed terminology.

### Case Study: INCHIKEY:BODYFEUFKHPRCK-ZCZMVWJSSA-N (DrugCentral Mapping Error)

This InChI key demonstrates a clear UNICHEM mapping error where two completely different pharmaceutical compounds are incorrectly assigned the same InChI key.

**Input Identifiers**: 
- DrugCentral:5461, DrugCentral:5462 (from DrugCentral database)

**Overview**: 2 cliques identified (14 + 11 = 25 total members), **DO NOT MERGE** - mapping error.

#### Clique 1: CHEBI:178199 (Sotorasib) - **KRAS G12C INHIBITOR**
- **Clique ID**: CHEBI:178199
- **Primary Label**: "sotorasib" (CHEBI:178199)
- **Size**: 14 members
- **Assessment**: ✅ Correct clique for sotorasib (KRAS inhibitor oncology drug)
- **Correct InChI Key**: NXQKSXLFSAEQCZ-SFHVURJKSA-N

**Members:**
1. CHEBI:178199 (sotorasib)
2. UNII:2B2VM6UC8G (SOTORASIB)
3. PUBCHEM.COMPOUND:137278711 (Sotorasib)
4. CHEMBL.COMPOUND:CHEMBL4535757 (SOTORASIB)
5. DRUGBANK:DB15569 (Sotorasib)
6. MESH:C000706028 (sotorasib)
7. CAS:2296729-00-3, CAS:2296729-66-1
8. **DrugCentral:5461 (sotorasib)** ⚠️ *Incorrectly mapped to wrong InChI key*
9. GTOPDB:10678 (sotorasib)
10. HMDB:HMDB0304845 (Sotorasib)
11. **INCHIKEY:NXQKSXLFSAEQCZ-SFHVURJKSA-N** ✅ *Correct InChI key*
12. UMLS:C5418250 (sotorasib)
13. RXCUI:2550714

#### Clique 2: UNII:A92JFM5XNU (Ibrexafungerp) - **ANTIFUNGAL DRUG**
- **Clique ID**: UNII:A92JFM5XNU
- **Primary Label**: "Ibrexafungerp" (UNII:A92JFM5XNU)
- **Size**: 11 members
- **Assessment**: ✅ Correct clique for ibrexafungerp (antifungal drug)
- **Correct InChI Key**: BODYFEUFKHPRCK-ZCZMVWJSSA-N

**Members:**
1. UNII:A92JFM5XNU (IBREXAFUNGERP)
2. PUBCHEM.COMPOUND:46871657 (Ibrexafungerp)
3. CHEMBL.COMPOUND:CHEMBL4297513 (IBREXAFUNGERP)
4. DRUGBANK:DB12471 (Ibrexafungerp)
5. MESH:C569338 (ibrexafungerp)
6. CAS:1207753-03-4
7. **DrugCentral:5462 (ibrexafungerp)** ⚠️ *Incorrectly mapped to wrong InChI key*
8. HMDB:HMDB0304839 (Ibrexafungerp)
9. **INCHIKEY:BODYFEUFKHPRCK-ZCZMVWJSSA-N** ✅ *Correct InChI key*
10. UMLS:C5206403 (ibrexafungerp)
11. RXCUI:2560213

#### Analysis: **❌ DO NOT MERGE - UNICHEM MAPPING ERROR**

**Problem Identified**: 
- **DrugCentral:5461** (sotorasib) is incorrectly mapped to InChI key `BODYFEUFKHPRCK-ZCZMVWJSSA-N` in UNICHEM
- The correct InChI key for sotorasib is `NXQKSXLFSAEQCZ-SFHVURJKSA-N` (as evidenced by the clique membership)
- **DrugCentral:5462** (ibrexafungerp) correctly maps to `BODYFEUFKHPRCK-ZCZMVWJSSA-N`

**Evidence**:
1. **Different therapeutic areas**: Sotorasib (oncology/KRAS inhibitor) vs. Ibrexafungerp (antifungal)
2. **Different chemical structures**: Confirmed by different correct InChI keys in each clique
3. **No structural relationship**: These are completely unrelated pharmaceutical compounds

**Pattern Type**: **UNICHEM database mapping error** - incorrect InChI key assignment for one of the identifiers.

**Decision**: ❌ **DO NOT MERGE** - the cliques are correctly formed, but the UNICHEM mapping data contains an error. The identifiers should not share the same InChI key.

**Recommendation**: Report mapping error to UNICHEM maintainers - DrugCentral:5461 should map to `NXQKSXLFSAEQCZ-SFHVURJKSA-N`, not `BODYFEUFKHPRCK-ZCZMVWJSSA-N`.

### Case Study: INCHIKEY:OGBMKVWORPGQRR-UMXFMPSGSA-N (Teriparatide/Parathyroid Hormone)

This InChI key represents hormone peptides with acceptable merging potential despite over-conservative clique splitting for structurally related compounds.

**Input Identifiers**: 
- PUBCHEM.COMPOUND:16132393, 16133850, 155817470, 91933454, 129631922, 132274287 (from PUBCHEM database)

**Overview**: 5 cliques identified (13 + 1 + 1 + 8 + 1 = 24 total members), **acceptable for merging**.

#### Clique 1: CHEBI:135983 (Teriparatide) - **SYNTHETIC PTH ANALOG**
- **Clique ID**: CHEBI:135983
- **Primary Label**: "teriparatide" (CHEBI:135983)
- **Size**: 13 members
- **Assessment**: ✅ Well-formed clique for teriparatide (synthetic parathyroid hormone 1-34 fragment)

**Members:**
1. CHEBI:135983 (teriparatide)
2. UNII:10T9CSU89I (TERIPARATIDE)
3. PUBCHEM.COMPOUND:16133850 (Parathar)
4. PUBCHEM.COMPOUND:16132393 (CID 16132393)
5. CHEMBL.COMPOUND:CHEMBL1201549 (TERIPARATIDE ACETATE)
6. CHEMBL.COMPOUND:CHEMBL525610 (TERIPARATIDE)
7. DRUGBANK:DB06285 (Teriparatide)
8. MESH:D019379 (Teriparatide)
9. DrugCentral:4514 (teriparatide)
10. GTOPDB:4448 (teriparatide)
11. INCHIKEY:OGBMKVWORPGQRR-UMXFMPSGSA-N
12. UMLS:C0070093 (teriparatide)
13. RXCUI:32915

#### Clique 2: UNII:N19A0T0E5J (Parathyroid Hormone) - **FULL-LENGTH PTH**
- **Clique ID**: UNII:N19A0T0E5J
- **Primary Label**: "Parathyroid Hormone" (UNII:N19A0T0E5J)
- **Size**: 8 members
- **Assessment**: ✅ Well-formed clique for full-length parathyroid hormone (84 amino acids)

**Members:**
1. UNII:N19A0T0E5J (PARATHYROID HORMONE)
2. PUBCHEM.COMPOUND:129631922 (CID 129631922)
3. CHEMBL.COMPOUND:CHEMBL2108078 (PARATHYROID HORMONE)
4. DRUGBANK:DB05829 (Parathyroid hormone)
5. MESH:D010281 (Parathyroid Hormone)
6. DrugCentral:4936 (parathyroid hormone)
7. UMLS:C0030520 (parathyroid hormone)
8. RXCUI:1427222

#### Cliques 3-5: PUBCHEM Singleton Cliques - **ISOLATED VARIANTS**
- **Clique 3**: PUBCHEM.COMPOUND:155817470 (1 member)
- **Clique 4**: PUBCHEM.COMPOUND:91933454 (1 member)  
- **Clique 5**: PUBCHEM.COMPOUND:132274287 (1 member)
- **Assessment**: ⚠️ Likely represent structural variants or formulation differences of PTH/teriparatide

#### Analysis: **✅ ACCEPTABLE FOR MERGING**

**Rationale for acceptance:**
1. **Structural relationship**: Teriparatide is the N-terminal 1-34 fragment of parathyroid hormone
2. **Shared biological activity**: Both compounds activate the same PTH receptor (PTHR1)
3. **Same therapeutic context**: Both used for osteoporosis treatment via PTH signaling
4. **Over-conservative splitting**: Likely represents different salt forms, formulations, or minor structural variants of the same peptide family
5. **Hormone complexity**: Peptide hormones often have multiple representations for the same core structure

**Biochemical Context**:
- **Parathyroid Hormone (PTH)**: Full 84-amino acid hormone regulating calcium homeostasis
- **Teriparatide**: Synthetic recombinant PTH(1-34) fragment with identical biological activity to full PTH
- **Same mechanism**: Both activate adenylyl cyclase via PTHR1 receptor binding

**Pattern Type**: **Over-conservative peptide hormone splitting** - normalization service appropriately distinguishes full hormone from fragment, but PubChem variants likely represent the same chemical entities.

**Decision**: ✅ **MERGE RECOMMENDED** - these compounds represent the same peptide hormone family with shared structure and mechanism. The fragmentation appears to be over-conservative splitting of related hormone variants.

### Pattern Analysis: ChEBI Zwitterion/Neutral Form Splitting

**Cases Reviewed**: 
- INCHIKEY:VZXPDPZARILFQX-BYPYZUCNSA-N (O-acetylserine vs. O-acetyl-L-serine zwitterion)
- INCHIKEY:DTERQYGMUDWYAZ-ZETCQYMHSA-N (N6-acetyllysine vs. acetyllysine zwitterion)
- INCHIKEY:BJBUEDPLEOHJGE-IMJSIDKUSA-N (ChEBI zwitterion/neutral pair)
- INCHIKEY:VTFWFHCECSOPSX-UHFFFAOYSA-N (ChEBI zwitterion/neutral pair)  
- INCHIKEY:RSYYQCDERUOEFI-SNVBAGLBSA-N (ChEBI zwitterion/neutral pair)

**General Pattern**: ChEBI maintains separate database entries for:
1. **Neutral forms** of amino acids and derivatives (larger cliques, ~5-12 members)
2. **Zwitterionic forms** of the same compounds (smaller cliques, typically 2 members)

#### Analysis: **✅ UNIVERSALLY ACCEPTABLE FOR MERGING**

**Rationale for systematic acceptance:**

1. **Chemical equivalence**: Zwitterions and neutral forms represent the same molecule in different ionization states
2. **pH-dependent equilibrium**: These forms interconvert rapidly in aqueous solution based on pH
3. **Identical biological activity**: Both forms have the same metabolic and biological properties
4. **Over-conservative database design**: ChEBI appropriately maintains detailed chemical distinctions, but for practical identifier consolidation, these represent the same chemical entity
5. **Consistent pattern**: All ChEBI zwitterion/neutral splits follow the same systematic approach

**Examples from sample cases:**
- **O-acetylserine** ⇌ **O-acetyl-L-serine zwitterion**: Same amino acid derivative, different protonation states
- **N6-acetyllysine** ⇌ **Acetyllysine zwitterion**: Same lysine modification, different charge states

**Pattern Type**: **ChEBI ionization state over-specification** - systematic database distinction between protonation states of the same chemical entity.

**Decision**: ✅ **SYSTEMATIC MERGE RECOMMENDED** for all ChEBI zwitterion/neutral form pairs sharing the same InChI key.

**Implementation Note**: ChEBI cases involving atoms and simple zwitterions can be automatically approved for merging without individual case-by-case analysis, as they represent well-characterized chemical equilibria rather than distinct chemical entities.

### Case Study: INCHIKEY:CIWBSHSKHKDKBQ-JLAZNSOCSA-N (Radiolabeled Ascorbic Acid)

This InChI key demonstrates isotopic labeling fragmentation where a radiolabeled variant is isolated from the main compound clique.

**Input Identifiers**: 
- GTOPDB:4532, GTOPDB:4781 (from GTOPDB database)

**Overview**: 2 cliques identified (1 + 22 = 23 total members), **acceptable for merging**.

#### Clique 1: GTOPDB:4532 (Radiolabeled) - **SINGLETON ISOTOPE**
- **Clique ID**: GTOPDB:4532
- **Primary Label**: "[14C]ascorbic acid" (GTOPDB:4532)
- **Size**: 1 member (singleton)
- **Assessment**: ⚠️ Isolated radiolabeled version of ascorbic acid

**Members:**
1. GTOPDB:4532 ([14C]ascorbic acid)

#### Clique 2: CHEBI:22652 (Ascorbic Acid) - **MAIN COMPOUND CLIQUE**
- **Clique ID**: CHEBI:22652  
- **Primary Label**: "ascorbic acid" (CHEBI:22652)
- **Size**: 22 members
- **Assessment**: ✅ Well-formed, comprehensive clique for ascorbic acid (Vitamin C)

**Members:**
1. CHEBI:22652 (ascorbic acid)
2. CHEBI:29073 (L-ascorbic acid)
3. UNII:PQ6CK8PD0R (ASCORBIC ACID)
4. PUBCHEM.COMPOUND:54670067 (Ascorbic Acid)
5. CHEMBL.COMPOUND:CHEMBL196 (ASCORBIC ACID)
6. DRUGBANK:DB00126 (Ascorbic acid)
7. MESH:D001205 (Ascorbic Acid)
8. DrugCentral:4072 (ascorbic acid)
9. **GTOPDB:4781 (L-ascorbic acid)** ✅ *Non-labeled version in main clique*
10. HMDB:HMDB0000044 (Ascorbic acid)
11. KEGG.COMPOUND:C00072 (Ascorbate)
12. INCHIKEY:CIWBSHSKHKDKBQ-JLAZNSOCSA-N
13. Multiple CAS numbers, UMLS and RXCUI identifiers

#### Analysis: **✅ ACCEPTABLE FOR MERGING**

**Rationale for acceptance:**
1. **Same chemical structure**: [14C]ascorbic acid is chemically identical to ascorbic acid except for isotopic labeling
2. **Same biological activity**: Carbon-14 labeling doesn't alter the biochemical properties of vitamin C
3. **Research tool vs. compound**: The radiolabeled version is primarily a research tracer, not a distinct therapeutic entity
4. **Over-conservative isotope splitting**: Normalization service appropriately distinguishes isotopic variants, but for practical purposes they represent the same compound
5. **GTOPDB specificity**: GTOPDB maintains both labeled and unlabeled versions for pharmacological research purposes

**Scientific Context**:
- **Ascorbic acid (Vitamin C)**: Essential vitamin and antioxidant
- **[14C]ascorbic acid**: Radiocarbon-labeled version used in metabolic studies and pharmacokinetic research
- **Same InChI key**: Both compounds have identical connectivity and stereochemistry

**Pattern Type**: **Isotopic labeling over-specification** - normalization service splits compounds based on isotopic labels that don't affect biological activity.

**Decision**: ✅ **MERGE RECOMMENDED** - radiolabeled compounds should be consolidated with their parent compounds for identifier unification, as they represent the same chemical entity used for different research applications.

---

*Initial observation: 2025-08-29*  
*Tryptophan case: High-impact problematic example (29 total members)*  
*Lysine case: Acceptable merge example with polymer contamination (28 total members)*  
*Iron oxide case: Acceptable merge with non-structural terminology (26 total members)*  
*DrugCentral error case: UNICHEM mapping error between unrelated drugs (25 total members)*  
*Teriparatide/PTH case: Acceptable merge of related hormone peptides (24 total members)*  
*ChEBI zwitterion pattern: Systematic over-specification of ionization states (5+ cases)*  
*GTOPDB isotope case: Acceptable merge of radiolabeled variants (23 total members)*