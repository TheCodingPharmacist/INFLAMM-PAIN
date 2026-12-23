#!/usr/bin/env python3
"""Create the revision_1 exploratory candidate matrix without changing source tables."""
import argparse
import csv
import gzip
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "results/candidate_prioritisation/revision_1"
SENS = ROOT / "results/exploratory_fpkm_limma_biotype_sensitivity"
SOURCE = ROOT / "data/raw/GSE283287_CFA-FPKM.csv.csv.gz"
OLD = ROOT / "results/tables/working_shortlist_25.csv"

EVIDENCE = {
    "Fabp7": ("C", "PMID:37958541", "Mouse DRG, spared nerve injury; observational/functional glial characterization. FABP7-positive DRG glia were described; not CFA.", "Neuropathic injury, not CFA."),
    "Nppb": ("C", "PMID:35501343", "Mouse DRG sensory neurons, chronic itch; knockout/rescue and neural physiology. Supports itch-related sensory transmission, not pain/CFA.", "Chronic itch, not CFA pain."),
    "Nptx2": ("C", "PMID:35501343", "Mouse DRG sensory neurons, chronic itch; knockout/rescue and neural physiology.", "Chronic itch, not CFA pain."),
    "Lgals3": ("C", "PMID:38190982; PMID:26872020", "Mouse sensory neurons/DRG, peripheral nerve injury/pSNL; expression and functional knockout/inhibitor experiments.", "Neuropathic nerve injury, not the CFA model here."),
    "Dlg2": ("C", "PMID:12890763; DOI:10.1523/JNEUROSCI.23-17-06703.2003", "McGee et al., 2003: mouse PSD-93 knockout; spinal dorsal-horn NMDAR localization/function and persistent pain after peripheral nerve injury or CFA. Functional and candidate-specific, but CNS dorsal horn rather than DRG.", "Related persistent pain; spinal dorsal horn, not DRG transcript validation."),
    "Syt2": ("D", "PMCID:PMC11807727; PMID:36342655 is a commentary, not primary validation", "The located cross-species study reports computational pain association. The Syt2 empathic-pain source in the prior matrix is a commentary/highlight; its summarized experiments do not establish primary-paper evidence from that citation alone.", "No verified candidate-specific primary source in mouse DRG/sensory neurons or CFA was established in this audit; retain general synaptic plausibility only."),
    "Nos1": ("A", "PMID:17395508; DOI:10.1016/j.ejpain.2006.12.008", "Boettger et al., 2007: mouse CFA; nNOS/Nos1 knockout reduced thermal hyperalgesia/mechanical hypersensitivity and reduced CFA-associated CGRP immunoreactivity/expression in DRG neurons. Functional genetic evidence.", "Direct mouse CFA/DRG evidence supports relevance, but does not validate the FPKM result or establish NOS1 protein/activity in this dataset."),
    "Hspa1b": ("D", "PMCID:PMC12524447", "CFA macrophage study is about HSPA1A paralog, not Hspa1b.", "Paralog evidence only; not candidate-specific."),
}

