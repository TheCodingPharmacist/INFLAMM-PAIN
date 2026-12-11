# INFLAMM-PAIN

## Bioinformatics Analysis of CFA-Induced Inflammatory Pain

### Project Overview

An exploratory bioinformatics project investigating gene-expression changes and associated molecular pathways in mouse dorsal root ganglia (DRG) during CFA-induced inflammatory pain.

### Research Question

Which protein-coding genes show altered expression in mouse DRG during CFA-induced inflammatory pain compared with naïve controls?

### Dataset
- GEO accession: GSE283287
- Organism: *Mus musculus*
- Tissue: Dorsal root ganglia
- Groups: CFA and naïve
- Biological replicates: 3 per group
- Expression measure: FPKM

Dataset: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283287

### Project Workflow

**Week 1: Dataset Exploration and Expression Analysis**
- Protein-coding gene selection
- Expression comparison and fold-change calculations
- PCA and sample correlation analysis
- MA plot and expression visualisations

**Week 2: Functional Annotation and Pathway Analysis**
- Gene Ontology annotation and enrichment
- KEGG annotation and pathway enrichment
- Candidate identification and prioritisation

**Week 3: Protein Characterisation**
- UniProt protein mapping
- FASTA sequence retrieval
- AlphaFold structure retrieval
- pLDDT and PAE assessment

**Week 4: Protein Interaction Analysis**
- STRING protein mapping
- PPI network construction
- Network centrality and community analysis
- Functional enrichment analysis

### Tools
Python, Pandas, NumPy, Matplotlib, Jupyter Notebook, Ensembl BioMart, g:Profiler, UniProt, AlphaFold, STRING and NetworkX.

### Repository Structure

```text
INFLAMM-PAIN/
├── README.md
├── requirements.txt
├── weekly_reports/
│   ├── WEEK1.md
│   ├── WEEK2.md
│   ├── WEEK3.md
│   └── WEEK4.md
├── notebooks/
│   ├── 00_master_analysis.ipynb
│   ├── 01_data_exploration.ipynb
│   ├── 02_functional_annotation.ipynb
│   ├── 03_protein_characterisation.ipynb
│   └── 04_PPI_and_STRING_analysis.ipynb
├── data/
│   └── processed/
│       ├── expression and sample metadata tables
│       ├── protein_sequences/
│       │   └── shortlisted_mouse_proteins.fasta
│       └── structures/
│           ├── alphafold/    # Predicted protein structures (.cif)
│           └── pae/          # Predicted aligned error data (.json)
├── results/
│   ├── figures/
│   │   ├── alphafold_confidence/
│   │   └── expression, PCA, and PPI visualisations
│   └── tables/
│       ├── previews/
│       ├── expression analysis outputs
│       ├── protein mapping and structural assessments
│       └── STRING interaction and network analysis outputs
├── references/
│   ├── Methodology/
│   │   ├── candidate_prioritisation.md
│   │   ├── final_candidate_justification.md
│   │   ├── final_research_audit.md
│   │   ├── literature_search_log.md
│   │   └── mechanistic_literature_synthesis.md
│   ├── databases/
│   │   ├── INFLAMM-PAIN_literature_database.csv
│   │   └── candidate_evidence_matrix.csv
│   ├── Papers/              # Literature PDFs, when added
│   ├── candidate_literature_review.md
│   ├── essential_reading_guide.md
│   ├── researcher_defence_guide.md
│   ├── references.bib
│   └── README.md
├── dashboard/
├── src/
└── tests/
```

### Limitations
- Three biological replicates per group.
- Exploratory expression analysis, not validated differential-expression analysis.
- Functional enrichment does not establish pathway activation or causality.
- STRING associations are not necessarily direct physical interactions.
- AlphaFold structures are computational predictions.

### Project Status

Weeks 1–4 completed.

Next stage: Target-specific structural evaluation and exploratory molecular docking using AutoDock Vina.

### Accessing the Results

- `notebooks/` contains the computational workflows.
- `weekly_reports/` contains documentation of the work completed each week.
- `results/tables/` contains CSV outputs organised week-wise.
- `results/figures/` contains generated visualisations organised week-wise.
- `data/processed/` contains processed datasets and intermediate files.