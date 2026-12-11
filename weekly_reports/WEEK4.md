# INFLAMM-PAIN

## Weekly Research Report \| Week 4

**Project:** Bioinformatics investigation of molecular mechanisms
associated with inflammatory pain\
**Dataset:** GSE283287 \| NCBI Gene Expression Omnibus\
**Organism:** *Mus musculus*\
**Tissue:** Dorsal root ganglion (DRG)\
**Focus:** STRING protein association network and functional enrichment
of the 25-gene shortlist

## 1. Research Objectives and Rationale

Week 4 focused on examining the functional association network formed by
the fixed 25-gene working shortlist. The objectives were to map the
shortlisted proteins to STRING identifiers, retrieve high-confidence
functional associations, characterise the resulting network and
interpret STRING functional enrichment results.

The analysis was restricted to the same 25 shortlisted proteins. The
candidate set was not expanded during the PPI stage.

## 2. STRING Protein Mapping

The 25 shortlisted mouse proteins were submitted to STRING using the
organism identifier 10090 (*Mus musculus*). All 25 proteins were
successfully mapped, with the returned preferred names corresponding to
the intended candidates.

The mapping table was retained as a record of the identifiers used for
network retrieval.

## 3. Protein Association Network Construction

A STRING functional association network was retrieved using a required
combined score threshold of 700. The resulting network contained 25
nodes and 39 qualifying edges.

The network had a density of 0.13. Seventeen proteins had at least one
qualifying edge within the selected set, while eight proteins were
isolated at the chosen score threshold.

An isolated node indicates that no association involving that protein
passed the selected threshold within this particular 25-protein network.
It does not establish that the protein has no biological interactions in
general.

STRING combined scores integrate evidence from multiple sources. They
should not be interpreted as probabilities of direct physical binding.
The network represents functional associations and may include
relationships supported by co-expression, curated databases,
experiments, text mining and other evidence channels.

## 4. Evidence Channels

The STRING interaction output included evidence-channel scores:

-   **Neighbourhood (nscore):** gene-neighbourhood evidence.
-   **Fusion (fscore):** gene-fusion evidence.
-   **Co-occurrence (pscore):** phylogenetic co-occurrence evidence.
-   **Co-expression (ascore):** co-expression evidence.
-   **Experimental (escore):** experimental evidence.
-   **Database (dscore):** curated database evidence.
-   **Text mining (tscore):** text-mining evidence.

The combined score was considered an integrated functional-association
score rather than a direct measurement of binding affinity or physical
interaction.

## 5. Network Centrality

NetworkX was used to calculate degree, degree centrality and betweenness
centrality for the 25 nodes.

MAPK3 and SRC had the highest degree, each with nine connections and a
degree centrality of 0.375. AKT1, BRAF and MTOR each had seven
connections. SRC had the highest betweenness centrality (0.125),
followed by GRIN1 (0.0882), PRKACA (0.0640), AKT1 (0.0616) and EPHB2
(0.0543).

These measurements describe the topology of the retrieved network.
Degree reflects the number of qualifying connections within this
selected network, while betweenness centrality reflects how frequently a
node lies on shortest paths between other nodes.

Centrality was not interpreted as a direct measure of therapeutic
importance, causal influence or target validity. The values depend on
the selected proteins, the STRING evidence and the score threshold.

## 6. Network Communities

Greedy modularity community detection was applied to the network. The
analysis identified two larger groups and several smaller groups or
singleton nodes.

The first larger community contained EPHA4, EPHB2, FGFR1, GRIN1, NGFR,
NTRK2, RAC1 and SRC. The second contained BRAF, MAP2K1, MAPK3, MTOR,
PRKACA, PTEN and SLC8A3. AKT1 and TGFB1 formed a two-protein community.
The remaining proteins were assigned to singleton communities.

These communities are computational groupings based on the topology of
the selected network. They should not be treated as experimentally
validated complexes or definitive biological pathways.

