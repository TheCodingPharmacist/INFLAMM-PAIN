# References

This directory records the scientific literature, database resources and methodological references used by INFLAMM-PAIN.

## Structure

- `papers/` — project-specific biological literature. Add papers relevant to CFA-induced inflammatory pain, dorsal root ganglia, sensory-neuron biology and the shortlisted proteins as they are reviewed.
- `databases/` — database and resource documentation used to retrieve or annotate project data.
- `methodology/` — methods papers supporting enrichment analysis, protein structure interpretation, interaction networks and molecular docking.
- `references.bib` — BibTeX library for citations used in project documentation and reports.

## Core dataset

The project uses GEO series **GSE283287**, titled *Changes of gene expression in DRG tissue after pathologic pain*. The series contains mouse DRG RNA-seq profiles across several pain models, including CFA and naïve samples. This project analyses the CFA and naïve groups.

Dataset: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283287

Associated publication: Xie et al. (2025), *Histone lactylation regulates DOCK4 to control heat nociception and supports Dynein-mediated Nav1.7 trafficking*, Nature Communications. DOI: https://doi.org/10.1038/s41467-025-62343-3

## Core computational resources

| Resource | Project use | Citation / link |
|---|---|---|
| NCBI GEO | Source expression dataset | GSE283287 |
| Ensembl BioMart | Mouse gene and GO annotation retrieval | https://www.ensembl.org/biomart/martview |
| Gene Ontology | Functional annotation vocabulary | https://geneontology.org/ |
| g:Profiler | GO over-representation analysis | Kolberg et al. (2023), DOI: 10.1093/nar/gkad347 |
| KEGG | Pathway annotation and pathway analysis | https://www.genome.jp/kegg/ |
| UniProtKB | Reviewed mouse protein records and FASTA sequences | https://www.uniprot.org/ |
| AlphaFold Protein Structure Database | Predicted protein structures and confidence data | Varadi et al. (2024); Jumper et al. (2021) |
| STRING | Protein functional association network and enrichment | Szklarczyk et al. (2023), DOI: 10.1093/nar/gkac1000 |
| AutoDock Vina | Planned molecular docking stage | Trott & Olson (2010); Eberhardt et al. (2021) |

## Current scope

The reference library contains scientific publications, database resources and methodological references relevant to the INFLAMM-PAIN project. It supports the biological interpretation of the shortlisted proteins, pathway analysis, protein characterisation and molecular docking workflow.