# Candidate literature review — orientation summary

This file is a short map to the integrated report chapter in `final_candidate_justification.md`; that chapter and `candidate_evidence_matrix.csv` are the authoritative candidate-by-candidate records.

## Project boundary

The fixed set contains 25 protein-coding genes selected for exploratory analysis of mouse DRG GSE283287. The notebook documents 17 genes from a GO-supported pool and eight additional biologically motivated candidates, then hard-codes the final 25. The 53-to-25 procedure cannot be fully reconstructed from saved intermediate outputs. Literature review followed selection and did not generate the original list. The three CFA and three naïve FPKM samples support descriptive comparisons only; no validated formal differential-expression claim is made.

## Evidence summary

- **Strong (2): Scn10a, Fgf13.** Mouse CFA evidence supports NaV1.8 sensory-neuron function (Wu et al., 2016) and FGF13 channel/trafficking mechanisms (Wang et al., 2021). This does not establish transcript changes in GSE283287.
- **Moderate (7): Akt1, Grin1, Tgfb1, Ntrk2, Mtor, Mapk3, Slc8a3.** Sources include AKT pathway results in mouse CFA (Ling et al., 2020), compartment-specific NMDA evidence (Ferrari et al., 2014; Pagadala et al., 2013), TrkB/NTRK2 rat evidence (Lin et al., 2011), TGF-β signalling (Utreras et al., 2012), mTOR phosphorylation after rat CFA (Liang et al., 2013), ERK pathway context after rat periganglionic CFA (Amaya et al., 2009), and rat CFA-related NCX3 trafficking (Scheff and Gold, 2015). These support qualified hypotheses, not equivalent gene-specific validation.
- **Weak (10): Rac1, Prkaca, Braf, Ephb2, Src, Pten, Edn1, Map2k1, Ngfr, Kcnj11.** Most have broad plausibility or indirect/context-specific evidence. Zhao et al. (2010) studies EFNB2 ligand, not EPHB2/EPHA4 receptor function. Lin et al. (2011) supports NTRK2/TrkB, not NGFR. Luu et al. (2019) supports related Kcnj11/KATP questions in mouse spinal nerve ligation, not CFA.
- **Insufficient (6): Ppp3ca, Fgfr1, Epha4, Cplx1, Snapin, Kif5a.** The focused retained collection does not provide adequate candidate-specific inflammatory-pain evidence for these genes.

These ratings concern published pain/DRG evidence only. They are not expression significance, structural confidence or therapeutic-target assessments. Refer to the integrated chapter for evidence details, model differences and limitations.
