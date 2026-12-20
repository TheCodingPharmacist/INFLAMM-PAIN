#!/usr/bin/env python3
"""Create structural inventory from existing project AlphaFold and metadata assets."""
import csv, re
from pathlib import Path
from Bio.PDB import MMCIFParser
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'results/structural_screening_24'
assets=ROOT/'data/processed/structures'
targets='Scn10a Fgf13 Ngfr Grin1 Ntrk2 Edn1 Tgfb1 Map2k1 Prkaca Ppp3ca Rac1 Src Akt1 Mtor Pten Braf Fgfr1 Ephb2 Epha4 Slc8a3 Kcnj11 Cplx1 Snapin Kif5a'.split()
def tab(file):
 with open(file,newline='') as f:return {r['gene']:r for r in csv.DictReader(f)}
seq=tab(ROOT/'results/tables/shortlisted_protein_sequence_metadata.csv'); conf=tab(ROOT/'results/tables/alphafold_confidence_assessment.csv')
rows=[]
for gene in targets:
 s=seq.get(gene,{}); c=conf.get(gene,{})
 matches=list((assets/'alphafold').glob(gene+'_*.cif'))
 model=matches[0] if matches else None
 residues=''; chains=0; err=''
 if model:
  try:
   st=MMCIFParser(QUIET=True).get_structure(gene,str(model));
   for ch in st[0]:
    aa=[x for x in ch if x.id[0]==' ' and x.resname not in ('HOH',)];
    if aa: chains+=1; residues+= ''.join('X' for _ in aa)
  except Exception as e: err=str(e)
 rows.append({'gene_symbol':gene,'mouse_uniprot_accession':s.get('uniprot_accession','Missing'),'protein_name':s.get('protein_name','Missing'),'protein_length':s.get('uniprot_reported_length','Missing'),'model_file':str(model.relative_to(ROOT)) if model else 'Unavailable','modelled_residues':c.get('residues_modelled','Unavailable'),'mean_pLDDT':c.get('mean_pLDDT','Unavailable'),'median_pLDDT':c.get('median_pLDDT','Unavailable'),'fraction_pLDDT_below50_pct':c.get('below_50_percent','Unavailable'),'parse_status':'Parsed' if model and not err else ('Parse failed: '+err if err else 'No model'),'experimental_structures':'Not yet screened in this inventory stage','bound_ligand':'Not yet screened','native_redocking':'Not attempted: experimental ligand-bound structure not yet established','structural_feasibility':'Provisional; predicted model available' if model else 'Insufficient evidence','limitations':'AlphaFold prediction; local pocket/domain evaluation pending; no experimental structure search completed'})
with open(OUT/'target_structure_screening.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print('Wrote',len(rows),'targets')
