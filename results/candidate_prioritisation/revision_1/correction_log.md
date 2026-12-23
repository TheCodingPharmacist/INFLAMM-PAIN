# Stage 4 revision 1 correction log

All original Stage 4 files and all Stage 3B files are preserved unchanged. This directory is a new output destination.

1. Replaced the constant `single_sample_dominance_flag` placeholder with the descriptive `pairwise_concordant`, `pairwise_discordant`, `pairwise_ties`, and `pairwise_replicate_concordance` fields. The calculation uses nine CFA-by-Naive replicate comparisons and the group-mean direction. No p-value or ranking score is calculated.
2. Corrected NOS1 from the prior unsourced grade B to **grade A**, supported by Boettger et al. (2007), PMID 17395508, DOI 10.1016/j.ejpain.2006.12.008. This primary mouse CFA study reports nNOS knockout effects on pain behavior and CFA-associated CGRP changes in DRG neurons. This is direct biological literature evidence, not validation of the GSE283287 FPKM result.
3. Kept DLG2 at **grade C**, but replaced the secondary gene-summary-only evidence with the primary study: PMID 12890763, DOI 10.1523/JNEUROSCI.23-17-06703.2003. Mouse PSD-93 knockout affected dorsal-horn NMDAR function and persistent pain after peripheral nerve injury or CFA. This is spinal dorsal-horn evidence, not DRG-specific transcript evidence.
4. Downgraded SYT2 from **grade C to D**. The prior matrix cited a cross-species computational association and PMID 36342655, which is a commentary/highlight of empathic-pain circuit work, not the primary experiment. These sources do not establish candidate-specific mouse DRG/CFA or conventional nociceptive evidence in this audit.
5. Removed the unexplained PMID 2007671 from NPPB’s evidence record. The verified PMID 35501343 source supports mouse DRG chronic-itch evidence only.
6. Made `scripts/prioritise_candidates.py` resolve the repository root from its own location with `pathlib`, added explicit missing-input errors, added `--output-dir`, and made existing destinations a hard error.
7. Generated revised matrix and candidate tables under this directory only. No candidate set, annotation policy, expression value, significance threshold, or limma result was recalculated or changed.

## Source records for revised grades

- **NOS1 — A:** Boettger MK et al. “Differences in inflammatory pain in nNOS-, iNOS- and eNOS-deficient mice.” *European Journal of Pain* (2007). PMID 17395508; DOI 10.1016/j.ejpain.2006.12.008. Mouse CFA; behavioral and DRG neuronal/CGRP outcomes; genetic functional evidence.
- **DLG2 — C:** Tao Y-X et al. “Impaired NMDA Receptor-Mediated Postsynaptic Function and Blunted NMDA Receptor-Dependent Persistent Pain in Mice Lacking Postsynaptic Density-93 Protein.” *Journal of Neuroscience* (2003). PMID 12890763; DOI 10.1523/JNEUROSCI.23-17-06703.2003. Mouse; spinal dorsal horn; nerve injury and CFA persistent-pain experiments; functional knockout evidence.
- **SYT2 — D:** Xue X et al. “An Empathic Pain-Regulated Neural Circuit.” *Neuroscience Bulletin* (2022). PMID 36342655; DOI 10.1007/s12264-022-00978-8. This is a commentary/highlight, not primary experimental evidence. The cross-species candidate study PMCID PMC11807727 is computational integration. Neither was treated as direct DRG/CFA functional evidence.
