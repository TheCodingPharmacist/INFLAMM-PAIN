# Provisional eight-candidate shortlist for structural follow-up

**Status:** final biological shortlist; eight candidates were retained for integrated prioritisation, while detailed structural case studies were deliberately limited to AKT1 and SCN10A.

## Selection decision

The eight candidates carried forward from the fixed 25-gene pool are:

1. **Scn10a**
2. **Fgf13**
3. **Akt1**
4. **Grin1**
5. **Tgfb1**
6. **Ntrk2**
7. **Mtor**
8. **Slc8a3**

This shortlist combines the existing literature evidence assessment with relevance to sensory-neuron excitability, inflammatory signalling, neurotrophin signalling and calcium handling. It carries forward the two candidates rated **Strong** and six of the seven rated **Moderate** in `candidate_prioritisation.md`.

**Mapk3 is not included in this new eight** because it has already been used as the project's structural benchmark (human 4QTB / mouse AlphaFold comparison and redocking exercise). It remains a useful comparator, not a forgotten candidate. The seven other Moderate candidates are not being declared biologically irrelevant; this is a practical eight-target worklist.

## Candidate-by-candidate rationale

| Candidate | Why it is carried forward | Evidence boundary | Initial structural lead / concern |
|---|---|---|---|
| **Scn10a (NaV1.8)** | Strong, direct mouse CFA sensory-neuron evidence links NaV1.8 current/excitability to inflammatory pain (Wu et al., 2016). This is a biologically central nociceptor ion channel. | Functional/channel evidence does not establish a significant Scn10a transcript change in GSE283287. | Human cryo-EM structure **7WE4**, 2.70 Å. The entry is a useful experimental Nav1.8 structure, but the exact ligand-bound state and ligand identity must be checked directly in the mmCIF before treating it as an A-803467 redocking template. Membrane-protein preparation, state and mouse-human sequence mapping will matter. |
| **Fgf13 (FGF13/FHF2)** | Strong, direct mouse CFA/DRG evidence: conditional DRG deletion attenuated CFA pain responses; FGF13 regulates microtubules, sodium-channel function and nociceptor excitability (Wang et al., 2021). | FGF13 is an intracellular fibroblast growth factor homologous factor, not a conventional secreted FGF ligand. Literature protein changes do not validate this dataset's transcript contrast. | Human FGF13A/FHF2A crystal structure **3HBW**, 1.90 Å. The known functional surface is a NaV interaction interface; this is not automatically a small-molecule docking pocket. |
| **Akt1 (AKT1)** | CFA DRG studies report increased AKT phosphorylation and effects of AKT inhibition on inflammatory hyperalgesia / sodium-channel upregulation (Ling et al., 2020; related pathway evidence). | This is pathway/activity evidence, not proof of Akt1-isoform-specific transcript change or causality. | Human inhibitor-bound structure **4GV1**, 1.49 Å, with AZD5363/capivasertib; excellent starting point for pocket and mouse-human mapping. |
| **Grin1 (GluN1/NR1)** | NMDARs in sensory neurons and DRG satellite-glial contexts have experimental links to excitability and pain (Ferrari et al., 2014; Pagadala et al., 2013). | NMDAR effects are compartment- and model-dependent; NR1 deletion can itself increase sensory-neuron excitability. Do not simplify this to “more GRIN1 means more pain.” | Human GluN1/GluN2B receptor complex structure **4TLL**, 3.59 Å (Xenopus source/engineered construct). Large membrane complex; chain, ligand site and construct need careful inspection. |
| **Tgfb1 (TGF-β1)** | TGF-β1 signalling connects to Cdk5 activity, TRPV1 phosphorylation and sensory-neuron inflammatory nociceptive signalling (Utreras et al., 2012). | Evidence is for TGF-β signalling and context-dependent effects, not a demonstrated Tgfb1 transcript change or a uniformly pronociceptive effect. | Human TGF-β1 solution NMR structure **1KLC**. A mature cytokine/receptor-interface problem, not an obvious conventional small-molecule docking target. |
| **Ntrk2 (TrkB)** | Rat CFA and DRG-culture work reports increased BDNF/TrkB system components and altered sensory-neuron signalling (Lin et al., 2011). | Related-species evidence; TrkB effects depend on cell, time and context. Do not transfer this evidence to NGFR/p75NTR. | Human TrkB extracellular domain in complex with neurotrophin-4/5: **1HCF**, 2.7 Å. This is an extracellular ligand complex, not by itself a kinase-domain inhibitor structure. |
| **Mtor (mTOR)** | CFA studies report increased phosphorylated mTOR pathway components in DRG and reduced hypersensitivity after pathway inhibition (Liang et al., 2013). | Phosphorylation/activity evidence is not equivalent to Mtor mRNA abundance or pathway activation inferred from this dataset. | Human mTOR/mLST8 kinase structure **4JSV**, 3.50 Å, with nucleotide/metal components. Large multidomain complex and moderate resolution; inspect other inhibitor-bound entries before selecting a receptor. |
| **Slc8a3 (NCX3)** | Rat hindpaw CFA-related work reports changes in NCX activity and NCX3 protein distribution in sensory-afferent/DRG compartments (Scheff & Gold, 2015). Mechanistically relevant to calcium handling. | Related-species and protein-trafficking evidence; it does not establish mouse Slc8a3 transcript change or gene-specific causality in GSE283287. | No exact SLC8A3 experimental structure was confirmed in this rapid pass. Treat as a lower structural-feasibility candidate; investigate NCX-family homologues and AlphaFold before committing. |

