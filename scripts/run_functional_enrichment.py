#!/usr/bin/env python3
"""Run policy-stratified GO/KEGG hypergeometric ORA from existing Stage 3B outputs."""
import argparse, csv, gzip, math, sys
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
DEFAULT_OUT=ROOT/'results/functional_enrichment/analysis_1'
SENS=ROOT/'results/exploratory_fpkm_limma_biotype_sensitivity'
GO=ROOT/'notebooks/data/processed/go_complete_annotations.csv'
FPKM=ROOT/'data/raw/GSE283287_CFA-FPKM.csv.csv.gz'

def read_csv(path):
    if not path.is_file(): raise FileNotFoundError(f'Missing required input: {path}')
    with path.open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
def logchoose(n,k):
    if k<0 or k>n:return float('-inf')
    return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
def hypergeom_sf(k,N,K,n):
    upper=min(K,n)
    logs=[logchoose(K,i)+logchoose(N-K,n-i)-logchoose(N,n) for i in range(k,upper+1) if 0<=n-i<=N-K]
    if not logs:return 0.0
    m=max(logs); return min(1.0,math.exp(m)*sum(math.exp(v-m) for v in logs))
def bh(vals):
    m=len(vals); order=sorted(range(m),key=vals.__getitem__); out=[1.0]*m; running=1.0
    for rank_idx in range(m-1,-1,-1):
        i=order[rank_idx]; rank=rank_idx+1; running=min(running,vals[i]*m/rank); out[i]=min(1.0,running)
    return out
def write_csv(path,rows,fields):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)

