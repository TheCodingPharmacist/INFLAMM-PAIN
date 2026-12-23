# Stage 5 enrichment summary

## Results

One-sided hypergeometric tests were run for each policy/direction and each database. GO FDR correction covered BP, CC, and MF terms together within each policy/direction; KEGG correction covered all mapped pathways within each policy/direction. **No GO term and no KEGG pathway passed BH-adjusted p < 0.05 in any analysis.** The reported tables retain every tested term/pathway, including zero-overlap rows.

| Policy | Direction | Tested genes | Significant query | GO annotated query (BP / CC / MF) | GO terms tested | GO FDR < .05 | KEGG annotated query | KEGG pathways tested | KEGG FDR < .05 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Exact | Higher CFA | 2,478 | 3 | 2 / 2 / 2 | 7,309 | 0 | 1 | 313 | 0 |
| Exact | Lower CFA | 2,478 | 12 | 12 / 12 / 12 | 7,309 | 0 | 8 | 313 | 0 |
| Broader | Higher CFA | 11,745 | 8 | 7 / 7 / 7 | 14,088 | 0 | 5 | 320 | 0 |
| Broader | Lower CFA | 11,745 | 14 | 14 / 14 / 14 | 14,088 | 0 | 10 | 320 | 0 |

The “annotated query” counts are intersections of the significant query with the database-specific gene universe. Backgrounds are the corresponding Stage 3B tested genes intersected with the same annotation universe; exact background counts are in `enrichment_input_summary.csv`. For GO BP/CC/MF the backgrounds are defined separately. These counts describe mapping coverage and do not imply enrichment.

The small exact higher-CFA query is especially underpowered after mapping. The absence of FDR-significant terms is not evidence that CFA produces no biological response. Pathway membership or enrichment would not establish activation, causal mechanism, cell type, or protein-level change.

## Files

- `go_exact_higher_cfa.csv`, `go_exact_lower_cfa.csv`, `go_broader_higher_cfa.csv`, `go_broader_lower_cfa.csv`: all tested GO terms with ID, name, overlap, ratio, genes, raw p, and BH-adjusted p.
- `kegg_exact_higher_cfa.csv`, `kegg_exact_lower_cfa.csv`, `kegg_broader_higher_cfa.csv`, `kegg_broader_lower_cfa.csv`: equivalent pathway results.
- `enrichment_input_summary.csv`: original and annotated query/background sizes and tested family counts.
- `query_mapping_audit.csv`: gene IDs from each significant query that were not present in the GO or KEGG source mapping. These are explicitly accounted for in the effective annotated query sizes.
- `input_inventory.md` and `input_inventory.csv`: sources, identifier types, coverage, versions, and provenance limitations.
- `analysis_methods.md`: query/background and statistical method.
- `validation_report.md`: executed checks.
- `scripts/run_functional_enrichment.py`: analysis implementation in the repository `scripts/` directory.
- `scripts/validate_functional_enrichment.py`: saved-output validator.

## Limitations

The Stage 3B inputs are author-provided FPKM values analysed exploratorily, not an independent count-based DESeq2/edgeR result. The queries are small. GO provenance is a local g:Profiler-derived table with version recorded but no retrieval date or evidence-code settings. KEGG comes from the author-provided FPKM file's pathway column; the KEGG release is unrecorded and the source pathway IDs do not retain an organism prefix. The source is mouse data, so output IDs are shown with the conventional `mmu` prefix, but that cannot be independently verified from the field itself. Annotation coverage and mapping incompleteness affect which terms can be tested.
