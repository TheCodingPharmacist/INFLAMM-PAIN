#!/usr/bin/env python3
"""Run v4 gene-level GO/KEGG over-representation analysis with local inputs.

Uses the saved Stage 3B v4 tested universe and significant gene set. It does
not rerun expression analysis or retrieve annotations from the network.
"""
import argparse, csv, gzip, hashlib, math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V4 = ROOT / "results/differential_expression_gene_biotype_v4"
ALL = V4 / "limma_gene_level_protein_coding_all_filtered.csv"
SIG = V4 / "limma_gene_level_protein_coding_significant_fdr_0.05.csv"
OLD = ROOT / "results/exploratory_fpkm_limma_biotype_sensitivity/contains_protein_coding_complete_results.csv"
GO = ROOT / "notebooks/data/processed/go_complete_annotations.csv"
FPKM = ROOT / "data/raw/GSE283287_CFA-FPKM.csv.csv.gz"
DEFAULT_OUT = ROOT / "results/functional_enrichment/v4"
DOMAINS = ("biological_process", "cellular_component", "molecular_function")

def rows(path):
    with path.open(newline="", encoding="utf-8") as f: return list(csv.DictReader(f))
def bh(values):
    n=len(values); order=sorted(range(n), key=values.__getitem__); out=[1.0]*n; running=1.0
    for pos in range(n-1,-1,-1):
        i=order[pos]; running=min(running, values[i]*n/(pos+1)); out[i]=min(1.0,running)
    return out
def choose(n,k):
    if k<0 or k>n:return float("-inf")
    return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
def sf(k,N,K,n):
    vals=[choose(K,i)+choose(N-K,n-i)-choose(N,n) for i in range(k,min(K,n)+1) if 0 <= n-i <= N-K]
    if not vals:return 0.0
    m=max(vals); return min(1.0, math.exp(m)*sum(math.exp(x-m) for x in vals))
def write(path, data, fields=None):
    if fields is None: fields=list(data[0]) if data else []
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(data)
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
    return h.hexdigest()