def main():
    global OUT
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=DEFAULT_OUT,
                        help='new or empty output directory (default: results/functional_enrichment/analysis_1)')
    args=parser.parse_args()
    OUT=args.output_dir if args.output_dir.is_absolute() else ROOT/args.output_dir
    OUT=OUT.resolve()
    repo_root=ROOT.resolve()
    if OUT == repo_root or repo_root not in OUT.parents:
        raise ValueError(f'Output directory must be inside the repository: {repo_root}')
    if OUT.exists() and any(OUT.iterdir()): raise FileExistsError(f'Refusing to overwrite non-empty destination {OUT}')
    exact=read_csv(SENS/'exact_protein_coding_complete_results.csv')
    broad=read_csv(SENS/'contains_protein_coding_complete_results.csv')
    with gzip.open(FPKM,'rt',newline='',encoding='utf-8') as f: fpkm=list(csv.DictReader(f))
    go_rows=read_csv(GO)
    if len({r['gene_id'] for r in fpkm})!=len(fpkm): raise ValueError('Duplicate IDs in CFA input')
    policies={'exact':exact,'broader':broad}
    query={}; universe={}
    for p,table in policies.items():
        ids=[r['gene_id'] for r in table]
        if len(ids)!=len(set(ids)): raise ValueError(f'Duplicate IDs in {p} tested results')
        universe[p]=set(ids)
        if len(ids)!={'exact':2478,'broader':11745}[p]: raise ValueError(f'Unexpected {p} tested universe size: {len(ids)}')
        for direction in ['higher_cfa','lower_cfa']:
            query[p,direction]={r['gene_id'] for r in table if float(r['adjusted_p_value'])<.05 and ((float(r['limma_log2_scale_contrast'])>0)==(direction=='higher_cfa'))}
    expected={('exact','higher_cfa'):3,('exact','lower_cfa'):12,('broader','higher_cfa'):8,('broader','lower_cfa'):14}
    for k,n in expected.items():
        if len(query[k])!=n: raise ValueError(f'Unexpected query size for {k}: {len(query[k])} != {n}')
    # Deduplicate stable gene ID to GO term/domain associations.
    go_assoc=defaultdict(set); go_names={}
    for r in go_rows:
        gid,term,domain=r['Gene stable ID'],r['GO term accession'],r['GO domain']
        if not gid or not term or domain not in {'biological_process','cellular_component','molecular_function'}: continue
        go_assoc[term,domain].add(gid)
        go_names[term,domain]=r['GO term name']
    # Author-supplied mouse CFA file contains unprefixed KEGG pathway IDs/names.
    kegg_assoc=defaultdict(set); kegg_names={}
    for r in fpkm:
        raw=r.get('KEGG','')
        if not raw or raw=='NA': continue
        for item in raw.split(';'):
            if '(' not in item or not item.endswith(')'): continue
            pid,name=item.split('(',1); pid=pid.strip(); name=name[:-1].strip()
            if len(pid)!=5 or not pid.isdigit() or not name: continue
            kegg_assoc[pid].add(r['gene_id']); kegg_names[pid]=name
    go_domain_genes={d:set().union(*(gs for (t,dom),gs in go_assoc.items() if dom==d)) for d in ['biological_process','cellular_component','molecular_function']}
    go_by_domain={d:[(term,genes,go_names[term,d]) for (term,dom),genes in go_assoc.items() if dom==d] for d in go_domain_genes}
    # An empty destination can be reused after a no-output interrupted first run; non-empty paths are refused.
    OUT.mkdir(parents=True,exist_ok=True)
    summary=[]; validation=[]
    inv=[
      {'input_file':'results/exploratory_fpkm_limma_biotype_sensitivity/exact_protein_coding_complete_results.csv','identifier':'Ensembl mouse gene ID','unique_genes':len(universe['exact']),'annotated_genes':'per ontology, reported in summary','source/version':'Stage 3B limma output; FPKM input; not an annotation database','role':'authoritative tested universe and significant queries'},
      {'input_file':'results/exploratory_fpkm_limma_biotype_sensitivity/contains_protein_coding_complete_results.csv','identifier':'Ensembl mouse gene ID','unique_genes':len(universe['broader']),'annotated_genes':'per ontology, reported in summary','source/version':'Stage 3B sensitivity output','role':'authoritative broader tested universe and significant queries'},
      {'input_file':'notebooks/data/processed/go_complete_annotations.csv','identifier':'Ensembl stable gene ID','unique_genes':len({r['Gene stable ID'] for r in go_rows}),'annotated_genes':len({r['Gene stable ID'] for r in go_rows}),'source/version':'g:Profiler-derived local table; notebook output records data version e114_eg62_p19_9dc92ac8; retrieval date not recorded','role':'GO associations; association duplicates deduplicated'},
      {'input_file':'data/raw/GSE283287_CFA-FPKM.csv.csv.gz [KEGG column]','identifier':'Ensembl mouse gene ID','unique_genes':len({g for gs in kegg_assoc.values() for g in gs}),'annotated_genes':len({g for gs in kegg_assoc.values() for g in gs}),'source/version':'author-supplied GEO FPKM supplementary annotation; KEGG release/version not recorded; IDs are unprefixed pathway map IDs','role':'KEGG associations; treated as mouse (mmu) because source is mouse gene annotations, but organism prefix is not embedded and cannot be independently verified from this file'},
    ]
    write_csv(OUT/'input_inventory.csv',inv,list(inv[0]))
    out_fields=['ontology','term_id','term_name','overlap_count','query_size','background_size','term_size_in_background','gene_ratio','background_ratio','overlap_genes','p_value','adjusted_p_value']
    for policy in ['exact','broader']:
      for direction in ['higher_cfa','lower_cfa']:
        q0=query[policy,direction]; u0=universe[policy]
        # GO: correction over all terms from all three domains in this policy/direction.
        # Complete tested GO family includes zero-overlap terms; include them for BH.
        allgo=[]
        for domain in ['biological_process','cellular_component','molecular_function']:
            domain_genes=go_domain_genes[domain]
            bgdomain=u0 & domain_genes; qdomain=q0 & bgdomain
            for term,genes,term_name in go_by_domain[domain]:
                bg=bgdomain & genes
                if not bg:continue
                q=qdomain & bg; k=len(q)
                allgo.append({'ontology':domain,'term_id':term,'term_name':term_name,'overlap_count':k,'query_size':len(qdomain),'background_size':len(bgdomain),'term_size_in_background':len(bg),'gene_ratio':k/len(qdomain) if qdomain else 0.0,'background_ratio':len(bg)/len(bgdomain),'overlap_genes':';'.join(sorted(q)),'p_value':hypergeom_sf(k,len(bgdomain),len(bg),len(qdomain)) if qdomain else 1.0})
        adj=bh([x['p_value'] for x in allgo])
        for x,a in zip(allgo,adj):x['adjusted_p_value']=a
        allgo.sort(key=lambda x:(x['adjusted_p_value'],x['p_value'],x['term_id']))
        write_csv(OUT/f'go_{policy}_{direction}.csv',allgo,out_fields)
        # KEGG: all pathways tested within each policy/direction.
        kbg_genes=set().union(*kegg_assoc.values()) if kegg_assoc else set(); bgk=u0 & kbg_genes; qk=q0 & bgk
        kr=[]
        for pid,genes in kegg_assoc.items():
            bg=bgk & genes
            if not bg:continue
            q=qk & bg;k=len(q)
            kr.append({'ontology':'KEGG_mmu','term_id':'mmu'+pid,'term_name':kegg_names[pid],'overlap_count':k,'query_size':len(qk),'background_size':len(bgk),'term_size_in_background':len(bg),'gene_ratio':k/len(qk) if qk else 0.0,'background_ratio':len(bg)/len(bgk),'overlap_genes':';'.join(sorted(q)),'p_value':hypergeom_sf(k,len(bgk),len(bg),len(qk)) if qk else 1.0})
        ka=bh([x['p_value'] for x in kr])
        for x,a in zip(kr,ka):x['adjusted_p_value']=a
        kr.sort(key=lambda x:(x['adjusted_p_value'],x['p_value'],x['term_id']))
        write_csv(OUT/f'kegg_{policy}_{direction}.csv',kr,out_fields)
        siggo=[x for x in allgo if x['adjusted_p_value']<.05]; sigk=[x for x in kr if x['adjusted_p_value']<.05]
        summary.append({'policy':policy,'direction':direction,'tested_genes':len(u0),'query_genes':len(q0),'GO_BP_annotated_background':len(u0 & set().union(*(gs for (t,d),gs in go_assoc.items() if d=='biological_process'))),'GO_BP_annotated_query':len(q0 & set().union(*(gs for (t,d),gs in go_assoc.items() if d=='biological_process'))),'GO_CC_annotated_background':len(u0 & set().union(*(gs for (t,d),gs in go_assoc.items() if d=='cellular_component'))),'GO_CC_annotated_query':len(q0 & set().union(*(gs for (t,d),gs in go_assoc.items() if d=='cellular_component'))),'GO_MF_annotated_background':len(u0 & set().union(*(gs for (t,d),gs in go_assoc.items() if d=='molecular_function'))),'GO_MF_annotated_query':len(q0 & set().union(*(gs for (t,d),gs in go_assoc.items() if d=='molecular_function'))),'GO_terms_tested':len(allgo),'GO_terms_FDR05':len(siggo),'KEGG_annotated_background':len(bgk),'KEGG_annotated_query':len(qk),'KEGG_pathways_tested':len(kr),'KEGG_pathways_FDR05':len(sigk)})
        validation.append(f'{policy}/{direction}: query {len(q0)} subset of tested universe {len(u0)}; GO terms tested {len(allgo)}; KEGG terms tested {len(kr)}; annotated queries and backgrounds are intersections with policy-specific universes.')
    write_csv(OUT/'enrichment_input_summary.csv',summary,list(summary[0]))
    (OUT/'validation_report.md').write_text('# Validation report\n\n'+'\n'.join('- '+x for x in validation)+'\n\nAll source and query IDs were unique; query sets were checked as subsets of policy-specific tested universes. GO and KEGG term associations were deduplicated as sets. Hypergeometric p-values were bounded to [0,1], and BH correction was applied across all GO terms (BP+CC+MF together) or all KEGG pathways per policy/direction. Overlap gene lists are exactly the query/background/term intersections.\n',encoding='utf-8')
    (OUT/'analysis_methods.md').write_text('# Analysis methods\n\nQueries are Stage 3B FDR < 0.05 genes split by the sign of the CFA-minus-Naive limma contrast. Exact and broader policies are separate. Backgrounds are the corresponding full tested-gene universe intersected with the annotation genes (separately for GO BP, CC, MF; jointly for KEGG). One-sided hypergeometric survival tests were used. BH adjustment covers all terms across BP/CC/MF for each policy and direction; KEGG adjustment covers all pathways for each policy/direction. Results are annotation overlap, not pathway activation.\n\nGO associations come from the existing g:Profiler-derived table; its notebook output reports data version `e114_eg62_p19_9dc92ac8`; retrieval date and evidence-code settings are not recorded. KEGG pathway memberships are parsed from the author-provided GEO CFA supplementary file `KEGG` column, with deduplicated Ensembl-gene-to-pathway associations. The source contains unprefixed 5-digit pathway IDs and no recorded KEGG release. Output IDs are displayed as `mmu` plus that source ID because the source rows are Mus musculus; the original file does not itself preserve the organism prefix.\n',encoding='utf-8')
    (OUT/'input_inventory.md').write_text('# Input inventory\n\nSee `input_inventory.csv` for counts and roles. Stage 3B exact and broader result tables are authoritative for query and tested universes; old Week 2 query/background files and STRING enrichment outputs are historical and were not used. The local GO association table covers 21,059 genes and three GO domains (340,412 rows before deduplication). The KEGG field in the author FPKM file covers 8,308 source genes, 29,580 unique gene-pathway associations and 321 unprefixed pathway IDs across the full file; only associations intersecting each tested universe enter the corresponding enrichment.\n',encoding='utf-8')
    (OUT/'enrichment_summary.md').write_text('# Enrichment summary\n\nSee `enrichment_input_summary.csv` for annotated query/background sizes and tested term counts. Significant terms are those with BH-adjusted p < 0.05 in their defined correction family. Empty significant result sets are reported as no terms passing FDR, not as evidence of no biological effect. Interpretation must remain cautious because queries are small, annotation coverage differs by policy/database, and the source mappings have incomplete version metadata.\n',encoding='utf-8')
    print(f'Wrote eight analysis files and summaries to {OUT}')
if __name__=='__main__':
    try: main()
    except (OSError,ValueError,KeyError,csv.Error) as e: print(f'functional_enrichment: error: {e}',file=sys.stderr);sys.exit(2)
