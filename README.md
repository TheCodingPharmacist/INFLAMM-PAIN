# INFLAMM-PAIN

## Bioinformatics Analysis of CFA-Induced Inflammatory Pain

### Project Overview
An exploratory bioinformatics project investigating gene-expression changes associated with CFA-induced inflammatory pain in mouse dorsal root ganglia (DRG).

### Research Question
Which protein-coding genes show altered expression in mouse DRG during CFA-induced inflammatory pain compared with naïve controls?

### Dataset
- GEO accession: GSE283287
- Organism: Mus musculus
- Tissue: Dorsal root ganglia
- Groups: CFA and naïve
- Biological replicates: 3 per group
- Expression measure: FPKM

Dataset: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283287

### Week 1: Dataset Exploration and Expression Comparison
- Protein-coding gene selection
- Expression comparison between CFA and naïve groups
- Mean expression and fold-change calculations
- Log2 fold-change distribution
- MA plot and sample-level visualisations
- Individual replicate inspection
- Descriptive gene rankings

### Tools
Python, Pandas, NumPy, Matplotlib and Jupyter Notebook.

### Limitations
- Three biological replicates per group.
- Exploratory descriptive analysis, not validated differential-expression analysis.
- Low baseline expression can produce inflated fold changes.
- Expression changes do not establish causality.

### Project Status
Week 1: Dataset exploration and expression comparison.
Further functional enrichment and network analyses are planned.

### Accessing the results

The `results/tables/` directory contains the complete CSV output tables generated during the Week 1 analysis.

For convenient viewing directly on GitHub, lightweight previews containing the first 100 data rows are available in `results/tables/previews/`.

The preview files are intended for quick inspection. The original CSV files contain the complete results and should be downloaded for full analysis.
