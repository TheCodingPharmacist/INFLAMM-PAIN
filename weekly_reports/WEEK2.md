# INFLAMM-PAIN

## Weekly Research Report \| Week 2

**Project:** Bioinformatics investigation of molecular mechanisms
associated with inflammatory pain\
**Dataset:** GSE283287 \| NCBI Gene Expression Omnibus\
**Organism:** *Mus musculus*\
**Tissue:** Dorsal root ganglion (DRG)\
**Comparison:** CFA-induced inflammatory pain versus naïve control

## 1. Research Objectives and Rationale

Week 2 focused on functional annotation and pathway-level interpretation
of the protein-coding gene expression groups generated in Week 1. The
principal objectives were to obtain Gene Ontology (GO) annotations,
perform GO over-representation analysis, retrieve KEGG gene-pathway
associations and identify a manageable candidate pool for subsequent
protein-level investigation.

The analysis retained the distinction between expression-direction
groups and statistically validated differentially expressed genes.
Higher-CFA and Lower-CFA lists were defined from group-mean FPKM
differences and were used as exploratory query sets.

## 2. Gene Ontology Annotation Retrieval

GO annotations were retrieved for mouse genes using Ensembl BioMart,
with the dataset `mmusculus_gene_ensembl`. The requested annotation
fields included Ensembl gene identifiers, external gene names, GO
accessions, GO term names and GO namespaces.

Initial BioMart requests encountered HTTP errors when large identifier
lists were submitted. The retrieval strategy was adjusted to obtain a
broader protein-coding annotation set and intersect it locally with the
project gene identifiers. Duplicate gene-GO records were removed during
cleaning.

The cleaned complete annotation dataset contained 340,412 unique gene-GO
associations covering 21,059 genes. This represented 96.57% gene-level
GO accession coverage within the project protein-coding gene set. A
total of 748 genes did not have a GO accession in the cleaned annotation
set.

The annotation records were distributed across the three GO domains:

  GO domain                   Associations   Percentage
  ------------------------- -------------- ------------
  Biological Process (BP)          154,924       45.51%
  Cellular Component (CC)           94,847       27.86%
  Molecular Function (MF)           90,641       26.63%

The mean number of GO annotations per annotated gene was 16.16, with a
median of 11 and a maximum of 264.

## 3. GO Over-Representation Analysis

GO over-representation analysis was performed separately for the
Higher-CFA and Lower-CFA gene lists using g:Profiler. The analysis
included GO:BP, GO:CC and GO:MF. The custom background consisted of the
21,059 project genes with complete GO annotation coverage. The g:SCS
multiple-testing correction method was used with a significance
threshold of 0.05.

The number of significant results was:

  Query group       GO:BP     GO:CC    GO:MF     Total
  ------------- --------- --------- -------- ---------
  Higher CFA          212        69       42       323
  Lower CFA           131        39       18       188
  **Total**       **343**   **108**   **60**   **511**

Higher-CFA enrichment included terms related to synaptic signalling,
chemical synaptic transmission, neuronal development, axonogenesis,
synaptic vesicle cycling, ion and calcium transport, and membrane
potential regulation.

Lower-CFA enrichment included immune-system and immune-effector
processes, alongside additional translation- and synapse-related terms.

GO over-representation analysis tests whether genes associated with a
term are represented more frequently in a query list than expected
relative to the selected background. It is a term-level analysis and
does not constitute gene-level differential-expression testing.
Enrichment does not independently establish pathway activation,
inhibition or causality.

## 4. Interpretation of GO Results

The GO results suggested that the expression-direction groups were
associated with multiple neuronal and synaptic processes, as well as
immune-related annotations. The presence of a term among significant
results was interpreted as statistical over-representation in the query
list, not proof that the corresponding process was functionally
activated or suppressed in the tissue.

GO terms are hierarchically related and frequently share genes.
Consequently, the number of significant terms was not treated as a count
of independent biological mechanisms. Terms significant in one query but
not the other were described as query-specific at the chosen threshold,
not biologically exclusive to that condition.

## 5. KEGG Annotation and Background Definition

