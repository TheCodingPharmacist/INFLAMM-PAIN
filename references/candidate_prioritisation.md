# Candidate prioritisation

## What these ratings mean

Ratings describe the strength of published evidence for pain/DRG relevance, independently of expression magnitude. They are not a ranking of differential-expression significance, target quality, druggability or therapeutic value. The fixed 25-gene list is retained. All expression contrasts are descriptive (three samples per group); no candidate is called a validated DEG.

The project notebook records 17 candidates from the GO-supported pool and eight additional biologically motivated candidates, then names the final 25 in code. A reproducible score or complete saved 53-to-25 ranking is not available. Literature-based prioritisation was applied after selection and must not be represented as the original selection rule.

## Strong (2): Scn10a, Fgf13

**Evidence available:** mouse CFA sensory-neuron/DRG functional evidence for NaV1.8 current and excitability (Wu et al., 2016), and candidate-specific FGF13 CFA/DRG manipulation and channel/trafficking work (Wang et al., 2021). **Establishes:** comparatively direct biological relevance in inflammatory pain models. **Does not establish:** significant expression change in GSE283287, transcript-to-protein correspondence, or a therapeutic target. These are the best supported exploratory follow-up candidates, with expression validation still required.

## Moderate (7): Akt1, Grin1, Tgfb1, Ntrk2, Mtor, Mapk3, Slc8a3

**Evidence available:** relevant DRG/pain work, but often pathway-, compartment-, species- or model-limited. Examples include rat NMDAR satellite-glia and sensory-neuron studies (Ferrari et al., 2014; Pagadala et al., 2013); TrkB evidence for Ntrk2 (Lin et al., 2011); TGF-β/Cdk5/TRPV1 signalling (Utreras et al., 2012); p-mTOR after rat CFA (Liang et al., 2013); AKT pathway evidence in mouse CFA (Ling et al., 2020); ERK pathway context for Mapk3 (Amaya et al., 2009); and rat CFA-related NCX3 trafficking for Slc8a3 (Scheff and Gold, 2015). **Establishes:** credible mechanisms or pathway links in related experiments. **Does not establish:** gene-specific transcript change in this dataset or uniform causal effects. Suitable for exploratory follow-up, with model and mechanism matched to each gene. In particular, Wei et al. (2024) concerns ORAI1 and is only general calcium context for Slc8a3.

## Weak (10): Rac1, Prkaca, Braf, Ephb2, Src, Pten, Edn1, Map2k1, Ngfr, Kcnj11

**Evidence available:** broad biological plausibility, family/pathway context, nonmatching endpoints, or limited related-model evidence. Zhao et al. (2010) studies EFNB2 ligand biology, not EPHB2/EPHA4 receptors; Lin et al. (2011) supports TrkB/NTRK2, not NGFR. Kcnj11 has mouse SNL evidence (Luu et al., 2019), not CFA. ET-1 work retained for Edn1 is itch-focused (Kido-Nakahara et al., 2014). **Establishes:** reasons the proteins may merit a hypothesis. **Does not establish:** a candidate-specific CFA-DRG mechanism for most, or expression/protein activation in GSE283287. Follow up only if the project’s expression, network or experimental feasibility provides an independent reason.

## Insufficient (6): Ppp3ca, Fgfr1, Epha4, Cplx1, Snapin, Kif5a

**Evidence available:** general protein function or no adequate candidate-specific pain/DRG paper retained in this focused set. **Establishes:** at most biological plausibility. **Does not establish:** involvement in CFA pain, altered expression, or causality. These remain explicitly unsupported by the current curated evidence and should not be promoted as established mechanisms. A targeted primary-literature check or direct experiment would be needed before prioritising them.

## Structural and pharmacological follow-up

AlphaFold predictions for a protein are not evidence of pain biology or ligandability. If structural work continues, first choose candidates with a defensible mechanism and experimental question, then check isoform, local confidence, complexes, membrane/cofactor context and known binding sites. Docking scores do not prove binding or therapeutic action. Strong literature evidence for Scn10a/Fgf13 also does not make either candidate an automatic docking target.
