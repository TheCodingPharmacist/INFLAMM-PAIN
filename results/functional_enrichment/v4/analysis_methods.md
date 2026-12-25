# Stage 5 v4 gene-level enrichment methods

The v4 FDR-significant query (22 unique Ensembl mouse gene IDs; 8 higher and 14 lower in CFA) was tested against the complete v4 expressed/tested universe of 11,749 genes. The exact same query IDs and directions occur in the older broader-policy output, but the backgrounds are not identical: v4 has 23 IDs absent from the earlier 11,745-gene universe, while 19 earlier IDs are absent from v4. The four-gene difference in universe size is therefore not just four interchangeable genes.

For GO biological process, cellular component, and molecular function, each background and query was intersected with that domain's local gene-term annotation universe. For KEGG, the background and query were intersected with genes carrying a KEGG association in the author-provided GEO CFA table. One-sided hypergeometric over-representation tests were used. Benjamini-Hochberg adjustment covered all GO terms across the three domains jointly within each direction, and all KEGG pathways within each direction. Significance is adjusted p < 0.05. Unannotated query genes are recorded in `query_mapping_audit.csv`; overlap and ratio columns are retained in every result table.

GO source: local g:Profiler-derived annotation CSV, whose notebook records data version `e114_eg62_p19_9dc92ac8`; retrieval date and evidence-code settings are unavailable. KEGG memberships come from the GEO FPKM supplementary table; release/date is unrecorded, and source pathway identifiers are unprefixed. Output pathway labels add `mmu` based on the mouse study, not an organism prefix stored in the source. No network retrieval or software installation was used.

This is exploratory annotation over-representation, not pathway activation, causal evidence, or independent validation.