KEGG gene-pathway associations were retrieved and cleaned to create a
project-specific mapping. The cleaned annotation set contained 28,664
unique gene-pathway associations, covering 8,191 annotated genes and 311
unique KEGG pathways.

The KEGG over-representation background was defined as the 8,191 genes
that could be assigned to at least one KEGG pathway. This was used
instead of all 21,807 protein-coding genes because genes without KEGG
pathway annotation could not contribute to the pathway-level test.

The 53-gene candidate pool contained 47 genes with at least one KEGG
annotation. Six candidates had no KEGG annotation in the retrieved
mapping.

## 6. KEGG Over-Representation Analysis

Genome-wide KEGG over-representation analysis was performed separately
for the Higher-CFA and Lower-CFA expression-direction groups. The
analysis tested all 311 annotated pathways, including pathways with zero
query overlap. Hypergeometric testing was used, followed by
Benjamini-Hochberg multiple-testing correction.

The analysis returned 56 significant pathways for the Higher-CFA group
and 23 for the Lower-CFA group, for 79 significant pathway results
across the two query groups.

Higher-CFA pathway themes included calcium signalling, glutamatergic,
dopaminergic, cholinergic and GABAergic synapses, second-messenger
signalling, AMPK/mTOR/insulin-related signalling, axon guidance,
neurotrophin signalling, MAPK signalling and chemokine-related pathways.

Lower-CFA pathway themes included ribosome, oxidative phosphorylation,
thermogenesis, lysosome, focal adhesion and cell-cycle-related pathways.
Some pathway labels referred to cancer or viral infection. These labels
were interpreted cautiously because pathway databases reuse signalling
and regulatory genes across disease-labelled pathways; their enrichment
does not indicate cancer or infection in the DRG samples.

Across the significant results, 5,972 pathway-gene associations
represented 2,404 unique genes: 1,212 in the Higher-CFA query and 1,192
in the Lower-CFA query. Repeated representation of genes and overlap
among pathways were considered when interpreting pathway recurrence.

## 7. Candidate Pool Development

A 53-gene candidate pool was assembled to provide a focused set for
subsequent protein-level characterisation. The pool combined 40
GO-supported genes selected using significant-term representation with
13 additional biologically motivated candidates.

The selection was exploratory and judgement-based. GO-term counts were
not treated as independent evidence because related GO terms can be
redundant and annotation density varies between genes. Biological
relevance to sensory-neuron function, inflammatory pain, signalling and
potential protein-level investigation was considered alongside the
annotation results.

The candidate pool contained 50 genes in the Higher-CFA
expression-direction group and three in the Lower-CFA group. The three
Lower-CFA candidates were Lilrb4a, Tnfsf13 and Fer.

A provisional 25-gene working shortlist was subsequently defined for
focused protein characterisation and network analysis. This shortlist
was treated as a working selection rather than a statistically validated
ranking.

## 8. Integration of GO and KEGG Findings

GO and KEGG analyses showed overlapping themes involving synaptic
transmission, calcium signalling, membrane potential, neuronal
development, axonogenesis and axon guidance. These shared themes
provided a functional context for selecting candidates for protein-level
investigation.

The two resources were not considered fully independent evidence because
annotation databases can share underlying biological knowledge and gene
associations. Their convergence was used to guide further investigation
rather than to claim experimental validation.

## 9. Limitations

-   Expression-direction groups were based on group means and were not
    statistically validated DEGs.
-   GO and KEGG enrichment results depend on annotation coverage and the
    chosen background.
-   GO hierarchy and pathway overlap mean that significant terms are not
    independent biological events.
-   Enrichment does not establish activation, inhibition, causality or
    protein activity.
-   Candidate prioritisation was exploratory and requires further
    literature and protein-level assessment.

## 10. Week 2 Outcome

Week 2 produced a cleaned GO annotation resource, GO enrichment results
for both expression-direction groups, a project-specific KEGG annotation
set and KEGG over-representation results. These analyses informed the
construction of a 53-gene candidate pool and a provisional 25-gene
working shortlist.

The selected 25 proteins were carried forward for sequence retrieval,
structural characterisation and interaction-network analysis.
