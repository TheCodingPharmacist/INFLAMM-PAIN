#!/usr/bin/env python3
"""Validate saved Stage 5 ORA tables without changing analysis outputs."""
import csv
import gzip
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/functional_enrichment/analysis_1"


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def bh(values):
    n = len(values)
    order = sorted(range(n), key=values.__getitem__)
    result = [1.0] * n
    running = 1.0
    for rank0 in range(n - 1, -1, -1):
        index = order[rank0]
        running = min(running, values[index] * n / (rank0 + 1))
        result[index] = min(1.0, running)
    return result


def main():
    summary = read_csv(OUT / "enrichment_input_summary.csv")
    expected_queries = {
        ("exact", "higher_cfa"): 3,
        ("exact", "lower_cfa"): 12,
        ("broader", "higher_cfa"): 8,
        ("broader", "lower_cfa"): 14,
    }
    checks = 0
    exact_path = ROOT / "results/exploratory_fpkm_limma_biotype_sensitivity/exact_protein_coding_complete_results.csv"
    broad_path = ROOT / "results/exploratory_fpkm_limma_biotype_sensitivity/contains_protein_coding_complete_results.csv"
    with (ROOT / "notebooks/data/processed/go_complete_annotations.csv").open(newline="", encoding="utf-8") as handle:
        go_genes = {row["Gene stable ID"] for row in csv.DictReader(handle) if row["Gene stable ID"]}
    kegg_genes = set()
    with gzip.open(ROOT / "data/raw/GSE283287_CFA-FPKM.csv.csv.gz", "rt", newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row.get("KEGG") and row["KEGG"] != "NA":
                kegg_genes.add(row["gene_id"])
    mapping_rows = []
    for policy, input_path, expected_n in (("exact", exact_path, 2478), ("broader", broad_path, 11745)):
        source = read_csv(input_path)
        ids = [row["gene_id"] for row in source]
        assert len(ids) == len(set(ids)) == expected_n
        for direction in ("higher_cfa", "lower_cfa"):
            query = {row["gene_id"] for row in source
                     if float(row["adjusted_p_value"]) < 0.05
                     and ((float(row["limma_log2_scale_contrast"]) > 0) == (direction == "higher_cfa"))}
            for database, annotated in (("GO_any_domain", go_genes), ("KEGG", kegg_genes)):
                missing = sorted(query - annotated)
                mapping_rows.append({"policy": policy, "direction": direction, "database": database,
                                     "significant_query_genes": len(query),
                                     "mapped_query_genes": len(query & annotated),
                                     "unmapped_query_gene_ids": ";".join(missing)})
                assert len(query & annotated) + len(missing) == len(query)
                checks += 2
    mapping_path = OUT / "query_mapping_audit.csv"
    if mapping_path.exists():
        saved_mapping = read_csv(mapping_path)
        expected_mapping = [{key: str(value) for key, value in row.items()} for row in mapping_rows]
        assert saved_mapping == expected_mapping
    else:
        with mapping_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(mapping_rows[0]))
            writer.writeheader()
            writer.writerows(mapping_rows)
    for row in summary:
        policy, direction = row["policy"], row["direction"]
        assert int(row["query_genes"]) == expected_queries[policy, direction]
        checks += 1
        for database, terms_column, fdr_column in (("go", "GO_terms_tested", "GO_terms_FDR05"),
                                                   ("kegg", "KEGG_pathways_tested", "KEGG_pathways_FDR05")):
            path = OUT / f"{database}_{policy}_{direction}.csv"
            rows = read_csv(path)
            assert len(rows) == int(row[terms_column])
            checks += 1
            pvals = [float(item["p_value"]) for item in rows]
            qvals = [float(item["adjusted_p_value"]) for item in rows]
            assert all(math.isfinite(x) and 0 <= x <= 1 for x in pvals + qvals)
            recalculated = bh(pvals)
            assert all(abs(a - b) <= 1e-12 for a, b in zip(qvals, recalculated))
            checks += 2
            assert sum(q < 0.05 for q in qvals) == int(row[fdr_column])
            checks += 1
            for item in rows:
                genes = [gene for gene in item["overlap_genes"].split(";") if gene]
                assert len(genes) == int(item["overlap_count"])
                assert len(genes) == len(set(genes))
                assert int(item["overlap_count"]) <= int(item["query_size"])
                assert int(item["term_size_in_background"]) <= int(item["background_size"])
                checks += 1
    print(f"PASS: {checks} row-level and family-level validation checks across 8 outputs.")
    print("PASS: all p/q values finite in [0,1], BH values reproduced, counts and gene lists consistent.")
    print("Wrote query_mapping_audit.csv with explicitly listed query IDs absent from each source mapping.")


if __name__ == "__main__":
    main()
