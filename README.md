# INFLAMM-PAIN

## Research question and data

This project explores gene-expression associations with CFA-induced inflammatory pain in mouse (*Mus musculus*) dorsal root ganglia (DRG), using GEO [GSE283287](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283287). The supplied CFA expression file contains FPKM measurements for three CFA and three naïve biological replicates. The measurements are bulk DRG: the current data cannot identify the cell type contributing a signal. Transcript abundance does not establish protein abundance, protein activity, phosphorylation state, causality, or pathway activation.

## Current project status

**Stage 3B v4, Stage 4 revision 1, and Stage 5 are complete locally as exploratory analyses and documentation.** Stage 3B v4 is the current authoritative expression analysis. Stage 4 revision 1 and Stage 5 remain based on the earlier transcript-label sensitivity analyses and were not regenerated from v4. The Stage 4 revision 1 script and deliverables, and the Stage 5 analysis 1 scripts and files, are tracked historical deliverables. The Stage 3B v4 script and results, and root-level Stage 4 candidate outputs, are untracked local work; other untracked assets also remain in the project. Required input data, including the GENCODE M35 annotation used for v4, are local and not part of a clean clone. Local presence, Git tracking, and clean-clone reproducibility are distinct states. The expression findings are exploratory FPKM results, not independent count-based validation. Candidate prioritisation and enrichment are reviewed outputs, not proof of a pain mechanism.

- **Stage 3B v4:** gene-level GENCODE M35 protein-coding selection and exploratory limma analysis of author-provided FPKM values; 21,582 gene IDs before filtering, 11,749 tested, and 22 passing BH FDR < 0.05 (8 higher and 14 lower in CFA). No six-sample count-based DESeq2/edgeR analysis was completed.
- **Stage 4 revision 1:** transparent evidence-graded prioritisation of 29 genes from the earlier two transcript-label sensitivity policies; it has not been regenerated after Stage 3B v4. Fabp7 and Nppb remain provisional follow-up candidates; cited evidence is from nerve injury and chronic itch, respectively, not direct CFA validation. Nos1 had direct mouse CFA literature evidence in the earlier analysis but was significant only under the broader policy.
- **Stage 5:** GO and KEGG over-representation analysis (ORA) using the earlier policy-specific tested-gene backgrounds. No term/pathway passed BH FDR < 0.05 in any of the eight analyses; these outputs have not been rerun using the v4 gene-level result set.
- **Legacy exploratory PPI/STRING analysis:** [`notebooks/04_PPI_and_STRING_analysis.ipynb`](notebooks/04_PPI_and_STRING_analysis.ipynb) and its associated 25-candidate network outputs belong to an earlier project iteration based on the earlier 25-candidate shortlist. That input set predates the accepted Stage 4 revision 1 29-gene evidence framework. The notebook and outputs are retained as historical research records; they do not validate the current 29-gene matrix and are not the revised Stage 6 analysis. **Stage 6 has not started.**
- **Not completed here:** count-based validation, the revised Stage 6 PPI analysis, further docking, and full end-to-end clean execution of every notebook. Existing docking work is historical and does not validate therapeutic efficacy.

### Raw RNA-seq reprocessing: status and limitations

Raw-read reprocessing was explored as a route to independent quantification and count-based analysis. A GENCODE M35 transcriptome Salmon index was built, and Naive_1 (SRR31567729) was successfully quantified as a feasibility check: 21,966,534 fragments processed, 92.065% mapped, with automatically inferred library type ISR. It is the only sample successfully quantified; its output remains only in the local working copy and is not part of this publication.

Retrieval attempts used the NCBI SRA Toolkit and ENA HTTPS/FTP, including bounded resume and chunked range recovery. Naive_2 Read 1 (SRR31567728) was recovered and passed its exact size, ENA MD5, and gzip checks; it remains outside the repository. Read 2 reached the expected size in a transfer but failed ENA MD5 and gzip CRC validation. Chunked range recovery did not produce a valid chunk. Naive_2 therefore has no validated paired-end FASTQ set or Salmon quantification. The other four samples were not reprocessed. No complete six-sample Salmon matrix or count-based differential-expression analysis was produced. Further FASTQ recovery attempts have been discontinued.