## Expression context from GSE283287

All values below are group means from the supplied FPKM table (three CFA and three naïve samples). They are descriptive only; they are **not** validated differential-expression results.

| Gene | CFA mean | Naïve mean | log2 fold change | Original shortlist source |
|---|---:|---:|---:|---|
| Scn10a | 134.357 | 112.887 | +0.251 | Additional biologically motivated candidate |
| Fgf13 | 147.740 | 134.413 | +0.136 | Additional biologically motivated candidate |
| Akt1 | 49.743 | 47.367 | +0.071 | GO-supported top 40 |
| Grin1 | 15.927 | 14.563 | +0.129 | GO-supported top 40 |
| Tgfb1 | 0.843 | 0.823 | +0.035 | GO-supported top 40 |
| Ntrk2 | 11.823 | 11.497 | +0.040 | GO-supported top 40 |
| Mtor | 12.453 | 12.190 | +0.031 | GO-supported top 40 |
| Slc8a3 | 5.050 | 4.913 | +0.040 | Additional biologically motivated candidate |

These small-to-moderate descriptive contrasts were not used as proof of pain relevance. The original notebook does not preserve a reproducible 53-to-25 ranking formula or the decisive GO rank for each GO-supported entry. The literature assessment was performed after the original selection and must not be retroactively described as the original selection rule.

## Final structural scope and rationale

The eight candidates remain part of the broader biological assessment. Detailed structural case studies were limited to **AKT1** and **SCN10A** because the aim was to conduct two interpretable, carefully documented structural investigations rather than apply docking indiscriminately to every candidate. The remaining six candidates (FGF13, GRIN1, TGFB1, NTRK2, MTOR and SLC8A3) remain included in transcriptomic, pathway, PPI and literature-based interpretation; they were not rejected as biologically irrelevant.

The two completed case studies produced distinct validation outcomes:
- **AKT1–capivasertib (4GV1):** successful redocking; symmetry-corrected heavy-atom RMSD **0.440 Å**.
- **SCN10A–A-803467 (7WE4):** unsuccessful redocking; symmetry-corrected heavy-atom RMSD **15.744 Å**. The crystallographic reference ligand reconstruction was independently verified (PDB–SDF RMSD **0.000 Å**).

The SCN10A docking result is reported as a protocol-specific pose-recovery failure. It does not invalidate SCN10A's biological prioritisation. MAPK3 remains the earlier structural benchmark and is outside the eight-candidate shortlist.

## Rapid structural triage: completed scope

For each of the eight, inspect the exact PDB entity and chain, construct boundaries, species, sequence identity and coverage against mouse UniProt, missing residues, mutations, biological assembly, ligand identity and pocket relevance. For membrane proteins and complexes, preserve biologically relevant subunits and membrane context. For human structures, map candidate pocket residues to mouse sequence and report conservation.

