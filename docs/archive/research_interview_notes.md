# Researcher defence guide

## A. Central argument

This project explores protein-coding gene expression in mouse DRG during CFA-associated inflammatory pain using GEO series GSE283287. The DRG contains primary sensory-neuron cell bodies, including nociceptors, as well as satellite glia and other cell types. That makes it relevant to peripheral pain signalling, but bulk tissue measurements cannot identify which cell type produced a transcript. Protein-coding genes were examined because the workflow also maps proteins, predicts structures and explores functional associations. GO and KEGG annotations helped organize a candidate pool; they do not establish pathway activation. The notebook records 17 final candidates from a GO-supported pool and eight biologically motivated additions, then hard-codes the final 25. The selection cannot be fully reconstructed as a single reproducible ranking from the saved files, so it should be presented as exploratory and partly manually curated. Literature review adds context about what has been tested in pain models. The strongest direct evidence concerns Fgf13 and Scn10a; other candidates have pathway-level, related-model or insufficient evidence. The three-versus-three FPKM comparisons are descriptive and do not establish statistically significant DEGs, protein changes, causality or therapeutic targets. Structural predictions and STRING associations can guide questions but cannot supply those missing biological tests. The review separates direct candidate experiments from related pathways and general protein-function hypotheses.

## B. The 25 candidates in plain language

| Gene | What its protein does | Why it is interesting | Evidence | Main caveat |
|---|---|---|---|---|
| Akt1 | AKT1 (protein kinase Bα). | AKT1 kinase; mouse CFA DRG AKT pathway evidence is not isoform-specific. | Moderate | Level 2–3; expression is descriptive, not a validated DEG. |
| Rac1 | RAC1. | Small GTPase involved in cytoskeletal signalling; no direct candidate-specific pain evidence retained. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Prkaca | PKA catalytic subunit α (PRKACA). | PKA catalytic subunit; general PKA plausibility only in this focused candidate review. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Ppp3ca | Calcineurin catalytic subunit α (PPP3CA). | Calcineurin catalytic subunit; no candidate-specific pain evidence retained. | Insufficient | Level 4; expression is descriptive, not a validated DEG. |
| Grin1 | NMDA receptor subunit GluN1 (GRIN1). | GluN1 is required for NMDA receptors; DRG glial and sensory-neuron findings are compartment dependent. | Moderate | Level 2–3; expression is descriptive, not a validated DEG. |
| Braf | BRAF kinase. | RAF-family kinase; general MAPK context does not validate BRAF in CFA DRG. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Ephb2 | EPHB2 receptor. | Eph receptor; Zhao et al. studied EFNB2 ligand, not EPHB2 receptor. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Src | SRC kinase. | Non-receptor kinase; broad signalling role does not establish a CFA DRG function here. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Tgfb1 | Transforming growth factor β1 (TGF-β1). | Encodes TGF-β1; sensory-neuron signalling evidence is context-dependent and not transcript validation. | Moderate | Level 2–3; expression is descriptive, not a validated DEG. |
| Pten | PTEN phosphatase. | Phosphatase opposing PI3K signalling; no candidate-specific pain evidence retained. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Ntrk2 | TrkB receptor (NTRK2). | TrkB binds BDNF; rat CFA/DRG work provides related-model evidence. | Moderate | Level 2; expression is descriptive, not a validated DEG. |
| Edn1 | Endothelin-1 precursor (EDN1). | Encodes ET-1 precursor; retained direct DRG evidence is itch-focused rather than CFA pain. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Mtor | mTOR kinase. | mTOR kinase; rat CFA DRG phosphorylation is pathway activity, not total Mtor expression. | Moderate | Level 2; expression is descriptive, not a validated DEG. |
| Mapk3 | ERK1 (MAPK3). | Encodes ERK1; inflammatory ERK pathway evidence does not isolate MAPK3. | Moderate | Level 2–3; expression is descriptive, not a validated DEG. |
| Fgfr1 | FGFR1 receptor. | FGF receptor tyrosine kinase; no direct candidate-specific evidence retained. | Insufficient | Level 4; expression is descriptive, not a validated DEG. |
| Map2k1 | MEK1 (MAP2K1). | Encodes MEK1; pathway membership is not candidate-specific validation. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Epha4 | EPHA4 receptor. | Eph receptor; EFNB2 family evidence does not validate EPHA4. | Insufficient | Level 4; expression is descriptive, not a validated DEG. |
| Scn10a | NaV1.8 voltage-gated sodium channel (SCN10A). | NaV1.8 supports sensory-neuron action potentials; mouse CFA functional evidence is direct for the channel. | Strong | Level 1–2; expression is descriptive, not a validated DEG. |
| Fgf13 | FGF13 (FHF2). | Intracellular FHF regulator of microtubules and sodium-channel function; mouse CFA DRG evidence is direct. | Strong | Level 1; expression is descriptive, not a validated DEG. |
| Ngfr | p75 neurotrophin receptor (NGFR/p75NTR). | p75NTR is a neurotrophin receptor; this review did not retain direct CFA/DRG support for this candidate. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Cplx1 | Complexin-1 (CPLX1). | Complexin-1 regulates vesicle release; pain-specific evidence is insufficient here. | Insufficient | Level 4; expression is descriptive, not a validated DEG. |
| Snapin | SNAPIN. | Vesicle-associated trafficking protein; pain-specific evidence is insufficient here. | Insufficient | Level 4; expression is descriptive, not a validated DEG. |
| Kif5a | Kinesin-1 heavy chain 5A (KIF5A). | Kinesin motor for neuronal cargo; pain-specific evidence is insufficient here. | Insufficient | Level 4; expression is descriptive, not a validated DEG. |
| Kcnj11 | Kir6.2 KATP channel subunit (KCNJ11). | Kir6.2 KATP subunit; mouse SNL evidence is related neuropathic evidence, not CFA. | Weak | Level 3; expression is descriptive, not a validated DEG. |
| Slc8a3 | Na+/Ca2+ exchanger 3 (NCX3/SLC8A3). | NCX3 calcium exchanger; rat CFA-related trafficking evidence, not mouse transcript validation. | Moderate | Level 2–3; expression is descriptive, not a validated DEG. |

