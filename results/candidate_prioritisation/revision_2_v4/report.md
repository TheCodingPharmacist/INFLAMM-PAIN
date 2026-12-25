# Candidate prioritisation from Stage 3B v4

## Scope and evidence rule

This revision uses the authoritative saved Stage 3B v4 table: 11,749 tested gene-level GENCODE M35 protein-coding IDs, with 22 genes passing BH FDR < 0.05. It does not rerun differential expression. Each candidate’s log2-scale contrast, BH-adjusted p-value, standard error, moderated t-statistic, means, group variability, and six sample values are joined by Ensembl gene ID to the documented revision 1 literature record. See `v4_candidate_evidence_matrix.csv` and `manifest.csv`.

Revision 1 used significance under two `trans_type` inclusion policies and called their shared set policy-robust. That distinction is retired for the current candidate decision because v4 uses a gene-level GENCODE M35 `gene_type` annotation and its own tested universe/BH correction. Revision 1 remains preserved as historical evidence. No weighted score or policy-robustness score is used. Evidence tiers describe literature context separately from expression strength:

- **Tier 1:** v4 FDR-supported expression plus candidate-specific experimental evidence in a mouse CFA pain model. Tissue is stated explicitly because a CFA experiment in spinal dorsal horn is not DRG evidence.
- **Tier 2:** v4 FDR-supported expression plus candidate-relevant evidence in another pain model.
- **Tier 3:** v4 FDR-supported expression plus sensory-neural evidence from a non-pain condition; the candidate is a hypothesis, not a pain-supported target.
- **Expression signal only:** v4 statistical evidence is present, but the documented revision 1 search did not establish sufficiently relevant candidate-specific pain evidence. This is not a claim that the gene has no biological function.

The tiers do not rank genes within a tier. They separate v4 expression support from biological evidence.

## Candidates with the strongest located evidence

### Tier 1

- **Nos1 (ENSMUSG00000029361):** CFA-minus-naïve limma contrast **−1.8313**, BH FDR **0.00816**, mean FPKM 1.453 in CFA and 6.367 in naïve. All three sample values in each group are directionally separated. Boettger et al. (2007; PMID 17395508; DOI 10.1016/j.ejpain.2006.12.008) report mouse CFA behavioral effects of nNOS deficiency and CFA-associated DRG CGRP outcomes. This is direct model/tissue relevance, but it does not validate the v4 FPKM estimate, NOS1 protein amount, or enzyme activity. NOS1 is now a Tier 1 candidate because of its v4 FDR result and direct CFA evidence; the old annotation-policy downgrade no longer applies.
- **Dlg2 (ENSMUSG00000052572):** contrast **+0.7640**, FDR **0.00816**, mean FPKM 3.870 versus 2.073. Tao et al. (2003; PMID 12890763; DOI 10.1523/JNEUROSCI.23-17-06703.2003) studied mouse PSD-93/DLG2 knockout, spinal dorsal-horn NMDAR function, and persistent pain including CFA. This is direct candidate-specific CFA pain-model evidence outside DRG; it does not demonstrate DLG2’s role in these DRG expression samples.

### Tier 2

- **Fabp7 (ENSMUSG00000019874):** contrast **−1.2285**, FDR **0.00816**, mean FPKM 70.683 versus 165.617. The cited mouse DRG study (PMID 37958541) describes FABP7-positive glial populations after spared nerve injury. This supports related neuropathic-model/DRG context but is not CFA evidence and is not independent validation of the v4 measurement.

### Tier 3

- **Nppb (ENSMUSG00000029019):** contrast **+0.7880**, FDR **0.00816**, mean FPKM 16.240 versus 9.193. The cited primary mouse study (PMID 35501343) reports DRG sensory-neuron NPPB work in chronic itch, including functional experiments. It supports sensory biology in an itch model, not CFA inflammatory pain.

The remaining 18 v4-significant genes stay in the evidence matrix as expression-supported exploratory signals. Their presence in this set is not a reason to invent or assume pain mechanisms where the documented literature search did not locate suitable evidence.

## Effect size and replicate patterns

All 22 genes have a consistent direction across the three CFA and three naïve FPKM columns: every CFA value is above every naïve value for positive contrasts, or below every naïve value for negative contrasts. These six observations come from the same dataset and are not independent replication. The across-group ordering is descriptive and does not remove uncertainty about whether each GEO record represents an individual animal.

**Six**, not nine, of the 22 genes have |limma contrast| < 0.5. The 0.5 threshold is a descriptive effect-size reference only; it did not determine FDR significance. The other 16 have absolute contrasts at least 0.5, which still does not make them validated or necessarily biologically large.

**Gm20708** has the largest contrast (+2.1338; FDR 0.01161), but expression is low, especially in naïve samples (mean CFA 2.873 FPKM; mean naïve 0.283). Its naïve values (0.50, 0.13, 0.22) have a high relative CV because the mean is near zero; its CFA values (3.00, 2.80, 2.82) are tightly grouped. The large ratio-like contrast should therefore not dominate candidate interpretation.

Hspa1b (−1.1118), Hspb1 (−0.3889), and Hsph1 (−0.5094) are lower in all CFA samples than all naïve samples. Nr1d1 is also lower (−0.6696). Heat-shock and circadian-associated observations warrant discussion as possible stress-response or timing considerations, but these data do not establish stress or circadian timing as the cause. The GEO metadata does not provide the collection clock time or batch assignment needed to evaluate those explanations.

AKT1 and SCN10A are not v4 FDR-significant: AKT1 adjusted p = 0.5501; SCN10A adjusted p = 0.6034. Their historical biological interest or structural work does not make them current expression-supported candidates.

## Limitations

The starting data are author-provided FPKM measurements analysed with exploratory limma, not raw-count DESeq2/edgeR analysis. There is no independent validation cohort. Three GEO sample records occur per group, but animal-level independence, pooling, per-library animal count, sex, collection timing, and batch assignment are not resolved by the accessible record-level metadata. Bulk DRG does not establish cell of origin. Literature grades and searches inherited from revision 1 are targeted and incomplete. The tiers identify follow-up hypotheses; none of these genes is a validated therapeutic target.
