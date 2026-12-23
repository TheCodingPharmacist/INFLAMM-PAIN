# Exploratory candidate prioritisation — revision 1

## Scope

This revision implements the specific corrections requested after the independent audit. It uses the same 29-gene union, original CFA input identifiers, existing exact and contains sensitivity result tables, and unchanged Stage 3B statistics. No expression analysis was rerun.

The results are exploratory analyses of author-provided FPKM values. They are not count-based DESeq2/edgeR results and do not independently reproduce the authors’ model. Three biological replicates per group limit power and outlier assessment. The shared eight are robust to the two annotation policies, not independent replication. Bulk DRG does not resolve cell type. Transcript abundance does not establish protein abundance or activity. No candidate gains direct CFA support merely by being significant here, and literature searches are incomplete.

## Pairwise replicate concordance

For each gene, the group mean direction (mean CFA minus mean Naive FPKM) is compared with each of the nine CFA-by-Naive replicate pairs. A pair is concordant if it has the group-mean direction, discordant if it has the opposite direction, and tied if the two values are equal. The descriptive metric is `(concordant + 0.5 × ties) / 9`; it is undefined if group means are equal. Counts sum to nine for each gene. The nine comparisons reuse the same six biological samples and are not nine independent replicates. No p-value is calculated, and the metric is not used to alter significance, policy membership, or tiers.

## Tiering dimensions and decisions

No composite numeric score is used. Expression evidence, literature grade, source biotype/policy robustness, and limitations are shown separately in the complete matrix. The rule remains: primary exploratory follow-up requires FDR significance under both policies and literature grade A/B/C; secondary requires significance under at least one policy and grade A/B/C; other significant candidates remain statistical signals with limited located literature support. Grade E means no relevant source located in the documented search, not no biological function.

### Primary exploratory follow-up

- **Fabp7 (ENSMUSG00000019874):** exact and broader policy significant; lower CFA direction. Grade C. Mouse DRG FABP7-positive glial populations were described after spared nerve injury (PMID 37958541). This is observational/characterisation evidence in a neuropathic model, not CFA. It does not identify the cell source of this bulk DRG expression difference.
- **Nppb (ENSMUSG00000029019):** exact and broader policy significant; higher CFA direction. Grade C. Mouse DRG sensory-neuron NPPB/NPTX2 work in chronic itch includes functional perturbation (PMID 35501343). It supports itch-related sensory biology, not inflammatory pain or CFA. No direct CFA evidence for Nppb was established by this source.

Both remain provisional exploratory follow-up candidates because they combine policy-robust expression signals with candidate-relevant DRG/sensory literature. Neither is independently replicated or directly validated in CFA by the cited evidence.

### Related-evidence alternatives

- **Nptx2:** exact-policy significant; grade C from mouse DRG chronic-itch functional work (PMID 35501343), not CFA pain.
- **Lgals3:** exact-policy significant; grade C. Mouse pSNL/peripheral nerve-injury sensory-neuron evidence includes functional knockout/inhibitor studies (PMID 38190982; PMID 26872020), not CFA. This candidate is not in the shared eight.
- **Dlg2:** broader-policy significant; grade C. The primary mouse PSD-93 knockout paper demonstrates spinal dorsal-horn NMDAR effects and blunted persistent pain after nerve injury or CFA (PMID 12890763; DOI 10.1523/JNEUROSCI.23-17-06703.2003). This supports related pain biology, but is not DRG transcript evidence from GSE283287.

### Statistical signal with limited located support

**Syt2** is broader-policy significant but is now grade D. The prior citation to PMID 36342655 is a commentary/highlight, while PMCID PMC11807727 reports a computational cross-species association. These do not establish candidate-specific peripheral sensory-neuron/CFA evidence. Syt2 therefore no longer meets the literature condition for a secondary tier under the rule above. Other significant genes graded D/E remain in the matrix without being labelled biologically irrelevant.

NOS1 is now grade A based on a primary mouse CFA study (PMID 17395508; DOI 10.1016/j.ejpain.2006.12.008) reporting behavioral effects of nNOS deficiency and CFA-associated DRG CGRP outcomes. It is significant only under the broader annotation policy, so it is a secondary exploratory candidate, not policy-robust. The paper does not validate NOS1 expression estimates or protein activity in this dataset.

## Expression and annotation interpretation

The existing exact policy tests 2,478 filtered genes and yields 15 FDR < 0.05 results. The broader contains policy tests 11,745 and yields 22. Eight are significant under both policies. These are separate tests with different tested universes on the same samples. Exact-versus-composite `trans_type` labels remain unresolved at gene-level because the matching GENCODE GTF is absent. The broader policy is a sensitivity set, not an assertion that every composite label is definitively a protein-coding gene.

The original manually assembled 25-gene list is represented only as a membership field; prior membership did not influence these tiers. The candidate list does not establish druggability, therapeutic effect, causality, cell-type origin, protein-level change, or pathway activation.

## Literature search and limitations

Targeted searches used candidate names with mouse, DRG, sensory neuron, CFA, inflammatory pain, neuropathic pain and itch terms in PubMed and scholarly web search. This is not an exhaustive systematic search; query logs and full source coverage for every grade D/E candidate remain incomplete. The sources and model/tissue boundaries are recorded in the matrix and correction log. Grade E must not be read as proof of no relevant biology.

No GO/KEGG enrichment, PPI analysis or docking evidence was used. No docking or other Stage 5 work was started.
