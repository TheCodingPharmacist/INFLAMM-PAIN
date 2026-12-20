# INFLAMM-PAIN

## Bioinformatics Analysis of CFA-Induced Inflammatory Pain

An exploratory bioinformatics project investigating gene-expression changes, associated molecular pathways and candidate proteins in mouse dorsal root ganglia (DRG) during CFA-induced inflammatory pain.

## Research question

Which protein-coding genes show altered expression in mouse DRG during CFA-induced inflammatory pain compared with naïve controls, and which encoded proteins merit further molecular investigation?

## Dataset

- GEO accession: [GSE283287](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283287)
- Organism: *Mus musculus*
- Tissue: Dorsal root ganglia
- Groups: CFA and naïve
- Biological replicates: 3 per group
- Expression measure: FPKM

## Analysis workflow

### 1. Expression analysis
- Protein-coding gene selection and expression data preparation
- Group-wise expression comparison and fold-change calculations
- PCA, sample correlation, MA plot and expression visualisations
- Descriptive interpretation with the limitations of the small sample size

### 2. Functional annotation and pathway analysis
- Gene Ontology annotation and enrichment
- KEGG annotation and pathway enrichment
- Candidate identification and prioritisation

### 3. Protein characterisation and interaction analysis
- UniProt protein mapping and FASTA sequence retrieval
- AlphaFold structure and confidence assessment
- STRING protein mapping and protein–protein interaction network construction
- Network centrality, community and functional enrichment analyses

### 4. Structural assessment and docking
An eight-protein shortlist was developed for focused biological and structural follow-up:

1. **SCN10A (NaV1.8)**
2. **FGF13**
3. **AKT1**
4. **GRIN1**
5. **TGFB1**
6. **NTRK2**
7. **MTOR**
8. **SLC8A3**

The shortlist was not a commitment to dock all eight proteins. It provided a biologically motivated candidate pool from which a smaller number of structurally interpretable case studies could be selected.

## Why eight candidates, but only two structural case studies?

The eight candidates were retained for broader biological prioritisation because they represent different pain-relevant processes, including sensory-neuron excitability, inflammatory signalling, neurotrophin signalling, glutamatergic signalling and calcium handling.

Detailed structural work was deliberately limited to **AKT1 and SCN10A**. Applying docking to all eight would not automatically produce eight meaningful or equally defensible structural analyses: targets differ in structural coverage, ligandability, binding-site definition, membrane context and availability of suitable experimental complexes. A focused pair allowed deeper sequence, pocket and ligand assessment, more careful validation, and transparent reporting of methodological limitations.

The two structural case studies also produced different validation outcomes:

- **AKT1–capivasertib (human PDB: 4GV1):** successful crystallographic pose recovery, with symmetry-corrected heavy-atom RMSD of **0.440 Å**.
- **SCN10A–A-803467 (human PDB: 7WE4):** unsuccessful crystallographic pose recovery, with symmetry-corrected heavy-atom RMSD of **15.744 Å**. The experimental ligand coordinates were independently verified against the original PDB extraction (0.000 Å PDB–SDF RMSD).

The SCN10A result is reported as a failed redocking validation, not concealed or treated as evidence against SCN10A's biological relevance. The other six shortlisted candidates remain part of the transcriptomic, pathway, PPI and literature-based prioritisation; they were not discarded. MAPK3 was used earlier as a structural benchmark and is not counted among these eight.

## Tools and resources

Python, Pandas, NumPy, Matplotlib, JupyterLab, Biopython, RDKit, Meeko, AutoDock Vina, Ensembl BioMart, g:Profiler, UniProt, AlphaFold, STRING and NetworkX.

## Repository structure

```text
INFLAMM-PAIN/
├── README.md
├── requirements.txt
├── weekly_reports/
│   ├── WEEK3.md
│   ├── WEEK4.md
│   └── WEEK5.md
├── notebooks/
│   ├── 04_PPI_and_STRING_analysis.ipynb
│   └── 05_molecular_docking.ipynb
├── scripts/
│   └── structural_screening_24/
│       ├── inventory.py
│       └── search_experimental_structures.py
├── data/
│   └── processed/
│       ├── expression and sample metadata tables
│       ├── protein_sequences/
│       └── structures/
│           ├── alphafold/
│           ├── pae/
│           ├── AKT1/
│           │   ├── 4GV1.cif
│           │   ├── receptor preparations and docking files
│           │   └── binding-pose visualisation
│           ├── SCN10A/
│           │   ├── 7WE4.cif
│           │   └── receptor preparations and redocking files
│           └── MAPK3 benchmark files
├── results/
│   ├── figures/
│   ├── tables/
│   └── structural_screening_24/
│       ├── experimental_structure_hits.csv
│       ├── experimental_structure_summary.csv
│       ├── structure_search_details.json
│       ├── target_structure_screening.csv
│       └── experimental_structure_search.log
└── references/
    ├── Methodology/
    │   ├── provisional_structural_shortlist_8.md
    │   ├── AKT1_capivasertib_redocking_validation.md
    │   └── SCN10A_A803467_redocking_validation.md
    ├── databases/
    ├── candidate_literature_review.md
    ├── essential_reading_guide.md
    ├── researcher_defence_guide.md
    └── references.bib
```

The structure above highlights the principal project files and structural case-study assets. Individual generated intermediates and notebook outputs are not all enumerated.

## Limitations

- Three biological replicates per group limit statistical power.
- The expression comparisons are exploratory and should not be presented as independently validated differential-expression results.
- Functional enrichment does not establish pathway activation or causality.
- STRING associations are not necessarily direct physical interactions.
- AlphaFold structures are computational predictions.
- Docking scores are not experimental binding affinities; redocking validation is specific to the structure–ligand system and protocol tested.
- The structural case studies use human experimental structures as templates for a mouse-focused biological project. Sequence conservation does not by itself establish full structural or pharmacological equivalence.

## Project status

**Core bioinformatics, candidate-prioritisation and structural-assessment work is complete.** The eight-candidate biological shortlist and the two focused structural case studies have been documented, including both successful and unsuccessful redocking validation outcomes.

The remaining project phase is the **Streamlit application**, which will present the completed analyses through an accessible, reproducible interface. It is a presentation and exploration layer over the completed scientific work, not a substitute for the underlying analysis.

## Accessing the results

- `notebooks/` contains computational workflows, including PPI/STRING analysis and molecular docking.
- `scripts/structural_screening_24/` contains utilities for inventorying targets and searching for experimental structures.
- `weekly_reports/` documents the work completed during each project stage.
- `results/tables/` contains analysis outputs.
- `results/figures/` contains generated visualisations.
- `results/structural_screening_24/` contains the experimental-structure search and screening records.
- `data/processed/structures/AKT1/` and `SCN10A/` contain the structural case-study inputs, receptor preparations, ligand/docking records and associated visualisation.
- `references/Methodology/` contains candidate-selection and structural-validation documentation.