## 7. STRING Functional Enrichment

STRING functional enrichment results were retrieved for the 25-protein
set. The returned results included 1,866 terms across 15 annotation
categories. The main categories included Process, MPO, KEGG, PMID,
Component, Reactome, WikiPathways and Function.

### 7.1 Biological Process

The Process category contained 810 significant terms at FDR below 0.05.
Recurrent themes included regulation of localization, modulation of
chemical synaptic transmission, regulation of transport, nervous-system
development, regulation of membrane potential, regulation of the MAPK
cascade and regulation of neuron-projection development.

These results were consistent with a shortlist containing proteins
associated with neuronal organisation, synaptic signalling and
intracellular regulation. The large number of related terms also
reflects the hierarchical and overlapping nature of functional
annotations.

### 7.2 KEGG Pathways

The STRING KEGG category contained 144 significant pathways at FDR below
0.05. MAPK signalling was among the strongest results, with 11 proteins
represented (p = 2.48 × 10⁻¹⁴; FDR = 4.72 × 10⁻¹²).

Other relevant results included AMPK signalling, inflammatory mediator
regulation of TRP channels and retrograde endocannabinoid signalling.
Several enriched pathways carried cancer-related labels. These labels
were interpreted as shared pathway annotations and were not taken as
evidence of cancer in the DRG samples.

### 7.3 Reactome Pathways

The Reactome category contained 71 significant pathways at FDR below
0.05. Prominent terms included signal transduction, axon guidance,
intracellular signalling by second messengers, signalling by receptor
tyrosine kinases and negative regulation of the PI3K/AKT network.

### 7.4 Cellular Component and Molecular Function

The Component category contained 82 significant terms. These included
neuron projection, synapse, glutamatergic synapse, cell junction and
plasma-membrane-bounded cell projection.

The Function category contained 38 significant terms, including
growth-factor binding and protein-kinase activator activity.

Component enrichment indicates that the selected proteins are annotated
to these cellular locations or structures in the underlying
knowledgebase. It does not directly demonstrate localisation in the
specific experimental samples.

## 8. Integrated Interpretation

Across the STRING network and enrichment results, three broad themes
were apparent:

1.  **Neuronal and synaptic organisation:** synapse, glutamatergic
    synapse, neuron projection and axon-guidance annotations.
2.  **Neuronal excitability and sensory signalling:** chemical synaptic
    transmission, membrane-potential regulation and TRP-channel-related
    pathway annotations.
3.  **Intracellular signalling:** MAPK, PI3K/AKT, Rap1,
    receptor-tyrosine-kinase and second-messenger signalling.

These themes provide a functional context for the selected candidate
set. They do not establish whether the corresponding processes are
activated or suppressed by CFA treatment.

## 9. Limitations

-   STRING edges represent functional associations and are not all
    direct physical protein-protein interactions.
-   The network is restricted to the selected 25 proteins and the chosen
    combined-score threshold.
-   Isolated nodes may have interactions outside the selected set or
    below the threshold.
-   Centrality values describe network topology and are not measures of
    therapeutic importance.
-   Community detection produces computational modules, not
    experimentally validated complexes.
-   STRING enrichment is based on the selected protein set and STRING's
    annotation background; it is not independent experimental
    validation.
-   Enrichment does not establish pathway activation, inhibition or
    causality in the CFA model.

## 10. Week 4 Outcome

Week 4 completed the STRING-based interaction analysis of the fixed
25-gene shortlist. All 25 proteins were mapped, and the high-confidence
network contained 39 qualifying associations. Network topology,
centrality, community structure and functional enrichment were
characterised.

The analysis highlighted neuronal and synaptic organisation, sensory
signalling and intracellular signalling as recurring functional themes.
These results complete the planned PPI and STRING enrichment stage and
provide additional context for the subsequent target-specific assessment
of docking feasibility.
