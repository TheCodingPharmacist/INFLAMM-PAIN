# INFLAMM-PAIN

## Weekly Research Report | Week 5

**Project:** Bioinformatics investigation of molecular mechanisms associated with inflammatory pain  
**Dataset:** GSE283287 | NCBI Gene Expression Omnibus  
**Organism:** *Mus musculus*  
**Tissue:** Dorsal root ganglion (DRG)  
**Research focus:** Structural assessment, molecular docking validation, candidate prioritisation and project finalisation

---

## 1. Research Objectives

Week 5 focused on completing the structural assessment of two prioritised protein candidates, AKT1 and SCN10A, and consolidating the project's scientific findings.

The primary objectives were:

1. Assess the structural suitability of human experimental protein structures as templates for the mouse-focused investigation.
2. Characterise ligand-binding pockets and evaluate human–mouse sequence conservation.
3. Perform molecular docking and validate predicted poses through crystallographic redocking.
4. Document successful and unsuccessful docking validation outcomes.
5. Finalise the rationale for selecting two structural case studies from the eight-protein candidate shortlist.
6. Update the GitHub repository documentation and prepare the project for its final Streamlit presentation phase.

## 2. Final Structural Candidate Selection

The project had previously identified eight protein-coding genes for further biological investigation:

1. SCN10A
2. FGF13
3. AKT1
4. GRIN1
5. TGFB1
6. NTRK2
7. MTOR
8. SLC8A3

The eight candidates were retained as a broader biological shortlist based on their relevance to sensory-neuron excitability, inflammatory signalling, neurotrophin signalling, glutamatergic signalling and calcium regulation.

However, detailed structural investigation was deliberately restricted to **AKT1 and SCN10A**.

This decision was made to prioritise methodological depth and scientific interpretability rather than perform docking indiscriminately across all eight candidates. Structural coverage, availability of suitable experimental complexes, ligand-binding site definition and biological context differ substantially between proteins.

The remaining six candidates were not discarded. They remain part of the transcriptomic, functional enrichment, protein–protein interaction and literature-based interpretation.

MAPK3 had previously been used as an independent structural benchmark and was not included in the final eight-candidate shortlist.

## 3. AKT1 Structural Assessment and Docking Validation

### 3.1 Experimental structure

The human AKT1 experimental structure, PDB **4GV1**, was selected for structural investigation.

- Protein: Human AKT1
- PDB accession: 4GV1
- Ligand: Capivasertib (0XZ)
- Ligand heavy atoms: 30
- Experimental structure resolution: 1.49 Å

The human AKT1 sequence was compared with mouse AKT1 (UniProt: P31750).

Sequence alignment indicated:

- Sequence identity: 98.48%
- Identical residues in the identified ligand-binding pocket: 23/23
- The five observed substitutions were located away from the ligand-binding site.

These observations supported the use of human 4GV1 as a structural template for investigating mouse AKT1, while recognising that sequence conservation alone does not establish complete structural or pharmacological equivalence.

### 3.2 Ligand preparation

Capivasertib was reconstructed using the RCSB Chemical Component Dictionary.

The ligand's chemical connectivity and bond orders were recovered, experimental heavy-atom coordinates were retained, and hydrogens were added using RDKit.

Receptor preparation was performed using Meeko.

### 3.3 Molecular docking

Docking was performed using AutoDock Vina.

| Parameter | Setting |
|---|---|
| Software | AutoDock Vina |
| Exhaustiveness | 32 |
| Number of poses | 10 |
| Random seed | 42 |
| Best predicted affinity | −8.399 kcal/mol |

### 3.4 Redocking validation

The initial heavy-atom RMSD calculation yielded 3.612 Å. Further investigation showed that relying on a single atom correspondence was unsuitable because atom names had changed during PDBQT conversion.

The calculation was corrected using RDKit's `GetSubstructMatches()` with `uniquify=False` and `useChirality=True`, allowing chemically valid symmetry-equivalent atom mappings to be evaluated.

Four valid mappings were identified. The minimum direct, unaligned heavy-atom RMSD was selected.

| Measurement | RMSD |
|---|---:|
| Initial atom mapping | 3.612 Å |
| Symmetry-corrected mapping | **0.440 Å** |

No coordinate superposition was performed.

### 3.5 Conclusion

The symmetry-corrected RMSD of 0.440 Å was below the commonly used 2.0 Å redocking threshold.

**Final verdict: PASS**

The docking protocol successfully reproduced the crystallographic capivasertib binding pose in the human AKT1 structure.

