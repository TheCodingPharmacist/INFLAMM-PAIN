# INFLAMM-PAIN

## Research question and data

This project explores gene-expression associations with CFA-induced inflammatory pain in mouse (*Mus musculus*) dorsal root ganglia (DRG), using GEO [GSE283287](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283287). The supplied CFA expression file contains FPKM measurements for three CFA and three naïve biological replicates. The measurements are bulk DRG: the current data cannot identify the cell type contributing a signal. Transcript abundance does not establish protein abundance, protein activity, phosphorylation state, causality, or pathway activation.

## Current project status

**Stages 3B, 4 revision 1, and 5 are complete locally as exploratory analyses and documentation.** Their current scripts and outputs are untracked, so they are not included in the current Git index or GitHub branch. Required input data are also ignored/local, so this checkout is not reproducible from a clean clone without separate input setup. These are three distinct states: locally completed, Git-tracked, and reproducible from a clean clone. They do not constitute independent count-based validation. Candidate prioritisation and enrichment are reviewed outputs, not proof of a pain mechanism.

- **Stage 3B:** exploratory limma analysis of supplied FPKM values; no six-sample raw-count DESeq2/edgeR analysis was completed.
- **Stage 4 revision 1:** transparent evidence-graded prioritisation of 29 genes from the two Stage 3B annotation policies. Fabp7 and Nppb are provisional follow-up candidates; the evidence cited for them is from nerve injury and chronic itch, respectively, not direct CFA validation. Nos1 has direct mouse CFA literature evidence but is significant only under the broader policy.
- **Stage 5:** GO and KEGG over-representation analysis (ORA) using policy-specific tested-gene backgrounds. No term/pathway passed BH FDR < 0.05 in any of the eight analyses.
- **Legacy exploratory PPI/STRING analysis:** [`notebooks/04_PPI_and_STRING_analysis.ipynb`](notebooks/04_PPI_and_STRING_analysis.ipynb) and its associated 25-candidate network outputs belong to an earlier project iteration based on the earlier 25-candidate shortlist. That input set predates the accepted Stage 4 revision 1 29-gene evidence framework. The notebook and outputs are retained as historical research records; they do not validate the current 29-gene matrix and are not the revised Stage 6 analysis. **Stage 6 has not started.**
- **Not completed here:** count-based validation, the revised Stage 6 PPI analysis, further docking, and full end-to-end clean execution of every notebook. Existing docking work is historical and does not validate therapeutic efficacy.

## Expression results and caveats

The six sample measurements were transformed as `log2(FPKM + 0.5)`, filtered for expression, and analysed with limma empirical Bayes moderation (`trend=TRUE`, `robust=TRUE`) and Benjamini-Hochberg correction. The contrast is CFA minus naïve. There are three biological replicates per group.

| Annotation policy | Genes before expression filter | Tested genes | FDR < 0.05 | Higher in CFA | Lower in CFA |
|---|---:|---:|---:|---:|---:|
| Exact `protein_coding` | 8,542 | 2,478 | 15 | 3 | 12 |
| `trans_type` contains `protein_coding` | 21,807 | 11,745 | 22 | 8 | 14 |

Eight significant genes are shared by the policies. This is robustness to the annotation inclusion rule on the same six samples, not independent replication. Composite `trans_type` values were not resolved to gene-level biotypes because a matching GENCODE M35 gene annotation was unavailable during the annotation audit. The broader set is therefore a sensitivity analysis, not a definitive protein-coding classification of every composite label. The Stage 3B outputs are exploratory FPKM-based findings; they do not reproduce or validate the original authors’ statistical model, and FPKM does not retain raw count sampling information. Small group sizes limit power and outlier assessment.

See [`results/exploratory_fpkm_limma/`](results/exploratory_fpkm_limma/) and [`results/exploratory_fpkm_limma_biotype_sensitivity/`](results/exploratory_fpkm_limma_biotype_sensitivity/) for the saved tables, plots, and methods.

## Candidate prioritisation

The accepted Stage 4 revision uses the 15 exact-policy and 22 broader-policy significant genes (29 unique genes), preserves source Ensembl IDs, and keeps expression, literature, annotation confidence, and biotype-policy robustness as separate evidence dimensions. The eight shared genes are policy-robust, not independently replicated. The earlier manually selected 25-gene structural shortlist is historical and was not the rule used to select the 29 expression-derived candidates. Membership in the old shortlist does not make a gene statistically significant in Stage 3B.

The candidate evidence matrix, primary and alternative candidate tables, report, and correction log are in [`results/candidate_prioritisation/revision_1/`](results/candidate_prioritisation/revision_1/). Literature grades reflect documented searches and are not claims that unlocated evidence does not exist.

## Stage 5 functional enrichment

The Stage 5 analysis tested exact-policy Higher_CFA and Lower_CFA and broader-policy Higher_CFA and Lower_CFA separately. Each query was the corresponding FDR-significant Stage 3B set. The background was the corresponding tested universe (2,478 exact or 11,745 broader genes), intersected with the annotation universe for each GO domain or KEGG. GO BP, CC, and MF terms were corrected together within each policy/direction family; KEGG pathways were corrected within each matching family. Tests were one-sided hypergeometric over-representation tests.