Do not treat the PDB leads above as final receptor choices. In particular:
- **Scn10a:** verify channel state, completeness and the A-803467 binding site before considering redocking.
- **Fgf13:** investigate the NaV-binding interface; do not invent a small-molecule pocket.
- **Akt1:** strongest conventional ligand-bound kinase benchmark among this set.
- **Grin1:** inspect the full heteromeric receptor and the exact GluN1 chain/ligand site.
- **Tgfb1:** likely better suited to ligand-receptor interface biology than routine Vina docking.
- **Ntrk2:** distinguish extracellular TrkB ligand-binding domain from intracellular kinase domain.
- **Mtor:** inspect inhibitor-bound structures and domain coverage; 4JSV is not automatically the best docking receptor.
- **Slc8a3:** compare NCX homologues and model confidence; do not call a homologous structure an exact NCX3 structure.

## Evidence and structure references

### Pain / DRG literature
- Wu et al. (2016), CXCL13/CXCR5 and NaV1.8 current in inflammatory pain: https://pmc.ncbi.nlm.nih.gov/articles/PMC5052602/
- Wang et al. (2021), FGF13, microtubules, Na+ channel function and CFA inflammatory pain: https://pmc.ncbi.nlm.nih.gov/articles/PMC8240113/ (doi: 10.1016/j.jare.2020.12.009)
- Ling et al. (2020), AKT pathway evidence in CFA DRG: PMID 23642408, https://pubmed.ncbi.nlm.nih.gov/23642408/
- Ferrari et al. (2014), DRG satellite-glial NMDA receptor context; see existing paper database and bibliography.
- Pagadala et al. (2013), sensory-neuron NR1/NMDAR deletion and excitability: https://pubmed.ncbi.nlm.nih.gov/23946399/
- Utreras et al. (2012), TGF-β1 and Cdk5 activity in primary sensory neurons: https://pmc.ncbi.nlm.nih.gov/articles/PMC3351291/
- Lin et al. (2011), BDNF/TrkB in rat CFA inflammatory pain and DRG: https://pmc.ncbi.nlm.nih.gov/articles/PMC3203068/
- Liang et al. (2013), mTOR pathway phosphorylation after CFA in rat DRG: https://pmc.ncbi.nlm.nih.gov/articles/PMC3653996/
- Scheff & Gold (2015), rat CFA-related NCX/NCX3 evidence: see existing paper database and bibliography (key: `ScheffGold2015NCX3`).

### Experimental structure leads
- SCN10A / NaV1.8: **7WE4**, human, cryo-EM 2.70 Å: https://www.rcsb.org/structure/7WE4. Confirm the specific ligand instance and channel state from the entry/mmCIF before selecting it for redocking.
- FGF13 / FHF2A: **3HBW**, human, X-ray 1.90 Å: https://www.rcsb.org/structure/3HBW
- AKT1: **4GV1**, human, X-ray 1.49 Å, AZD5363-bound: https://www.rcsb.org/structure/4GV1
- GRIN1-containing NMDAR: **4TLL**, X-ray 3.59 Å, GluN1/GluN2B complex: https://www.rcsb.org/structure/4TLL
- TGFB1: **1KLC**, human, solution NMR: https://www.rcsb.org/structure/1KLC
- NTRK2 / TrkB: **1HCF**, human TrkB-d5 with neurotrophin-4/5, X-ray 2.7 Å: https://www.ncbi.nlm.nih.gov/Structure/pdb/1HCF
- MTOR: **4JSV**, human mTOR/mLST8, X-ray 3.50 Å: https://www.rcsb.org/structure/4JSV
- SLC8A3: no exact experimental structure confirmed in this rapid pass.

## Interpretation guardrails

The shortlist is a **working hypothesis for efficient follow-up**, not a claim that these eight are validated therapeutic targets. The source dataset has three samples per group and supplied FPKM values; these contrasts are descriptive. Literature from other species, CFA sites, timepoints, tissues and pain models provides context, not validation of GSE283287. Transcript abundance is not protein abundance, phosphorylation, channel current or activity. AlphaFold confidence is not biological validation. Docking does not prove binding, efficacy or causality.

The structural follow-up decision is complete: AKT1 and SCN10A were selected for detailed case studies. The remaining six candidates are retained for biological interpretation without forced docking.
