# AKT1 Capivasertib Redocking Validation

## Objective

Redocking was performed to evaluate whether AutoDock Vina could reproduce the experimentally observed binding pose of capivasertib (0XZ) in human AKT1 (PDB: 4GV1).

## Preparation and Docking

- Receptor: Human AKT1, PDB 4GV1
- Ligand: Capivasertib (0XZ), 30 heavy atoms
- Receptor preparation: Meeko 0.8.0
- Docking software: AutoDock Vina
- Exhaustiveness: 32
- Number of poses: 10
- Random seed: 42
- Best Vina score: **−8.399 kcal/mol**

The ligand's chemical structure and bond orders were reconstructed using the RCSB Chemical Component Dictionary. Its experimental heavy-atom coordinates were retained, and hydrogens were added using RDKit.

## RMSD Validation

The initial heavy-atom RMSD was **3.612 Å**. However, this calculation relied on a single atom correspondence.

Meeko had changed the original ligand atom names during PDBQT conversion, making direct atom-name matching unsuitable.

### Methodological correction

The RMSD calculation was modified using RDKit's `GetSubstructMatches()` with `uniquify=False` and `useChirality=True`.

This allowed enumeration of chemically valid, symmetry-equivalent atom mappings. Four valid mappings were identified, and the minimum unaligned heavy-atom RMSD was selected.

| Measurement | RMSD |
|---|---:|
| Initial atom mapping | 3.612 Å |
| Symmetry-corrected mapping | **0.440 Å** |

No coordinate superposition was performed.

## Conclusion

The symmetry-corrected RMSD of **0.440 Å** is below the commonly used 2.0 Å redocking threshold, indicating successful reproduction of the crystallographic binding pose.

**Final verdict: PASS**

This validates pose recovery for the human AKT1–capivasertib system. It does not independently validate docking predictions for the other shortlisted targets or establish mouse AKT1 structural equivalence.

## Limitations

- Rigid receptor approximation.
- Protein flexibility and solvent effects were not explicitly modelled.
- Docking scores are not experimental binding affinities.
- Validation applies specifically to the 4GV1–capivasertib redocking system.
