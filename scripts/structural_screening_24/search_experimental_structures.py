#!/usr/bin/env python3
import csv,json,time,logging,requests
from pathlib import Path
from Bio import SeqIO
from Bio.Align import PairwiseAligner
ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/'results/structural_screening_24'; OUT.mkdir(exist_ok=True,parents=True)
logging.basicConfig(filename=OUT/'experimental_structure_search.log',level=logging.INFO,format='%(asctime)s %(levelname)s %(message)s'); log=logging.getLogger(); log.addHandler(logging.StreamHandler())
FA=ROOT/'data/processed/protein_sequences/shortlisted_mouse_proteins.fasta'; genes='Scn10a Fgf13 Ngfr Grin1 Ntrk2 Edn1 Tgfb1 Map2k1 Prkaca Ppp3ca Rac1 Src Akt1 Mtor Pten Braf Fgfr1 Ephb2 Epha4 Slc8a3 Kcnj11 Cplx1 Snapin Kif5a'.split()
seqs={r.id.split('|')[0].split('_')[0]:str(r.seq) for r in SeqIO.parse(FA,'fasta')}
with open(ROOT/'results/tables/shortlisted_protein_sequence_metadata.csv') as f: acc={r['gene']:r['uniprot_accession'] for r in csv.DictReader(f)}
s=requests.Session(); s.headers['User-Agent']='INFLAMM-PAIN/Phase2 structure discovery'
def req(method,url,**kw):
 for i in range(3):
  try:
   x=s.request(method,url,timeout=45,**kw); x.raise_for_status(); return x.json()
  except Exception as e: log.warning('%s %s try %d: %s',method,url,i+1,e); time.sleep(i+1)
 return None
def write(hits,summ,details):
 for fn,rows in [('experimental_structure_hits.csv',hits),('experimental_structure_summary.csv',summ)]:
  with open(OUT/fn,'w',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(rows[0]) if rows else ['gene_symbol']);w.writeheader();w.writerows(rows)
 (OUT/'structure_search_details.json').write_text(json.dumps(details,indent=2))
al=PairwiseAligner();al.mode='local';al.match_score=2;al.mismatch_score=-1;al.open_gap_score=-8;al.extend_gap_score=-.5
hits=[];summ=[];details={}
for ix,g in enumerate(genes,1):
 log.info('[%d/24] %s',ix,g); seq=seqs.get(g,''); raw=req('POST','https://search.rcsb.org/rcsbsearch/v2/query',json={'query':{'type':'terminal','service':'sequence','parameters':{'evalue_cutoff':1000,'identity_cutoff':20,'target':'pdb_protein_sequence','value':seq}},'return_type':'polymer_entity','request_options':{'return_all_hits':True,'results_content_type':['experimental'],'paginate':{'start':0,'rows':500}}}) if seq else None
 details[g]={'sequence_length':len(seq),'mouse_query':raw,'entity_metadata':[]}; err='' if raw else 'Sequence query failed or sequence missing'; ids=[x['identifier'] for x in (raw or {}).get('result_set',[]) if x.get('identifier')]; cand=[]
 for ident in ids:
  try:
   pdb,eid=ident.split('_'); ent=req('GET',f'https://data.rcsb.org/rest/v1/core/polymer_entity/{pdb}/{eid}'); entry=req('GET',f'https://data.rcsb.org/rest/v1/core/entry/{pdb}')
   if not ent: continue
   p=ent.get('entity_poly',{}); ps=p.get('pdbx_seq_one_letter_code_can','').replace('\n','').replace(' ','').replace('-',''); identity=coverage=0
   if ps:
    a=al.align(seq,ps)[0]; pairs=a.aligned; matches=aligned=0
    for (a0,b),(c,d) in zip(*pairs):
     n=min(b-a0,d-c); aligned+=n; matches+=sum(seq[a0+k]==ps[c+k] for k in range(n))
    identity=matches/max(1,aligned);coverage=aligned/max(1,len(seq))
   info=entry or {}; title=info.get('struct',{}).get('title',''); methods=';'.join(q.get('method','') for q in info.get('exptl',[]));res=';'.join(map(str,info.get('rcsb_entry_info',{}).get('resolution_combined') or []));org=';'.join(x.get('ncbi_scientific_name','') for x in ent.get('rcsb_entity_source_organism',[])); chains=ent.get('rcsb_polymer_entity_container_identifiers',{}).get('auth_asym_ids',[])
   row={'gene_symbol':g,'mouse_uniprot_accession':acc.get(g,'NA'),'pdb_id':pdb,'polymer_entity_id':eid,'chain_asym_ids':';'.join(chains),'protein_name':p.get('pdbx_description',''),'source_organism':org,'experimental_method':methods,'resolution_A':res,'title':title,'entity_sequence_length':len(ps),'target_identity_local_pct':round(identity*100,2),'target_coverage_pct':round(coverage*100,2),'construct_sequence':p.get('pdbx_seq_one_letter_code',''),'ligand_status':'Not evaluated atom-instance level in discovery phase','relevance_class':'Mouse candidate sequence hit' if 'Mus musculus' in org else 'Potential ortholog/homolog; species identity verification required','metadata_url':f'https://www.rcsb.org/structure/{pdb}'}
   cand.append(row);hits.append(row); details[g]['entity_metadata'].append({'entity':ident,'polymer_entity':ent,'entry':info})
  except Exception as e: log.warning('%s %s metadata failed: %s',g,ident,e)
 relevant=[x for x in cand if x['target_identity_local_pct']>=25 and x['target_coverage_pct']>=15]; relevant.sort(key=lambda x:('Mus musculus' in x['source_organism'],x['target_coverage_pct'],x['target_identity_local_pct']),reverse=True); b=relevant[0] if relevant else None
 summ.append({'gene_symbol':g,'mouse_uniprot_accession':acc.get(g,'NA'),'query_sequence_length':len(seq),'query_status':'completed' if raw else err,'all_sequence_hits':len(cand),'preliminary_qualifying_hits':len(relevant),'best_pdb_id':b['pdb_id'] if b else 'None found at preliminary cutoff','best_entity':b['polymer_entity_id'] if b else 'NA','best_species':b['source_organism'] if b else 'NA','best_identity_pct':b['target_identity_local_pct'] if b else 'NA','best_coverage_pct':b['target_coverage_pct'] if b else 'NA','ligand_assessment':'Pending detailed ligand-instance review','redocking_opportunity':'Undetermined; no docking performed'})
 write(hits,summ,details)
log.info('Completed %d targets; %d sequence-hit entities',len(summ),len(hits))