def read_csv(path):
    if not path.is_file():
        raise FileNotFoundError(f"Required input is missing: {path}")
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUT,
                        help=f"new output directory (default: {DEFAULT_OUT})")
    args = parser.parse_args()
    out = args.output_dir.expanduser()
    if not out.is_absolute():
        out = (ROOT / out).resolve()
    else:
        out = out.resolve()
    repo_root = ROOT.resolve()
    if out == repo_root or repo_root not in out.parents:
        raise ValueError(f"Output directory must be inside the repository: {repo_root}")
    if out.exists():
        raise FileExistsError(f"Refusing to overwrite existing destination: {out}. Choose a new path with --output-dir.")
    exact = {r["gene_id"]: r for r in read_csv(SENS / "exact_protein_coding_complete_results.csv")}
    broad = {r["gene_id"]: r for r in read_csv(SENS / "contains_protein_coding_complete_results.csv")}
    old_ids = {r["gene_id"] for r in read_csv(OLD)}
    with gzip.open(SOURCE, "rt", newline="", encoding="utf-8") as f:
        source = {r["gene_id"]: r for r in csv.DictReader(f)}
    sig_ids = {g for g, r in exact.items() if float(r["adjusted_p_value"]) < .05}
    sig_ids |= {g for g, r in broad.items() if float(r["adjusted_p_value"]) < .05}
    rows = []
    for gid in sorted(sig_ids):
        e, b = exact.get(gid), broad.get(gid)
        s = source.get(gid)
        if s is None:
            raise ValueError(f"Significant ID absent from CFA input: {gid}")
        symbol = s["gene_name"]
        grade, citation, evidence, limitation = EVIDENCE.get(
            symbol, ("E", "No relevant source located in documented search.",
                     "No candidate-specific relevant source located in the documented search.",
                     "Search coverage is incomplete; E is not evidence of no biological function."))
        reps = [float(s[k]) for k in ("FPKM.CFA_1", "FPKM.CFA_2", "FPKM.CFA_3",
                                      "FPKM.Naive_1", "FPKM.Naive_2", "FPKM.Naive_3")]
        cfa, naive = reps[:3], reps[3:]
        mean_delta = sum(cfa)/3 - sum(naive)/3
        concordant = discordant = ties = 0
        for cv in cfa:
            for nv in naive:
                delta = cv - nv
                if delta == 0:
                    ties += 1
                elif (mean_delta > 0 and delta > 0) or (mean_delta < 0 and delta < 0):
                    concordant += 1
                else:
                    discordant += 1
        concordance = "undefined" if mean_delta == 0 else (concordant + .5*ties)/9
        esig = bool(e and float(e["adjusted_p_value"]) < .05)
        bsig = bool(b and float(b["adjusted_p_value"]) < .05)
        robust = esig and bsig
        if robust and grade in "ABC": tier = "Primary exploratory follow-up"
        elif (esig or bsig) and grade in "ABC": tier = "Secondary exploratory candidate"
        else: tier = "Statistical signal; biological support limited"
        def get(table, key): return table[key] if table else ""
        row = {
            "gene_id": gid, "gene_symbol": symbol, "biotype": s["trans_type"],
            "exact_FDR": get(e, "adjusted_p_value"), "contains_FDR": get(b, "adjusted_p_value"),
            "exact_limma_contrast": get(e, "limma_log2_scale_contrast"), "contains_limma_contrast": get(b, "limma_log2_scale_contrast"),
            "descriptive_log2FC_exact": get(e, "descriptive_log2_fold_change"),
            "mean_CFA_FPKM_exact": get(e, "mean_CFA_FPKM"), "mean_Naive_FPKM_exact": get(e, "mean_Naive_FPKM"),
            "contains_mean_CFA_FPKM": get(b, "mean_CFA_FPKM"), "contains_mean_Naive_FPKM": get(b, "mean_Naive_FPKM"),
            "exact_significant": esig, "contains_significant": bsig, "policy_robust": robust,
            "old_25_member": gid in old_ids,
            "CFA_1": s["FPKM.CFA_1"], "CFA_2": s["FPKM.CFA_2"], "CFA_3": s["FPKM.CFA_3"],
            "Naive_1": s["FPKM.Naive_1"], "Naive_2": s["FPKM.Naive_2"], "Naive_3": s["FPKM.Naive_3"],
            "pairwise_concordant": concordant, "pairwise_discordant": discordant,
            "pairwise_ties": ties, "pairwise_replicate_concordance": concordance,
            "literature_grade": grade, "literature_source": citation,
            "literature_evidence": evidence, "literature_limit": limitation,
            "prioritisation_tier": tier,
        }
        rows.append(row)
    out.mkdir(parents=True, exist_ok=False)
    fields = list(rows[0])
    def write(name, data):
        with (out/name).open("x", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(data)
    write("complete_29_gene_evidence_matrix.csv", rows)
    write("primary_candidates.csv", [r for r in rows if r["prioritisation_tier"] == "Primary exploratory follow-up"])
    write("exploratory_alternatives.csv", [r for r in rows if r["prioritisation_tier"] != "Primary exploratory follow-up"])

if __name__ == "__main__":
    try: main()
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        print(f"prioritise_candidates: error: {exc}", file=sys.stderr); sys.exit(2)
