import json,re,pathlib,unicodedata,collections
O=(pathlib.Path(__file__).resolve().parents[4] if pathlib.Path(__file__).parent.name=='scripts' else pathlib.Path('/workspace/FirstCodex'))/'results/ad-oxygen-literature-20261006/arg_screening_20261113';S=json.load(open(O/'segments_all.json'));F={f['path']:f for f in json.load(open(O/'file_scan_register.json'))};hits=[]
pat=r'\b(?:resistan\w*|susceptibility|Resfams|RGI|BacMet|ARDB|ARGminer|ARGs_OAP|ampicillin|vancomycin|carbapenem\w*|multidrug|aminoglycoside\w*|tetracycline\w*|sulfonamide\w*|chloramphenicol|erythromycin|sulfamethoxazole|trimethoprim|aac\w*|aph\w*|acr[AB]|mex[ABEFXY]|oqx[AB]|oqxAB|mph[AB]|optrA|cfr|erm\([A-Z]\)|tet\([A-Z]\))\b|耐药|抗药|抗生素抗性'
rx=re.compile(pat,re.I)
for path,ss in S.items():
 for s in ss:
  t=re.sub(r'\s+',' ',unicodedata.normalize('NFKC',s['text']))
  for m in rx.finditer(t):hits.append({'record_id':F[path]['record_id'],'path':path,'location':s['location'],'eligible_source':F[path]['use_for_article_conclusion'],'term':m.group(),'context':t[max(0,m.start()-200):m.end()+650]})
(O/'hits_expanded.json').write_text(json.dumps(hits,ensure_ascii=False,indent=2))
# Relevant nontrivial matches not generic resistance to oxygen/compound/metagenome biochemical enzymes
for r in sorted(set(x['record_id']for x in hits)):
 hh=[h for h in hits if h['record_id']==r and (re.search(r'(?i)(multidrug|(?:antibiotic|antimicrobial|tetracycline|sulfonamide|ampicillin|vancomycin|chloramphenicol|erythromycin|sulfamethoxazole|trimethoprim|aminoglycoside|drug).{0,45}resistan|resistan.{0,45}(?:antibiotic|antimicrobial|drug)|Resfams|ARDB|RGI|耐药|抗药)',h['context']))]
 if hh and r not in ['R06626','R08665','R09568','R12509','R12562','R12985','R13671','R13904']:
  print(r,len(hh))
  seen=set()
  for h in hh:
   if h['location']in seen:continue
   seen.add(h['location']);print(h['location'],h['context'][:750])