The differential-expression findings reported here come from author-provided GEO FPKM values and the documented exploratory limma workflow. They are not results from a completed Salmon/DESeq2 or edgeR analysis. The [Naive_2 pilot report](references/Methodology/stage3a_naive2_complete_pilot_report.md) and [range-recovery report](references/Methodology/stage3a_naive2_range_recovery_report.md) document the final failed recovery attempts; Stage 3A remains discontinued and incomplete.

## Expression results and caveats

The six sample measurements were transformed as log2(FPKM + 0.5), filtered for expression, and analysed with limma empirical Bayes moderation (trend=TRUE, robust=TRUE) and Benjamini-Hochberg correction. The contrast is CFA minus naïve. There are three biological replicates per group.

The following transcript-label policies are retained as **earlier sensitivity analyses**, not the current primary gene set:

| Earlier annotation policy | Genes before expression filter | Tested genes | FDR < 0.05 | Higher in CFA | Lower in CFA |
|---|---:|---:|---:|---:|---:|
| Exact protein_coding | 8,542 | 2,478 | 15 | 3 | 12 |
| trans_type contains protein_coding | 21,807 | 11,745 | 22 | 8 | 14 |

The current authoritative Stage 3B v4 analysis classifies genes using the GENCODE M35 primary-assembly GTF gene-feature gene_type, selected by exact protein_coding, and maps by Ensembl gene ID. M35 was chosen to align the project's fixed GENCODE M35/GRCm39 reference; it does not reconstruct the original GEO annotation release. Of the 55,401 source gene IDs, 21,582 map to protein-coding gene features; 3,266 unmapped IDs remain unclassified. After filtering for FPKM >= 1 in at least three of six samples, 11,749 genes were tested. Twenty-two passed BH FDR < 0.05: 8 higher and 14 lower in CFA. The earlier broader policy also yielded 22 significant genes, but its tested universe and adjusted p-values differ; the two result sets are not interchangeable.

This is exploratory author-provided FPKM analysis, not count-based DESeq2/edgeR and not an independent reproduction of the authors' statistical model. FPKM does not retain raw count sampling information. Three biological replicates per group limit power and outlier assessment. No sample was excluded based on PCA.

The v4 results are in [results/differential_expression_gene_biotype_v4/](results/differential_expression_gene_biotype_v4/) and the script is [scripts/exploratory_fpkm_limma_gene_biotype.R](scripts/exploratory_fpkm_limma_gene_biotype.R). The [gene-level biotype review](references/Methodology/gene_biotype_review.md) documents the annotation decision; its row-level audit is [results/gene_biotype_review_v1/gene_level_biotype_mapping.csv](results/gene_biotype_review_v1/gene_level_biotype_mapping.csv). The M35 GTF is a separately obtained input, not included here; its source and checksum are documented in [data/README.md](data/README.md). The earlier sensitivity tables, plots, and methods are in [results/exploratory_fpkm_limma/](results/exploratory_fpkm_limma/) and [results/exploratory_fpkm_limma_biotype_sensitivity/](results/exploratory_fpkm_limma_biotype_sensitivity/).

## Candidate prioritisation

Stage 4 revision 1 used the 15 exact-policy and 22 broader-policy significant genes (29 unique genes) from the earlier transcript-label analyses. It preserved source Ensembl IDs and kept expression, literature, annotation confidence, and biotype-policy robustness as separate evidence dimensions. Its candidate tiers were not regenerated after Stage 3B v4, so this remains a provisional prioritisation tied to the earlier sensitivity results. The eight shared genes are policy-robust, not independently replicated. The earlier manually selected 25-gene structural shortlist is historical and was not the rule used to select those 29 expression-derived candidates. Membership in the old shortlist does not make a gene statistically significant in Stage 3B.

