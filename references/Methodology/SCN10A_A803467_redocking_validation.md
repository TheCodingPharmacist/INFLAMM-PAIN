# SCN10A A-803467 Redocking Validation

## Objective

Redocking was performed to evaluate whether AutoDock Vina could reproduce the experimentally observed binding pose of A-803467 (95T) in human Nav1.8 (SCN10A; PDB: 7WE4).

## Preparation and Docking

- Receptor: Human Nav1.8, PDB 7WE4, chain A
- Ligand: A-803467 (95T), 25 heavy atoms
- Receptor preparation: Meeko
- Docking software: AutoDock Vina 1.2.7
- Exhaustiveness: 32
- Number of poses: 10
- Random seed: 2026
- Best Vina score: **−8.729 kcal/mol**

The ligand's chemical structure and bond orders were reconstructed using the RCSB Chemical Component Dictionary. Its experimental heavy-atom coordinates were retained, and hydrogens were added using RDKit.

## RMSD Validation

The symmetry-corrected heavy-atom RMSD was **15.744 Å**, substantially exceeding the commonly used 2.0 Å redocking threshold.

### Reference structure verification

The reconstructed crystallographic ligand was independently compared with the ligand extracted directly from the original PDB structure.

| Measurement | Result |
|---|---:|
| Crystal PDB–SDF coordinate RMSD | 0.000 Å |
| Crystal ligand heavy atoms | 25 |
| Docked ligand heavy atoms | 25 |

This confirmed that the reconstructed reference ligand retained its original experimental coordinates.

### Docked-pose displacement

Additional coordinate comparisons confirmed substantial displacement between the predicted and experimental ligand poses.

| Measurement | Result |
|---|---:|
| Centroid displacement | 14.707 Å |
| Minimum inter-ligand atom distance | 6.824 Å |
| Mean nearest-atom distance | 8.698 Å |
| Symmetry-corrected heavy-atom RMSD | **15.744 Å** |

The docked ligand was therefore not recovered in its experimentally observed binding orientation.

No coordinate superposition was performed. Both ligand structures were compared directly in the original receptor coordinate frame.

## Conclusion

The symmetry-corrected RMSD of **15.744 Å** exceeds the commonly used 2.0 Å redocking threshold, indicating unsuccessful reproduction of the crystallographic binding pose.

Although AutoDock Vina produced a best predicted affinity of −8.729 kcal/mol, the favourable score did not correspond to successful pose recovery.

**Final verdict: FAIL**

This indicates that the present docking protocol failed to reproduce the experimental A-803467 binding pose in human Nav1.8. It does not invalidate SCN10A as a biological candidate or undermine its independent transcriptomic prioritisation.

## Limitations

- Rigid receptor approximation.
- Protein flexibility and membrane environment were not explicitly modelled.
- Solvent and lipid effects were not explicitly represented.
- Docking scores are not experimental binding affinities.
- Validation applies specifically to the 7WE4–A-803467 redocking system.
- The human experimental structure is used as a structural template for investigating mouse SCN10A, not as a direct representation of the mouse protein.