No GO term and no KEGG pathway passed adjusted p < 0.05 in any of the four policy/direction combinations. This means no tested annotation set showed sufficient over-representation after correction; it does not show that CFA has no biological effects. The exact higher-CFA query has only three genes before mapping and only two represented in each GO domain and one in the source KEGG mapping. Small query sizes constrain power. Annotation coverage also differs between policies and databases.

Outputs, methods, input inventory, and validation are in [`results/functional_enrichment/analysis_1/`](results/functional_enrichment/analysis_1/). That subdirectory was used to preserve a pre-existing partial file at `results/functional_enrichment/input_inventory.csv`; the partial file was left untouched. The KEGG IDs in the source table are unprefixed and its KEGG release is not recorded. Results are labelled `mmu` based on the mouse source dataset, but the prefix cannot be independently confirmed from that file. The local GO table records g:Profiler data version `e114_eg62_p19_9dc92ac8`; retrieval date and evidence-code settings are unavailable. These provenance gaps limit exact database-level reproducibility.

Enrichment is annotation overlap, not pathway activation or a causal mechanism. Bulk DRG cannot resolve cell type, and transcript abundance does not establish protein abundance or function. Related enriched terms can also be redundant; in this analysis none passed the stated FDR threshold.

## Methodological development and audit history

The initial exploratory workflow relied on descriptive group comparisons and a manually assembled candidate list. Legacy tables included weakly expressed or zero-valued rows, and some fold changes could be undefined or infinite. The initial workflow did not provide a defensible tested-gene background for enrichment. Its 25-gene list was partly manually curated and cannot be reconstructed as one reproducible selection algorithm.

Stage 3B added sample-level exploratory testing on the supplied FPKM measurements, transformed and filtered expression, limma empirical Bayes moderation, and BH correction. This improved statistical reporting but did not convert FPKM into count data or remove the limitations of FPKM-based inference. The historical p/q columns supplied with the GEO file were not treated as the independent Stage 3B results. Hnrnpa3 has a strongly uneven replicate pattern (CFA FPKM 18.34, 16.64, 2.54 versus naïve 0.21, 0.11, 0.10). A gene-level pattern is not the same as a sample-level QC outlier; no sample or gene was removed retrospectively on this basis.

Stage 4 replaced the earlier manually assembled selection as the basis for current expression-derived candidate prioritisation. It evaluated all 29 significant genes from both policies and documented literature evidence separately. This does not make the searches exhaustive or the candidates validated.

Stage 5 supersedes the historical enrichment approach by using each significant direction-specific query and its matching expressed/tested-gene background. Historical annotation-rich candidate pools and old enrichment files were not reused as query or background. Stage 5 results remain exploratory and none passed multiple-testing correction.

Important limitations remain: three samples per group; no completed six-sample count-based differential expression validation; unresolved gene-level interpretation of composite biotype labels; incomplete annotation version/provenance; possible notebook execution failures; and no comprehensive automated test suite. The repository should not be described as reproducible end to end until these issues are addressed and clean execution is demonstrated.

## Structural work: scope and validation

The historical structural shortlist (SCN10A, FGF13, AKT1, GRIN1, TGFB1, NTRK2, MTOR, and SLC8A3) is distinct from the 29-gene Stage 4 expression-derived set. Docking was performed as a technical case study, not as evidence that the targets are expression-supported or therapeutically effective.

- Human AKT1–capivasertib redocking (PDB 4GV1): Vina score −8.399 kcal/mol; symmetry-corrected heavy-atom pose RMSD 0.440 Å, a successful pose recovery under the tested protocol.
- Human SCN10A/Nav1.8–A-803467 redocking (PDB 7WE4): Vina score −8.729 kcal/mol; symmetry-corrected heavy-atom RMSD 15.744 Å, an unsuccessful pose recovery. The crystallographic PDB–SDF check was 0.000 Å.

These structures are human experimental templates in a mouse-focused project. The cited validation records do not document a mouse-to-human sequence alignment, structural superposition, or a binding-site conservation analysis. Mouse structural equivalence is therefore not established. A docking score is not an experimental affinity or therapeutic efficacy measurement. The SCN10A pose-recovery failure does not invalidate independent biological literature about SCN10A.

## Reproducibility and repository notes

The Stage 5 analysis is reproducible from the saved Stage 3B sensitivity tables and local annotations using [`scripts/run_functional_enrichment.py`](scripts/run_functional_enrichment.py); use `--output-dir` to write a rerun to a fresh or empty directory because non-empty destinations are protected from overwrite. Saved-output consistency checks can be rerun with [`scripts/validate_functional_enrichment.py`](scripts/validate_functional_enrichment.py). The validation script checks p/q ranges, recomputes BH values, verifies row counts and overlap lists, and audits query genes absent from each mapping; it is not a comprehensive test suite for all project workflows.