The candidate evidence matrix, primary and alternative candidate tables, report, and correction log are in [`results/candidate_prioritisation/revision_1/`](results/candidate_prioritisation/revision_1/). Literature grades reflect documented searches and are not claims that unlocated evidence does not exist.

## Stage 5 functional enrichment

The Stage 5 analysis tested exact-policy Higher_CFA and Lower_CFA and broader-policy Higher_CFA and Lower_CFA separately. Each query was the corresponding FDR-significant Stage 3B set. The background was the corresponding tested universe (2,478 exact or 11,745 broader genes), intersected with the annotation universe for each GO domain or KEGG. GO BP, CC, and MF terms were corrected together within each policy/direction family; KEGG pathways were corrected within each matching family. Tests were one-sided hypergeometric over-representation tests.

No GO term and no KEGG pathway passed adjusted p < 0.05 in any of the four policy/direction combinations. This means no tested annotation set showed sufficient over-representation after correction; it does not show that CFA has no biological effects. The exact higher-CFA query has only three genes before mapping and only two represented in each GO domain and one in the source KEGG mapping. Small query sizes constrain power. Annotation coverage also differs between policies and databases.

Outputs, methods, input inventory, and validation are in [`results/functional_enrichment/analysis_1/`](results/functional_enrichment/analysis_1/). That subdirectory was used to preserve a pre-existing partial file at `results/functional_enrichment/input_inventory.csv`; the partial file was left untouched. The KEGG IDs in the source table are unprefixed and its KEGG release is not recorded. Results are labelled `mmu` based on the mouse source dataset, but the prefix cannot be independently confirmed from that file. The local GO table records g:Profiler data version `e114_eg62_p19_9dc92ac8`; retrieval date and evidence-code settings are unavailable. These provenance gaps limit exact database-level reproducibility.

Enrichment is annotation overlap, not pathway activation or a causal mechanism. Bulk DRG cannot resolve cell type, and transcript abundance does not establish protein abundance or function. Related enriched terms can also be redundant; in this analysis none passed the stated FDR threshold.

## Methodological development and audit history

The initial exploratory workflow relied on descriptive group comparisons and a manually assembled candidate list. Legacy tables included weakly expressed or zero-valued rows, and some fold changes could be undefined or infinite. The initial workflow did not provide a defensible tested-gene background for enrichment. Its 25-gene list was partly manually curated and cannot be reconstructed as one reproducible selection algorithm.

Earlier Stage 3B analyses added sample-level exploratory testing on the supplied FPKM measurements, transformation and expression filtering, limma empirical Bayes moderation, and BH correction. The historical p/q columns supplied with GEO were not treated as the independent results. Stage 3B v4 subsequently used the project GENCODE M35 gene-feature gene_type annotation for the primary protein-coding set; it is the current expression analysis described above. Neither version converts FPKM into count data or removes the limitations of FPKM-based inference. Hnrnpa3 has a strongly uneven replicate pattern (CFA FPKM 18.34, 16.64, 2.54 versus naïve 0.21, 0.11, 0.10). A gene-level pattern is not the same as a sample-level QC outlier; no sample or gene was removed retrospectively on this basis.

Stage 4 revision 1 replaced the earlier manually assembled selection for that revision. It evaluated all 29 significant genes from both earlier transcript-label policies and documented literature evidence separately. It has not been refreshed against Stage 3B v4; this does not make the searches exhaustive or the candidates validated.

Stage 5 revision 1 supersedes the historical enrichment approach for the earlier transcript-label queries by using each direction-specific significant set and its matching expressed/tested-gene background. Historical annotation-rich candidate pools and old enrichment files were not reused as query or background. These Stage 5 outputs have not been rerun using the Stage 3B v4 gene-level set; they remain exploratory, and none passed multiple-testing correction.

