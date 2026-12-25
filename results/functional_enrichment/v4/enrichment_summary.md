# Stage 5 v4 enrichment summary

The v4 query contains 22 unique genes (8 higher and 14 lower in CFA); the expressed/tested background contains 11,749 genes. No GO terms passed BH FDR < 0.05 across the two directions (0 total), and no KEGG pathways passed BH FDR < 0.05 (0 total). See `enrichment_input_summary.csv` for ontology-specific annotation coverage and test counts.

The significant query is identical to the earlier broader-policy query, with matching directions. The tested backgrounds differ in 42 memberships (23 v4-only and 19 earlier-only); their sizes differ by four. The analysis was therefore rerun with the actual v4 background rather than treating the background as a four-gene substitution.

No term/pathway passing correction is not evidence that CFA has no biological effects. The query is small, annotation coverage is incomplete, and source annotation releases are partially undocumented. Over-representation does not measure pathway activity.

A ranked enrichment analysis was not run: no local `fgsea`, `clusterProfiler`, or `gseapy` tool was available, and no new toolchain or improvised implementation was introduced.
