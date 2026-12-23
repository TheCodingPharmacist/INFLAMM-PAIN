# Validation report

Executed `python3 scripts/validate_functional_enrichment.py` after generating the eight CSV result tables.

```text
PASS: 44112 row-level and family-level validation checks across 8 outputs.
PASS: all p/q values finite in [0,1], BH values reproduced, counts and gene lists consistent.
Wrote query_mapping_audit.csv with explicitly listed query IDs absent from each source mapping.
```

The validator confirms the four expected original query sizes (3/12/8/14), expected result row counts, finite p-values and adjusted p-values in [0,1], independent recomputation of BH adjustment for each complete output family, agreement of FDR-significant term counts with the summary, and consistency/uniqueness of overlap gene lists and overlap counts. It re-derives the significant query sets from the Stage 3B tables and explicitly enumerates genes missing from each annotation source in `query_mapping_audit.csv`. A missing mapping means the gene cannot contribute to that database's test; it is not silently imputed. The analysis implementation constructs backgrounds by intersecting each tested universe with its annotation universe and derives overlaps by set intersection.

These checks validate saved result tables and the stated implementation mechanics. They do not validate annotation completeness or biological correctness, resolve missing database version metadata, independently confirm KEGG organism prefixes, or validate the upstream Stage 3B statistical model.