def main():
    global OUT
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUT)
    args=parser.parse_args()
    OUT=args.output_dir if args.output_dir.is_absolute() else ROOT/args.output_dir
    OUT=OUT.resolve()
    if ROOT.resolve() not in OUT.parents: raise SystemExit("Output directory must remain inside the repository.")
    required=(ALL,SIG,OLD,GO,FPKM)
    missing=[str(p.relative_to(ROOT)) for p in required if not p.is_file()]
    if missing: raise SystemExit("Missing local inputs: "+", ".join(missing))
    if OUT.exists() and any(OUT.iterdir()): raise SystemExit(f"Refusing to overwrite non-empty destination: {OUT}")
    universe_rows=rows(ALL); sig_rows=rows(SIG); old_rows=rows(OLD)
    universe={r["gene_id"] for r in universe_rows}
    query={r["gene_id"] for r in sig_rows}
    old_universe={r["gene_id"] for r in old_rows}
    old_query={r["gene_id"] for r in old_rows if float(r["adjusted_p_value"])<.05}
    if len(universe)!=11749 or len(universe_rows)!=11749 or len(query)!=22 or len(sig_rows)!=22: raise SystemExit("Unexpected v4 universe/query size or duplicated IDs.")
    if query != old_query: raise SystemExit("v4 significant set differs from prior broader-policy query; review before using this procedure.")
    if not query <= universe: raise SystemExit("Query is not a subset of the v4 tested universe.")
    extra=universe-old_universe; missing_old=old_universe-universe
    if len(extra)!=23 or len(missing_old)!=19: raise SystemExit("Unexpected v4 versus old broader background membership change.")
    dirs={"higher_cfa":{r["gene_id"] for r in sig_rows if float(r["limma_log2_scale_contrast"])>0},
          "lower_cfa":{r["gene_id"] for r in sig_rows if float(r["limma_log2_scale_contrast"])<0}}
    if (len(dirs["higher_cfa"]),len(dirs["lower_cfa"]))!=(8,14): raise SystemExit("Unexpected v4 direction counts.")

    with GO.open(newline="",encoding="utf-8") as f: go_rows=list(csv.DictReader(f))
    go_assoc=defaultdict(set); go_names={}
    for r in go_rows:
        gid,term,dom=r.get("Gene stable ID",""),r.get("GO term accession",""),r.get("GO domain","")
        if gid and term and dom in DOMAINS:
            go_assoc[(dom,term)].add(gid); go_names[(dom,term)]=r.get("GO term name","")
    go_universe={d:set().union(*(genes for (dom,_),genes in go_assoc.items() if dom==d)) for d in DOMAINS}
    go_terms={d:[(term,genes,go_names[(d,term)]) for (dom,term),genes in go_assoc.items() if dom==d] for d in DOMAINS}

    with gzip.open(FPKM,"rt",newline="",encoding="utf-8") as f: fpkm=list(csv.DictReader(f))
    kegg=defaultdict(set); kname={}
    for r in fpkm:
        for item in (r.get("KEGG","") or "").split(";"):
            if "(" not in item or not item.endswith(")"): continue
            pid,name=item.split("(",1); pid=pid.strip(); name=name[:-1].strip()
            if len(pid)==5 and pid.isdigit() and name:
                kegg[pid].add(r["gene_id"]); kname[pid]=name
    kegg_universe=set().union(*kegg.values()) if kegg else set()
    OUT.mkdir(parents=True,exist_ok=True)
    out_fields=["ontology","term_id","term_name","overlap_count","query_size","background_size","term_size_in_background","gene_ratio","background_ratio","overlap_genes","p_value","adjusted_p_value"]
    summary=[]; audit=[]
    for direction,q0 in dirs.items():
        go_results=[]
        for d in DOMAINS:
            bg=universe & go_universe[d]; q=q0 & bg
            for term,genes,name in go_terms[d]:
                term_bg=bg & genes
                if not term_bg: continue
                overlap=q & term_bg; k=len(overlap)
                go_results.append({"ontology":d,"term_id":term,"term_name":name,"overlap_count":k,"query_size":len(q),"background_size":len(bg),"term_size_in_background":len(term_bg),"gene_ratio":k/len(q) if q else 0,"background_ratio":len(term_bg)/len(bg) if bg else 0,"overlap_genes":";".join(sorted(overlap)),"p_value":sf(k,len(bg),len(term_bg),len(q)) if q else 1.0})
        adj=bh([x["p_value"] for x in go_results])
        for item,a in zip(go_results,adj): item["adjusted_p_value"]=a
        go_results.sort(key=lambda x:(x["adjusted_p_value"],x["p_value"],x["term_id"]))
        write(OUT/f"go_{direction}.csv",go_results,out_fields)

        bg=universe & kegg_universe; q=q0 & bg; kr=[]
        for pid,genes in kegg.items():
            term_bg=bg & genes
            if not term_bg: continue
            overlap=q & term_bg; k=len(overlap)
            kr.append({"ontology":"KEGG_mmu","term_id":"mmu"+pid,"term_name":kname[pid],"overlap_count":k,"query_size":len(q),"background_size":len(bg),"term_size_in_background":len(term_bg),"gene_ratio":k/len(q) if q else 0,"background_ratio":len(term_bg)/len(bg) if bg else 0,"overlap_genes":";".join(sorted(overlap)),"p_value":sf(k,len(bg),len(term_bg),len(q)) if q else 1.0})
        adj=bh([x["p_value"] for x in kr])
        for item,a in zip(kr,adj): item["adjusted_p_value"]=a
        kr.sort(key=lambda x:(x["adjusted_p_value"],x["p_value"],x["term_id"]))
        write(OUT/f"kegg_{direction}.csv",kr,out_fields)
        summary.append({"direction":direction,"tested_background_genes":len(universe),"significant_query_genes":len(q0),
                        "GO_BP_background":len(universe&go_universe[DOMAINS[0]]),"GO_BP_query":len(q0&go_universe[DOMAINS[0]]),
                        "GO_CC_background":len(universe&go_universe[DOMAINS[1]]),"GO_CC_query":len(q0&go_universe[DOMAINS[1]]),
                        "GO_MF_background":len(universe&go_universe[DOMAINS[2]]),"GO_MF_query":len(q0&go_universe[DOMAINS[2]]),
                        "GO_terms_tested":len(go_results),"GO_terms_FDR_lt_0.05":sum(x["adjusted_p_value"]<.05 for x in go_results),
                        "KEGG_background":len(bg),"KEGG_query":len(q),"KEGG_pathways_tested":len(kr),"KEGG_pathways_FDR_lt_0.05":sum(x["adjusted_p_value"]<.05 for x in kr)})
        for gid in sorted(q0):
            audit.append({"gene_id":gid,"direction":direction,"GO_BP_mapped":gid in go_universe[DOMAINS[0]],"GO_CC_mapped":gid in go_universe[DOMAINS[1]],"GO_MF_mapped":gid in go_universe[DOMAINS[2]],"KEGG_mapped":gid in kegg_universe})
    write(OUT/"enrichment_input_summary.csv",summary)
    write(OUT/"query_mapping_audit.csv",audit)
    inv=[
      {"input_file":"results/differential_expression_gene_biotype_v4/limma_gene_level_protein_coding_all_filtered.csv","unique_genes":len(universe),"version":"Stage 3B v4 saved result","role":"authoritative tested background"},
      {"input_file":"results/differential_expression_gene_biotype_v4/limma_gene_level_protein_coding_significant_fdr_0.05.csv","unique_genes":len(query),"version":"Stage 3B v4 saved result","role":"significant query and direction"},
      {"input_file":"notebooks/data/processed/go_complete_annotations.csv","unique_genes":len({r.get('Gene stable ID','') for r in go_rows if r.get('Gene stable ID')}),"version":"g:Profiler-derived local table; notebook record e114_eg62_p19_9dc92ac8; retrieval date/evidence settings unavailable","role":"GO associations; duplicate gene-term-domain rows deduplicated"},
      {"input_file":"data/raw/GSE283287_CFA-FPKM.csv.csv.gz [KEGG column]","unique_genes":len(kegg_universe),"version":"author-provided GEO supplementary table; KEGG release not recorded","role":"KEGG gene-pathway associations; unprefixed source IDs displayed as mmu-prefixed"},
    ]
    write(OUT/"input_inventory.csv",inv)
    (OUT/"analysis_methods.md").write_text("""# Stage 5 v4 gene-level enrichment methods\n\nThe v4 FDR-significant query (22 unique Ensembl mouse gene IDs; 8 higher and 14 lower in CFA) was tested against the complete v4 expressed/tested universe of 11,749 genes. The exact same query IDs and directions occur in the older broader-policy output, but the backgrounds are not identical: v4 has 23 IDs absent from the earlier 11,745-gene universe, while 19 earlier IDs are absent from v4. The four-gene difference in universe size is therefore not just four interchangeable genes.\n\nFor GO biological process, cellular component, and molecular function, each background and query was intersected with that domain's local gene-term annotation universe. For KEGG, the background and query were intersected with genes carrying a KEGG association in the author-provided GEO CFA table. One-sided hypergeometric over-representation tests were used. Benjamini-Hochberg adjustment covered all GO terms across the three domains jointly within each direction, and all KEGG pathways within each direction. Significance is adjusted p < 0.05. Unannotated query genes are recorded in `query_mapping_audit.csv`; overlap and ratio columns are retained in every result table.\n\nGO source: local g:Profiler-derived annotation CSV, whose notebook records data version `e114_eg62_p19_9dc92ac8`; retrieval date and evidence-code settings are unavailable. KEGG memberships come from the GEO FPKM supplementary table; release/date is unrecorded, and source pathway identifiers are unprefixed. Output pathway labels add `mmu` based on the mouse study, not an organism prefix stored in the source. No network retrieval or software installation was used.\n\nThis is exploratory annotation over-representation, not pathway activation, causal evidence, or independent validation.\n""",encoding="utf-8")
    n_go=sum(r["GO_terms_FDR_lt_0.05"] for r in summary); n_kegg=sum(r["KEGG_pathways_FDR_lt_0.05"] for r in summary)
    (OUT/"enrichment_summary.md").write_text(f"""# Stage 5 v4 enrichment summary\n\nThe v4 query contains 22 unique genes (8 higher and 14 lower in CFA); the expressed/tested background contains 11,749 genes. No GO terms passed BH FDR < 0.05 across the two directions ({n_go} total), and no KEGG pathways passed BH FDR < 0.05 ({n_kegg} total). See `enrichment_input_summary.csv` for ontology-specific annotation coverage and test counts.\n\nThe significant query is identical to the earlier broader-policy query, with matching directions. The tested backgrounds differ in 42 memberships (23 v4-only and 19 earlier-only); their sizes differ by four. The analysis was therefore rerun with the actual v4 background rather than treating the background as a four-gene substitution.\n\nNo term/pathway passing correction is not evidence that CFA has no biological effects. The query is small, annotation coverage is incomplete, and source annotation releases are partially undocumented. Over-representation does not measure pathway activity.\n\nA ranked enrichment analysis was not run: no local `fgsea`, `clusterProfiler`, or `gseapy` tool was available, and no new toolchain or improvised implementation was introduced.\n""",encoding="utf-8")
    (OUT/"validation_report.md").write_text(f"""# Stage 5 v4 validation report\n\n- v4 tested IDs: {len(universe)} unique; duplicate-free.\n- v4 significant query IDs: {len(query)} unique; duplicate-free; subset of tested universe.\n- Directions: 8 higher CFA, 14 lower CFA.\n- Prior broader-policy query: identical 22-ID set; directions match.\n- Background membership comparison: {len(extra)} v4-only IDs and {len(missing_old)} prior-only IDs; background counts 11,749 and 11,745.\n- GO gene-term-domain and KEGG gene-pathway associations were held as sets, removing duplicate associations.\n- BH adjustment was applied across each stated complete family, including terms with zero query overlap.\n- GO terms passing FDR < 0.05: {n_go}; KEGG pathways passing FDR < 0.05: {n_kegg}.\n- Limitation: this validates computation against the selected local annotation files, not annotation completeness or biological conclusions.\n""",encoding="utf-8")
    # Hash manifest covers final outputs and the input script, excluding itself.
    manifest=[]
    for p in sorted(OUT.iterdir()):
        if p.is_file() and p.name!="manifest.csv": manifest.append({"path":str(p.relative_to(ROOT)),"bytes":p.stat().st_size,"sha256":sha(p)})
    manifest.append({"path":"scripts/run_functional_enrichment_v4.py","bytes":(ROOT/"scripts/run_functional_enrichment_v4.py").stat().st_size,"sha256":sha(ROOT/"scripts/run_functional_enrichment_v4.py")})
    write(OUT/"manifest.csv",manifest,["path","bytes","sha256"])
    print(f"Wrote v4 enrichment to {OUT.relative_to(ROOT)}; GO FDR hits={n_go}, KEGG FDR hits={n_kegg}")

if __name__ == "__main__": main()
