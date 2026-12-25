#!/usr/bin/env python3
"""Build the v4-based Stage 4 evidence matrix from saved project results.

This script does not rerun differential expression or search literature. It
joins the authoritative v4 result table to the documented revision 1 evidence
by Ensembl gene ID and writes to a new revision_2_v4 directory.
"""
import argparse
import csv
import hashlib
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "results/differential_expression_gene_biotype_v4/limma_gene_level_protein_coding_all_filtered.csv"
OLD = ROOT / "results/candidate_prioritisation/revision_1/complete_29_gene_evidence_matrix.csv"
DEFAULT_OUT = ROOT / "results/candidate_prioritisation/revision_2_v4"

TIER_RULES = {
    "Nos1": ("Tier 1 — direct mouse CFA evidence", "Boettger et al. 2007; PMID 17395508; DOI 10.1016/j.ejpain.2006.12.008. Mouse CFA behavioral effects and DRG CGRP outcomes after nNOS deficiency."),
    "Dlg2": ("Tier 1 — direct CFA pain-model evidence; non-DRG tissue", "Tao et al. 2003; PMID 12890763; DOI 10.1523/JNEUROSCI.23-17-06703.2003. Mouse PSD-93 knockout altered spinal dorsal-horn NMDAR function and persistent pain including CFA; not DRG expression evidence."),
    "Fabp7": ("Tier 2 — related pain model", "PMID 37958541. Mouse DRG FABP7-positive glial populations described after spared nerve injury; observational/characterisation evidence, not CFA."),
    "Nppb": ("Tier 3 — sensory biology outside a pain model", "PMID 35501343. Mouse DRG sensory-neuron chronic-itch work with functional experiments; itch is not CFA inflammatory pain."),
}

def read(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    out = args.output_dir if args.output_dir.is_absolute() else ROOT / args.output_dir
    out = out.resolve()
    if ROOT.resolve() not in out.parents:
        raise SystemExit("Output directory must remain inside the repository.")
    if not INPUT.is_file() or not OLD.is_file():
        raise SystemExit("Missing required v4 result or revision 1 evidence matrix.")
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"Refusing to overwrite non-empty output directory: {out}")
    all_rows = read(INPUT)
    old_rows = read(OLD)
    ids = [r["gene_id"] for r in all_rows]
    if len(all_rows) != 11749 or len(ids) != len(set(ids)):
        raise SystemExit("Unexpected v4 tested universe size or duplicate IDs.")
    old_by_id = {r["gene_id"]: r for r in old_rows}
    if len(old_by_id) != len(old_rows):
        raise SystemExit("Duplicate Ensembl IDs in revision 1 evidence matrix.")
    sig = [r for r in all_rows if float(r["adjusted_p_value"]) < 0.05]
    if len(sig) != 22 or any(r["gene_id"] not in old_by_id for r in sig):
        raise SystemExit("Expected 22 v4 significant genes represented in prior evidence matrix.")
    if sum(float(r["limma_log2_scale_contrast"]) > 0 for r in sig) != 8 or sum(float(r["limma_log2_scale_contrast"]) < 0 for r in sig) != 14:
        raise SystemExit("Unexpected v4 significant-gene direction counts.")

    rows = []
    for r in sig:
        prior = old_by_id[r["gene_id"]]
        sym = r["gene_symbol"]
        cfa = [float(r[f"CFA_{i}_FPKM"]) for i in range(1, 4)]
        naive = [float(r[f"Naive_{i}_FPKM"]) for i in range(1, 4)]
        contrast = float(r["limma_log2_scale_contrast"])
        separated = (min(cfa) > max(naive)) if contrast > 0 else (max(cfa) < min(naive))
        if not separated:
            raise SystemExit(f"Unexpected within-group direction inconsistency: {sym}")
        tier, evidence = TIER_RULES.get(sym, ("Expression signal only — no evidence tier assigned", prior.get("literature_evidence", "")))
        rows.append({
            "gene_id": r["gene_id"], "gene_symbol": sym,
            "reference_gene_symbol": r.get("reference_gene_symbol", ""),
            "gene_biotype": r.get("gene_biotype", ""),
            "limma_log2_scale_contrast_CFA_minus_Naive": contrast,
            "standard_error": r.get("standard_error", ""), "moderated_t": r.get("moderated_t", ""),
            "p_value": r.get("p_value", ""), "adjusted_p_value_BH": r["adjusted_p_value"],
            "mean_CFA_FPKM": r["mean_CFA_FPKM"], "mean_Naive_FPKM": r["mean_Naive_FPKM"],
            "CFA_SD_sample": statistics.stdev(cfa), "Naive_SD_sample": statistics.stdev(naive),
            "CFA_CV_descriptive": statistics.stdev(cfa) / statistics.mean(cfa) if statistics.mean(cfa) else "",
            "Naive_CV_descriptive": statistics.stdev(naive) / statistics.mean(naive) if statistics.mean(naive) else "",
            "effect_band_descriptive": "|contrast| < 0.5" if abs(contrast) < 0.5 else "|contrast| >= 0.5",
            "CFA_1_FPKM": r["CFA_1_FPKM"], "CFA_2_FPKM": r["CFA_2_FPKM"], "CFA_3_FPKM": r["CFA_3_FPKM"],
            "Naive_1_FPKM": r["Naive_1_FPKM"], "Naive_2_FPKM": r["Naive_2_FPKM"], "Naive_3_FPKM": r["Naive_3_FPKM"],
            "replicate_direction_consistent": "yes" if separated else "no",
            "literature_grade_revision1": prior.get("literature_grade", ""),
            "literature_source_revision1": prior.get("literature_source", ""),
            "literature_evidence_revision1": prior.get("literature_evidence", ""),
            "literature_limit_revision1": prior.get("literature_limit", ""),
            "v4_evidence_tier": tier, "tier_evidence_note": evidence,
        })
    rows.sort(key=lambda r: (r["v4_evidence_tier"].startswith("Expression signal"),
                             {"Nos1": 0, "Dlg2": 1, "Fabp7": 2, "Nppb": 3}.get(r["gene_symbol"], 9),
                             float(r["adjusted_p_value_BH"])))
    out.mkdir(parents=True, exist_ok=True)
    out_csv = out / "v4_candidate_evidence_matrix.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    print(f"Wrote {len(rows)} v4-supported candidate rows to {out_csv.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
