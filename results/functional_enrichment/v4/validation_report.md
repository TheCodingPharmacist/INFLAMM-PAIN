# Stage 5 v4 validation report

- v4 tested IDs: 11749 unique; duplicate-free.
- v4 significant query IDs: 22 unique; duplicate-free; subset of tested universe.
- Directions: 8 higher CFA, 14 lower CFA.
- Prior broader-policy query: identical 22-ID set; directions match.
- Background membership comparison: 23 v4-only IDs and 19 prior-only IDs; background counts 11,749 and 11,745.
- GO gene-term-domain and KEGG gene-pathway associations were held as sets, removing duplicate associations.
- BH adjustment was applied across each stated complete family, including terms with zero query overlap.
- GO terms passing FDR < 0.05: 0; KEGG pathways passing FDR < 0.05: 0.
- Limitation: this validates computation against the selected local annotation files, not annotation completeness or biological conclusions.