This validates pose recovery for the specific 4GV1–capivasertib system. It does not independently validate docking predictions for other targets or establish complete mouse AKT1 structural equivalence.

## 4. SCN10A Structural Assessment and Docking Validation

### 4.1 Experimental structure

The human Nav1.8 sodium channel structure, PDB **7WE4**, was selected for structural investigation.

- Protein: Human Nav1.8 (SCN10A)
- PDB accession: 7WE4
- Experimental ligand: A-803467 (95T)
- Experimental structure resolution: 2.7 Å
- Protein chain investigated: Chain A

The structure contains the selective pore blocker A-803467 in the central pore region of Nav1.8.

The human SCN10A sequence (UniProt: Q9Y5Y9) was compared with mouse SCN10A (UniProt: Q6QIY3).

The global sequence alignment indicated approximately 82.40% sequence identity.

### 4.2 Binding-pocket identification

The ligand-binding pocket was identified by selecting protein residues with atoms within 5.0 Å of the crystallographic ligand.

Eighteen pocket residues were identified:

GLN355, ILE381, PHE382, SER385, PHE386, THR1365, LEU1614, PHE1655, THR1658, THR1659, SER1660, ILE1706, SER1709, PHE1710, ILE1712, MET1713, MET1716 and TYR1717.

The preliminary human–mouse pocket comparison indicated:

- Identical residues: 17/18
- One substitution: Methionine to valine
- Pocket identity: 94.44%

The Met-to-Val substitution is conservative in terms of hydrophobic character.

The residue mapping was based on the sequence alignment and PDB residue numbering; the numbering correspondence should be independently confirmed before treating the mapping as definitive.

### 4.3 Receptor preparation

The experimental protein structure was extracted and prepared using Meeko.

The initial preparation attempt using the ProDy-based reader encountered a NumPy compatibility issue. The standard PDB reader was subsequently used.

Sixteen residues with unmatched templates were removed because they were outside the defined docking region. Meeko successfully generated the receptor PDBQT and associated preparation files.

### 4.4 Ligand reconstruction and preparation

A-803467 was reconstructed from the RCSB Chemical Component Dictionary.

The experimental heavy-atom coordinates were transferred to the reconstructed ligand, and hydrogens were added using RDKit.

| Property | Result |
|---|---:|
| Molecular formula | C19H16ClNO4 |
| Molecular weight | 357.08 g/mol |
| Heavy atoms | 25 |
| Hydrogens | 16 |
| Total atoms before PDBQT preparation | 41 |

The ligand was successfully prepared using Meeko.

Non-polar hydrogens were merged into their parent atoms during PDBQT preparation, explaining the lower atom-record count in the resulting file.

### 4.5 Molecular docking

Docking was performed using AutoDock Vina 1.2.7.

| Parameter | Setting |
|---|---|
| Exhaustiveness | 32 |
| Number of poses | 10 |
| Random seed | 2026 |
| CPU threads | 4 |
| Best predicted affinity | −8.729 kcal/mol |

The docking run completed successfully and generated ten predicted binding poses.

### 4.6 Redocking validation

The best-ranked predicted pose was compared with the experimentally observed crystallographic ligand pose.

Symmetry-equivalent atom mappings were evaluated using RDKit.

| Measurement | Result |
|---|---:|
| Crystal ligand heavy atoms | 25 |
| Docked ligand heavy atoms | 25 |
| Equivalent atom mappings | 4 |
| Symmetry-corrected heavy-atom RMSD | **15.744 Å** |

Additional verification was performed to exclude errors in ligand reconstruction.

The original crystallographic ligand extracted from the PDB was compared with the reconstructed SDF ligand.

| Verification | Result |
|---|---:|
| Crystal PDB–SDF coordinate RMSD | 0.000 Å |
| Centroid displacement | 14.707 Å |
| Minimum inter-ligand atom distance | 6.824 Å |
| Mean nearest-atom distance | 8.698 Å |

The original crystal ligand reconstruction was therefore confirmed to preserve its experimental coordinates.

The predicted pose remained substantially displaced from the crystallographic binding pose.

### 4.7 Conclusion

The symmetry-corrected RMSD of 15.744 Å exceeded the commonly used 2.0 Å redocking threshold.

**Final verdict: FAIL**

Although AutoDock Vina produced a favourable predicted affinity of −8.729 kcal/mol, the predicted pose did not reproduce the experimentally observed ligand orientation.

The failure is specific to the docking protocol and the human 7WE4–A-803467 system. It does not invalidate SCN10A as a biologically prioritised candidate.