## C. Likely examiner questions and concise answers

1. **Why did you choose the DRG?** It contains primary sensory-neuron cell bodies that transmit peripheral signals, including nociceptive signals, toward the spinal cord. It also contains glia and other cells, so bulk DRG is a mixed tissue.
2. **Why restrict the analysis to protein-coding genes?** The project’s downstream objectives include protein identification, structure retrieval and protein interaction exploration. This makes the set tractable for those steps, while excluding noncoding RNA biology from the current scope.
3. **Why these 25 candidates?** The notebook records a 53-gene pool and labels the final rows as 17 GO-supported-pool candidates and eight additional biologically motivated candidates. The final 25 are explicitly listed in code.
4. **How reproducible was the selection?** The candidate origins are documented, but the saved files do not preserve a complete score/rank or the intermediate pools needed to reproduce exactly why those 25 were chosen. I describe the set as exploratory and partly manually curated.
5. **Why are the expression results exploratory?** There are three samples per group, supplied FPKM values and descriptive summaries. No validated formal differential-expression test supports calling these candidates significant DEGs.
6. **Why are Fgf13 and Scn10a especially interesting?** Mouse CFA studies provide functional sensory-neuron evidence for NaV1.8 and candidate-specific FGF13 channel/trafficking mechanisms (Wu et al., 2016; Wang et al., 2021). This does not prove transcript change in this dataset.
7. **Why is evidence weaker for some genes?** Some studies concern a related pathway, a different protein in a family, another species or a different pain model. For several candidates this focused library has no candidate-specific CFA/DRG paper.
8. **What is the difference between gene expression and protein activity?** RNA abundance measures transcripts. Protein abundance measures protein amount. Phosphorylation, channel current and enzyme activity measure different properties and cannot be inferred directly from FPKM.
9. **Why use GO, KEGG and STRING?** They organize annotations, pathway membership and functional associations to generate hypotheses. They do not prove activation, direct physical binding or causality in the samples.
10. **What can structure analysis and docking add?** They can help formulate structural hypotheses for a biologically justified protein and binding site. A predicted structure or docking score does not prove binding or therapeutic action.
11. **What do pLDDT and PAE mean?** pLDDT estimates local confidence in the predicted protein structure. PAE estimates uncertainty in the relative placement of residues or domains. They are prediction confidence measures, not evidence that a model is experimentally correct in a biological state.
12. **What does a STRING edge mean?** It indicates a functional association supported by the database evidence channels. It is not necessarily a direct physical protein-protein interaction.
13. **Why use rat or SNL evidence?** Candidate-specific literature is uneven. Such studies can provide related biological context, but their species/model limitations are stated; for example, Luu et al. (2019) is mouse SNL evidence for Kcnj11, not CFA.
14. **What is direct versus indirect evidence?** Direct evidence tests the named protein/gene in a relevant model and tissue. Indirect evidence concerns a related pathway, family member, ligand or different model. The matrix labels these distinctions.
15. **Does a positive mean difference mean a gene is upregulated?** It means the average FPKM was higher in these three CFA samples than in these three naïve samples. Without a suitable statistical analysis and uncertainty estimate, it does not establish a reliable population-level increase.

## D. Key terminology

- **DRG:** dorsal root ganglion; a cluster of sensory-neuron cell bodies beside the spinal cord.
- **Nociceptor:** sensory neuron that responds to potentially damaging stimuli.
- **CFA:** complete Freund’s adjuvant, used to induce experimental inflammation.
- **FPKM:** fragments per kilobase of transcript per million mapped reads; a normalized RNA-sequencing abundance measure.
- **Fold change:** ratio between group means; here CFA mean divided by naïve mean.
- **Log2 fold change:** base-2 logarithm of the fold change; zero means equal means, positive means a larger CFA mean, negative a smaller one.
- **GO over-representation analysis:** tests whether selected genes occur in GO categories more often than expected against a chosen background; it does not show pathway activity.
- **KEGG enrichment:** tests overlap with curated pathway gene sets; it does not show that a pathway is activated or inhibited.
- **PPI:** protein-protein interaction; for STRING, edges may represent functional association rather than direct binding.
- **pLDDT:** predicted local structural confidence score.
- **PAE:** predicted aligned error; uncertainty in relative residue/domain placement.
- **Peripheral sensitisation:** increased responsiveness of peripheral sensory pathways after a stimulus such as inflammation.
- **Phosphorylation:** addition of a phosphate group to a protein; it can alter activity but is not measured by transcript abundance.
- **Molecular docking:** computational placement/scoring of a molecule in a protein model; a score is not experimental proof of binding.

## E. Limitations to remember

- A higher group mean is not automatically a significant DEG.
- Literature-supported protein function does not validate expression change in GSE283287.
- Pathway enrichment does not prove pathway activation.
- A STRING association is not necessarily direct physical binding.
- A predicted structure is not an experimental structure.
- A docking score is not proof of binding, efficacy or therapeutic effect.
- Rat, mouse, CFA, SNL, culture and different anatomical sites/timepoints are not interchangeable.
- Bulk DRG cannot assign a change to neurons, satellite glia or another cell population.
- The original 53-to-25 shortlist cannot be fully reproduced from the saved selection outputs.
- The literature ratings describe evidence strength only; they do not represent expression significance or drug-target validation.