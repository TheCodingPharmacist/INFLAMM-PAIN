# Stage 5 input inventory

| Input | IDs / unique genes | Annotation coverage | Source/version | Role and status |
|---|---|---|---|---|
| `results/exploratory_fpkm_limma_biotype_sensitivity/exact_protein_coding_complete_results.csv` | Ensembl mouse gene IDs; 2,478 unique tested genes | GO BP 2,334, CC 2,393, MF 2,334; KEGG 914 (each intersected with this tested universe) | Stage 3B exact `protein_coding` policy, limma results; authoritative | Exact query and tested-gene universe. FDR-significant IDs and CFA-minus-Naive contrast define direction-specific queries. |
| `results/exploratory_fpkm_limma_biotype_sensitivity/contains_protein_coding_complete_results.csv` | Ensembl mouse gene IDs; 11,745 unique tested genes | GO BP 11,218, CC 11,437, MF 11,211; KEGG 4,745 | Stage 3B broader contains policy, limma sensitivity results; authoritative for sensitivity analysis | Broader query and matching tested-gene universe. It is not an independent replicate. |
| `notebooks/data/processed/go_complete_annotations.csv` | Ensembl stable gene IDs; 21,059 unique genes across 340,412 rows | 3 domains: BP 154,924 rows, CC 94,847, MF 90,641 before association deduplication | Existing g:Profiler-derived table; associated notebook output records data version `e114_eg62_p19_9dc92ac8`; retrieval date and evidence-code handling not recorded | GO mapping used; duplicate gene-term-domain associations treated as sets. Provenance is incomplete. |
| `data/raw/GSE283287_CFA-FPKM.csv.csv.gz` (`KEGG` column) | Ensembl mouse gene IDs; 8,308 unique source genes | 29,580 unique gene-pathway associations; 321 unprefixed five-digit pathway IDs in the full file | Author-provided GEO supplementary FPKM file; KEGG release and mapping date not recorded | KEGG association source used for both policies. Only association intersections with the corresponding tested universe were used. IDs are rendered `mmu` from mouse source context, but source column does not encode the organism prefix. |

## Excluded historical material

Old enrichment tables, annotation-rich manually assembled gene pools, STRING candidate outputs, and author-provided p/q/significance columns were not used as query or background. The background for each test is the matching Stage 3B tested universe intersected with that GO domain or KEGG mapping. No whole-genome background was used.

## Preservation note

A pre-existing partial file exists at `results/functional_enrichment/input_inventory.csv`. It was not overwritten. Stage 5 deliverables are in the new `results/functional_enrichment/analysis_1/` directory.
