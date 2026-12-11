# INFLAMM-PAIN

## Weekly Research Report \| Week 3

**Project:** Bioinformatics investigation of molecular mechanisms
associated with inflammatory pain\
**Dataset:** GSE283287 \| NCBI Gene Expression Omnibus\
**Organism:** *Mus musculus*\
**Tissue:** Dorsal root ganglion (DRG)\
**Focus:** Protein characterisation of the provisional 25-gene shortlist

## 1. Research Objectives and Rationale

Week 3 moved from gene-level functional interpretation to protein-level
characterisation. The objective was to map the provisional 25-gene
shortlist to reviewed mouse UniProt entries, retrieve the corresponding
protein sequences and obtain predicted three-dimensional structures for
exploratory structural assessment.

The 25-gene shortlist was retained as the fixed working set. The purpose
of this stage was to establish reliable protein identifiers and
structural resources before deciding which targets could support a
defensible molecular docking workflow.

## 2. UniProt Mapping

The 25 shortlisted mouse genes were queried against the UniProt REST API
with the organism restricted to *Mus musculus* (taxon 10090). Search
results were reviewed and filtered to retain exact matches between the
queried gene symbol and the primary gene name in the reviewed UniProt
record.

The initial retrieval returned 452 records. After reviewing the results
and applying the exact primary-gene-symbol filter, 25 reviewed entries
were retained, representing all 25 shortlisted genes. The exact-match
filtering step was important because broad search results could include
related proteins or records in which a queried symbol appeared as an
alternative or associated name.

The resulting mapping table linked each shortlisted gene to a reviewed
UniProt accession and protein record. The reviewed canonical entries
were used for the subsequent sequence retrieval. This procedure did not
constitute an exhaustive analysis of all protein isoforms.

## 3. Protein Sequence Retrieval

FASTA sequences were retrieved from UniProt for the 25 reviewed
accessions. The retrieved sequences were stored together in a
consolidated FASTA file, with a separate metadata table recording the
corresponding protein identifiers and sequence information.

Sequence lengths were compared with the lengths reported by UniProt. All
25 retrieved sequences matched their reported lengths, with no length
mismatches detected.

This check supported the consistency of the sequence retrieval but did
not independently validate protein function, biological activity or the
suitability of a sequence for docking.

## 4. AlphaFold Structure Retrieval

Predicted structural models were retrieved from the AlphaFold Protein
Structure Database for the 25 shortlisted proteins. The available CIF
structures were downloaded and stored in the project structure
directory. A structure inventory was generated to track the availability
and retrieval status of each model.

Predicted structures were treated as computational models rather than
experimentally determined structures. Their availability was considered
a starting point for structural assessment, not proof that a model
represents the biologically relevant conformation or a validated
ligand-binding state.

## 5. Structural Confidence Assessment

AlphaFold confidence information was assessed using per-residue pLDDT
and predicted aligned error (PAE) data where available.

pLDDT describes local confidence in the predicted residue structure.
Higher values generally indicate greater local confidence, while lower
values indicate regions that may be flexible, disordered or uncertain.
pLDDT is not a direct probability that the complete protein structure is
correct and does not establish the validity of a ligand-binding pocket.

PAE describes uncertainty in the relative placement of residues or
regions in the predicted structure. It provides information that is
different from pLDDT: a model may contain locally confident regions
while the relative positioning of those regions remains uncertain.

Confidence summaries and per-protein visualisations were generated to
support inspection of the predicted structures. Whole-protein averages
were not treated as sufficient criteria for accepting or rejecting a
docking target because local confidence and the location of the proposed
binding site are more relevant to a specific docking question.

## 6. Structural Interpretation and Docking Readiness

The structural resources established a starting point for assessing the
docking feasibility of the shortlisted proteins. However, the presence
of an AlphaFold model alone does not establish that a protein has a
suitable small-molecule binding pocket or that the predicted
conformation is appropriate for docking.

The next stage requires target-specific evaluation of domains, known
ligands, experimentally characterised binding sites and relevant
structural evidence. Where possible, experimentally determined
structures and literature-supported binding sites should be preferred.
For targets without a defensible binding-site definition, docking should
not be performed merely because a predicted structure is available.

## 7. Limitations

-   UniProt mapping used reviewed exact primary-gene-symbol matches and
    did not exhaustively examine all isoforms.
-   FASTA length agreement verifies sequence consistency with UniProt
    metadata, not biological activity.
-   AlphaFold structures are predictions and may not represent
    ligand-bound or active conformations.
-   pLDDT and PAE measure different aspects of model confidence and
    cannot independently validate a docking pocket.
-   Structural availability does not guarantee that a protein is
    suitable for small-molecule docking.

## 8. Week 3 Outcome

Week 3 established reviewed UniProt mappings and retrieved protein
sequences and AlphaFold models for all 25 shortlisted genes.
Sequence-length checks showed agreement with UniProt metadata for all 25
proteins. Confidence assessments were compiled to support subsequent
target-specific structural evaluation.

The resulting sequence and structure resources provide the foundation
for the Week 4 interaction-network analysis and the subsequent
evaluation of molecular docking feasibility.