`requirements.txt` lists unpinned Python packages (GEOparse, pandas, NumPy, Matplotlib, scikit-learn, JupyterLab, and ipykernel); it is not a fully locked environment. The R expression scripts require `limma`, but the repository does not record its installed version or a complete R environment lock. The Stage 4 prioritisation script has path-independent input resolution and refuses to overwrite an existing output directory; that behavior has not been verified for every project script. Notebook 00 contains saved `NameError` outputs, including undefined `Path`, `GEOparse`, `protein_contains`, and `pca_filtered_df`. Notebooks were not executed as part of Stages 4 or 5, and the repository has no comprehensive test suite. The Salmon index is transcriptome-only (without decoys), and complete six-sample quantification/count-based DE analysis was not completed.

The repository also contains existing app and notebook work. This README does not claim a clean top-to-bottom execution or complete environment reproducibility.

Installation, notebook launch, and script commands are in [`INSTALLATION.md`](INSTALLATION.md). Required input paths and source/provenance gaps are in [`data/README.md`](data/README.md).

## Repository Quality Control

This tracker describes the current local working copy. A file can be present locally without being tracked in Git or available on GitHub. Static checks covered notebook paths, output containment, dependency documentation, and input locations; these checks do not establish clean-clone execution. Stage 6 has not started.

### Repository integrity

- [x] Repository root and structure verified.
- [x] Scientific scripts are present locally; their execution and input locations are documented in this README, `INSTALLATION.md`, and `data/README.md`.
- [x] Stage 3B, Stage 4 revision 1, and Stage 5 output directories are present locally.
- [x] No machine-specific runtime path literals remain in notebook code; old absolute paths remain in preserved saved outputs as historical text.
- [x] Python scripts use repository-relative roots; Stage 4 and Stage 5 output options are constrained to the repository.
- [x] R scripts derive the project root from their own script location and reject a different project root.
- [x] Notebook execution assumptions are documented in `INSTALLATION.md`; each notebook locates the root from the kernel working directory and requires Jupyter to start in the repository or a child directory.
- [x] Streamlit application paths checked; current `app.py` contains no file loading or output-writing paths.
- [x] Notebook kernels change to the discovered repository root; code cells have no remaining `../data`, `../results`, or absolute output paths. Python/R scripts constrain output destinations to the repository.
- [x] `.gitignore` reviewed and extended for local environments, credential file patterns, the incomplete FASTQ area, large reference files, and Salmon outputs.
- [x] No credential-like filenames or likely embedded credential assignments were found in tracked files during this audit.
- [x] Local-only inputs are identified in `data/README.md`; raw GEO data and GO annotations remain ignored/untracked in this working copy.
- [ ] External data acquisition instructions are complete (exact GEO supplementary URLs/checksums and GO annotation retrieval metadata remain unrecorded).

### Scientific workflow status

- [ ] Stage 1 — Repository reconnaissance (no standalone Stage 1 report was found in this checkout).
- [ ] Stage 2 — Dataset and data-availability audit (no standalone Stage 2 report was found in this checkout).
- [x] Stage 3B — Exploratory FPKM expression analysis and QC outputs are present locally; count-based validation is incomplete.
- [x] Stage 4 — Candidate prioritisation revision 1 outputs and script are present locally; they remain untracked.
- [x] Stage 5 — GO/KEGG over-representation outputs and validation are present locally; they remain untracked.
- [ ] Stage 6 — Protein–protein interaction and network analysis.
- [ ] Stage 7 — Final reproducibility and repository audit.

### Research integrity

- [x] FPKM limitations are documented.
- [x] Three biological replicates per group are disclosed.
- [x] No count-based differential-expression validation is claimed.
- [x] Exact and broader biotype policies are distinguished.
- [x] Candidate prioritisation evidence grades and their limits are documented.
- [x] Enrichment is described as annotation over-representation.
- [x] No pathway activation or causal claims are made from ORA.
- [x] Bulk DRG cell-type limitations are documented.
- [x] Transcript findings are distinguished from protein abundance or activity.
- [x] Docking limitations and both pose-validation outcomes are disclosed.
- [x] Human-to-mouse structural mapping limitations are disclosed.

### Reproducibility

- [ ] Required dependency versions are fully pinned (unavailable versions and environment gaps are documented in `INSTALLATION.md`).
- [x] Installation instructions are available, with version limitations stated.
- [x] Notebook, script, and app execution instructions are available; whole-workflow execution is not claimed.
- [ ] Input provenance is fully complete (some URLs, checksums, and annotation retrieval settings were not recorded).
- [x] Expected input locations and output directories for Stages 3B–5 are documented in `data/README.md` and `INSTALLATION.md`.
- [x] Stage 3B QC and Stage 5 result-validation procedures are documented.
- [x] Known limitations are documented, including incomplete FASTQ acquisition, the single existing Salmon quantification, notebook errors, and lack of count-based validation.
- [ ] Stage 3B–5 scripts and outputs have been reviewed and included in Git for publication; they are present locally but currently untracked.