Important limitations remain: three samples per group; no completed six-sample count-based differential-expression validation; project-level GENCODE M35 classification rather than the original GEO annotation release, with 3,266 source IDs left unclassified; Stage 4 revision 1 and Stage 5 not regenerated from v4; possible notebook execution failures; and no comprehensive automated test suite. The repository should not be described as reproducible end to end until these issues are addressed and clean execution is demonstrated.

## Structural work: scope and validation

The historical structural shortlist (SCN10A, FGF13, AKT1, GRIN1, TGFB1, NTRK2, MTOR, and SLC8A3) is distinct from the 29-gene Stage 4 expression-derived set. Docking was performed as a technical case study, not as evidence that the targets are expression-supported or therapeutically effective.

- Human AKT1–capivasertib redocking (PDB 4GV1): Vina score −8.399 kcal/mol; symmetry-corrected heavy-atom pose RMSD 0.440 Å, a successful pose recovery under the tested protocol.
- Human SCN10A/Nav1.8–A-803467 redocking (PDB 7WE4): Vina score −8.729 kcal/mol; symmetry-corrected heavy-atom RMSD 15.744 Å, an unsuccessful pose recovery. The crystallographic PDB–SDF check was 0.000 Å.

These structures are human experimental templates in a mouse-focused project. The cited validation records do not document a mouse-to-human sequence alignment, structural superposition, or a binding-site conservation analysis. Mouse structural equivalence is therefore not established. A docking score is not an experimental affinity or therapeutic efficacy measurement. The SCN10A pose-recovery failure does not invalidate independent biological literature about SCN10A.

## Reproducibility and repository notes

The Stage 5 analysis is reproducible from the saved Stage 3B sensitivity tables and local annotations using [`scripts/run_functional_enrichment.py`](scripts/run_functional_enrichment.py); use `--output-dir` to write a rerun to a fresh or empty directory because non-empty destinations are protected from overwrite. Saved-output consistency checks can be rerun with [`scripts/validate_functional_enrichment.py`](scripts/validate_functional_enrichment.py). The validation script checks p/q ranges, recomputes BH values, verifies row counts and overlap lists, and audits query genes absent from each mapping; it is not a comprehensive test suite for all project workflows.

`requirements.txt` lists unpinned Python packages (GEOparse, pandas, NumPy, Matplotlib, scikit-learn, JupyterLab, and ipykernel); it is not a fully locked environment. The R expression scripts require `limma`, but the repository does not record its installed version or a complete R environment lock. The Stage 4 prioritisation script has path-independent input resolution and refuses to overwrite an existing output directory; that behavior has not been verified for every project script. Notebook 00 contains saved `NameError` outputs, including undefined `Path`, `GEOparse`, `protein_contains`, and `pca_filtered_df`. Notebooks were not executed as part of Stages 4 or 5, and the repository has no comprehensive test suite. The Salmon index is transcriptome-only (without decoys), and complete six-sample quantification/count-based DE analysis was not completed. The v4 script depends on the local GENCODE M35 GTF annotation, which is not included in the repository.

The repository retains `app.py` as a historical Streamlit prototype. Dashboard development is discontinued; it is not an active project deliverable and was not tested for this closure. This README does not claim a clean top-to-bottom execution or complete environment reproducibility.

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
- [x] Stage 3B v4 — Author-provided FPKM gene-level analysis and QC outputs are present locally; count-based validation is incomplete.
- [x] Stage 4 — Candidate prioritisation revision 1 outputs and script are present locally and tracked; separate root-level candidate outputs remain untracked.
- [x] Stage 5 — GO/KEGG over-representation analysis 1 outputs and scripts are present locally and tracked; separate local inventory files remain untracked.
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
- [x] The final publication package includes the Stage 3B v4 script, outputs and annotation audit; historical Stage 4 revision 1 and Stage 5 analysis 1 deliverables remain clearly labelled. Root-level Stage 4 outputs and superseded v1–v3 result directories remain local and are not part of this publication. Tracking status does not establish clean-clone reproducibility.
