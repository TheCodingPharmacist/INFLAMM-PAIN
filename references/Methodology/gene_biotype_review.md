# Gene-level biotype review for GSE283287

**Status:** this read-only annotation investigation preceded Stage 3B v4. No statistical analysis was rerun within this audit and no existing gene lists or results were changed at that time. The later Stage 3B v4 analysis applied the recommended gene-level GENCODE M35 definition in a separate analysis.

## Recommendation

The later Stage 3B v4 analysis applies the recommended **GENCODE M35 gene-feature `gene_type == "protein_coding"`**, joined by Ensembl gene ID. The exact and contains policies on GEO `trans_type` remain historical sensitivity analyses; they are not the current primary definition. The v4 analysis uses a new tested-gene universe and BH correction, so its results must not be treated as a relabelling of the earlier p-values.

The mapping is sufficiently complete to justify this definition for a carefully labelled reanalysis: 52,135/55,401 (94.1%) source gene IDs map to a GENCODE M35 gene record. It is **not** sufficient to retroactively relabel the existing p-values: changing the gene universe changes the tested set and BH correction, and the original FPKM annotation release could not be established from the available study metadata.

## Inputs and provenance

- Source expression table: `data/raw/GSE283287_CFA-FPKM.csv.csv.gz` (GEO supplementary file for GSE283287).
- GEO record: GSE283287, “Changes of gene expression in DRG tissue after pathologic pain”; the GEO page links the series to Xie et al., *Nature Communications* (2025), DOI `10.1038/s41467-025-62343-3`.
- Gene annotation: comprehensive primary-assembly GENCODE mouse **M35** GTF, retrieved 2026-12-23 from `https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M35/gencode.vM35.primary_assembly.annotation.gtf.gz`. The downloaded file passed `gzip -t`; it was kept in temporary storage and is not a repository asset.
- Release basis: GENCODE M35 is a GRCm39 annotation and corresponds to Ensembl release 112. M35 was selected because the project’s existing transcript reference and Salmon index are GENCODE M35 / GRCm39. This is a coherent annotation for auditing the project reference, **not** evidence that the study authors used M35 or GRCm39.
- Original study annotation: not established. GEO family metadata repeats both a description of mapping to “mm8 whole genome using bowtie v0.12.2” and a separate “HISAT version 2.0” entry. The entries do not document a GENCODE/Ensembl annotation release and are not sufficient to resolve the discrepancy. The paper and GEO information reviewed did not identify a release that could be matched to the FPKM table.

## What the GEO columns represent

The source table contains 55,401 rows and 55,401 unique Ensembl gene IDs (no duplicate IDs). Each row has a gene ID and gene name, while `transcript_id` contains semicolon-separated transcript accessions and `trans_type` contains semicolon-separated transcript biotype labels. Thus, the table is arranged one row per gene but `trans_type` is a collection of transcript-level labels, not a single gene-level `gene_type`.

This interpretation is supported by direct transcript-ID matching to M35: 52,118 source rows had at least one listed transcript ID matching a transcript assigned to that source gene in the M35 GTF. In 33,771 rows, the set of source `trans_type` labels matched the set of matched M35 transcript biotypes after excluding the M35-specific `protein_coding_CDS_not_defined` label; 18,347 mapped rows had different type sets. Differences are consistent with release or transcript-set differences and prevent treating `trans_type` as a stable gene biotype. The decisive distinction is that GENCODE records `gene_type` on gene features and `transcript_type` on transcript features.

For example, `ENSMUSG00000029361` (`Nos1`) has source `trans_type` `protein_coding;processed_transcript;nonsense_mediated_decay`, yet its M35 **gene-level** biotype is `protein_coding`. Composite transcript labels therefore do not imply that the gene itself has multiple gene biotypes.

## Mapping and policy comparison

| Measure | Result |
|---|---:|
| GEO gene rows / unique IDs | 55,401 / 55,401 |
| IDs mapped to a M35 gene feature | 52,135 (94.1%) |
| IDs not mapped | 3,266 (5.9%) |
| Mapped rows with matching GEO and M35 symbol | 49,560 |
| Mapped rows with symbol disagreement | 2,575 (4.9% of mapped) |
| M35 gene-level protein-coding rows among GEO IDs | 21,582 |
| Existing exact-label rows (`trans_type == protein_coding`) | 8,542 |
| Existing contains-label rows (protein_coding token present) | 21,807 |

| Set comparison against M35 gene-level protein-coding IDs | Shared | M35 protein-coding only | Existing policy only |
|---|---:|---:|---:|
| Exact-label policy | 8,231 | 13,351 | 311 |
| Contains-label policy | 21,421 | 161 | 386 |

The contains policy is much closer in total membership, but it is not equivalent to a gene-level definition. Its 386 policy-only rows have a non-protein-coding M35 gene type (among mapped records); its 161 missing rows have an M35 gene type of protein-coding despite lacking the token in source `trans_type`. The exact policy omits 13,351 M35 protein-coding genes and includes 311 records classified differently by M35.

All 15 genes significant in the exact-policy result and all 22 significant in the broader result map to M35 gene-level protein-coding records. Their membership in the gene-level protein-coding class is therefore supported, but their reported statistical significance is not revalidated by this audit. A revised full analysis may change adjusted p-values because the tested universe and BH correction will change.

Examples of symbol disagreements include `ENSMUSG00000069307` (GEO `Hist1h2bq`, M35 `H2bc23`), `ENSMUSG00000055116` (GEO `Arntl`, M35 `Bmal1`), and `ENSMUSG00000078851` (GEO `H2aw`, M35 `H2ac25`). These are shown as identifier-linked annotation differences, not corrected in the expression table. Ensembl gene ID was the join key; symbol was not used to assign a biotype.

## Mapping audit file

The complete row-level audit is `results/gene_biotype_review_v1/gene_level_biotype_mapping.csv`. It contains the source Ensembl ID and GEO symbol, source `trans_type` and transcript IDs, M35 gene symbol and gene biotype, matched M35 transcript-biotype summary/count, mapping status, symbol agreement, and reference release.

## Limitations

1. GENCODE M35 is release-compatible with the project’s M35/GRCm39 transcript reference, but the original study’s FPKM-generation annotation release is unknown. The mapping should be described as an independent annotation harmonisation.
2. 3,266 IDs do not map to an M35 gene feature. They remain unclassified in this audit; no biotype was guessed from symbol or row position.
3. 2,575 mapped rows have a GEO/M35 symbol disagreement. IDs map, but displayed names differ across the source and release. The CSV retains both values.
4. The source FPKM table contains author-provided expression values and author-provided inferential columns. This audit did not validate the upstream FPKM calculation or statistical model.
5. Changing from either `trans_type` policy to gene-level `gene_type` changes the tested gene set. No limma model, filtering, transformation, or multiple-testing correction was rerun as part of this annotation audit; the subsequent v4 analysis is documented separately in its own methods and validation files.

## References

- NCBI GEO, GSE283287: `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283287`.
- Xie M. et al. “Histone lactylation regulates DOCK4 to control heat nociception and supports Dynein-mediated Nav1.7 trafficking.” *Nature Communications* (2025). DOI: `10.1038/s41467-025-62343-3`.
- GENCODE Mouse release M35: `https://www.gencodegenes.org/mouse/release_M35.html`.
- GENCODE mouse release history: `https://www.gencodegenes.org/mouse/releases.html`.
- GENCODE GTF format and gene/transcript attributes: `https://www.gencodegenes.org/pages/data_format.html`.