Importantly, the experimental 7WE4 protein structure remains available for structural visualisation, pocket characterisation and sequence-conservation analysis. The failed redocking result means that the predicted pose cannot be presented as a validated reproduction of the experimental ligand pose.

## 5. Comparative Structural Validation

The two structural case studies produced contrasting redocking outcomes.

| Parameter | AKT1 | SCN10A |
|---|---:|---:|
| Experimental PDB | 4GV1 | 7WE4 |
| Ligand | Capivasertib | A-803467 |
| Best Vina affinity | −8.399 kcal/mol | −8.729 kcal/mol |
| Symmetry-corrected RMSD | 0.440 Å | 15.744 Å |
| Redocking outcome | PASS | FAIL |

The comparison demonstrates why docking scores alone are insufficient to establish successful pose prediction.

AKT1 demonstrated successful crystallographic pose recovery, whereas SCN10A demonstrated that a favourable scoring result can still produce an experimentally inconsistent ligand orientation.

Both outcomes were retained and documented to ensure transparent reporting of computational limitations.

## 6. Scientific Interpretation and Project Scope

The structural investigations were designed to complement the earlier transcriptomic and functional analyses rather than independently establish biological causality.

The eight shortlisted candidates remain relevant to the broader interpretation of CFA-induced inflammatory pain.

Only AKT1 and SCN10A received detailed structural case studies because they provided an opportunity to investigate two distinct protein systems using experimentally determined ligand-bound structures.

The structural work also highlighted several important limitations:

- Human experimental structures were used as templates in a mouse-focused project.
- Sequence conservation does not independently establish structural or pharmacological equivalence.
- Rigid receptor docking does not fully account for protein flexibility.
- Membrane, lipid and solvent effects are particularly relevant to membrane proteins such as Nav1.8.
- Docking scores are not experimental binding affinities.
- Redocking validation applies to the specific protein–ligand structure and computational protocol evaluated.

## 7. GitHub Documentation and Repository Updates

The GitHub repository was updated to reflect the completed scientific scope and structural findings.

Repository: [TheCodingPharmacist/INFLAMM-PAIN](https://github.com/TheCodingPharmacist/INFLAMM-PAIN)

The following documentation was added or updated:

- `README.md`
  - Updated project workflow and status.
  - Explained why eight candidates were retained but only two received detailed structural investigation.
  - Documented the AKT1 and SCN10A redocking outcomes.
  - Identified Streamlit as the remaining presentation phase.

- `references/Methodology/provisional_structural_shortlist_8.md`
  - Updated the structural scope and selection rationale.
  - Clarified the role of the remaining six candidates.

- `references/Methodology/AKT1_capivasertib_redocking_validation.md`
  - Documented successful AKT1 redocking validation.

- `references/Methodology/SCN10A_A803467_redocking_validation.md`
  - Documented unsuccessful SCN10A redocking validation and the independent reference-coordinate checks.

The updated files were verified on GitHub.

## 8. Project Completion and Next Phase

The core scientific analysis and candidate-prioritisation work is considered complete.

The completed project includes:

- Transcriptomic data exploration and expression analysis.
- Quality assessment and sample-level visualisation.
- Gene Ontology and KEGG functional enrichment.
- Protein–protein interaction analysis.
- Candidate prioritisation and literature-based interpretation.
- Structural assessment of AKT1 and SCN10A.
- Molecular docking and crystallographic redocking validation.
- Documentation of methodological limitations and validation outcomes.

The remaining phase is the development of a **Streamlit application** to present the completed scientific work through an interactive interface.

The proposed application will include:

1. Project overview and research question.
2. Transcriptomic landscape and gene-expression explorer.
3. GO and KEGG enrichment explorer.
4. Protein–protein interaction network and candidate prioritisation.
5. AKT1 structural case study.
6. SCN10A structural case study, including its failed redocking validation.
7. Integrated interpretation and limitations.
8. Downloadable figures, tables and processed results.

The Streamlit application will serve as the presentation and exploration layer for the completed analysis. It will not replace the underlying notebooks or the documented computational methodology.

## 9. Overall Week 5 Outcome

Week 5 completed the project's focused structural investigations and consolidated the scientific rationale for the final candidate scope.

The eight-protein shortlist was retained for biological interpretation, while AKT1 and SCN10A were selected for detailed structural case studies. Their contrasting docking validation outcomes were documented transparently.

The core bioinformatics and structural assessment phase is now complete. The project is ready to transition into its final Streamlit development phase.

**Week 5 status: Scientific analysis and documentation complete. Streamlit development pending.**