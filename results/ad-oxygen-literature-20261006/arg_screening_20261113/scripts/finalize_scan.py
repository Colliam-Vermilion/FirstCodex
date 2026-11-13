import json,re,pathlib,unicodedata,collections,hashlib
B=(pathlib.Path(__file__).resolve().parents[4] if pathlib.Path(__file__).parent.name=='scripts' else pathlib.Path('/workspace/FirstCodex'))/'results/ad-oxygen-literature-20261006';O=B/'arg_screening_20261113';S=json.load(open(O/'segments_all.json'));F=json.load(open(O/'file_scan_register.json'));FM={f['path']:f for f in F};PAT=json.load(open(O/'patterns.json'))
# Idempotently add OCR as additional layer; retain native text and its original location.
for path in S:S[path]=[s for s in S[path]if not str(s.get('text_method','')).startswith('Tesseract 5 eng 220dpi psm3')]
for q in json.load(open(O/'ocr_results.json')):
 if q['status']=='OCR completed':S[q['path']].append({'location':'PDF p'+str(q['pdf_page'])+' OCR','pdf_page':q['pdf_page'],'text':(B/q['ocr_file']).read_text(),'text_method':'Tesseract 5 eng 220dpi psm3; additional layer','ocr_source':q['ocr_file']})
# Hyphen variants are normalized, including Unicode punctuation. Expand specific markers without silently turning old suggested terms into executed searches.
PAT['expanded_resistance_context']=r'\bresistan\w*|\b(?:Resfams|ARDB|ARGminer|RGI|BacMet|aac\w*|aph\w*|acr[AB]|mex[ABEFXY]|oqx[AB]|oqxAB|mph[AB]|optrA|cfr|van[A-Z]|ampicillin|vancomycin|carbapenem\w*|multidrug|aminoglycoside\w*|tetracycline\w*|sulfonamide\w*|chloramphenicol|erythromycin|sulfamethoxazole|trimethoprim)\b|耐药|抗药|抗生素抗性'
def norm(t):
 t=unicodedata.normalize('NFKC',str(t));t=t.translate(str.maketrans({c:'-'for c in '‐‑‒–—−'}));return re.sub(r'\s+',' ',re.sub(r'(\w)[-\u00ad]\s*\n\s*(\w)',r'\1\2',t))
RX={k:re.compile(v,re.I)for k,v in PAT.items()};H=[]
for path,ss in S.items():
 for s in ss:
  t=norm(s['text'])
  for k,rx in RX.items():
   for m in rx.finditer(t):H.append({'record_id':FM[path]['record_id'],'path':path,'sha256':FM[path]['sha256'],'association':FM[path]['association'],'eligible_source':FM[path]['use_for_article_conclusion'],'location':s['location'],'kind':k,'term':m.group(),'context':t[max(0,m.start()-250):m.end()+650]})
(O/'hits_all.json').write_text(json.dumps(H,ensure_ascii=False,indent=2));(O/'patterns.json').write_text(json.dumps(PAT,ensure_ascii=False,indent=2));(O/'segments_all.json').write_text(json.dumps(S,ensure_ascii=False,indent=2))
old=json.load(open(O/'hits_expanded.json'));direct={'R06626','R08665','R09568','R12509','R12562','R12985','R13671','R13904'}
print('hit counts',collections.Counter(x['kind']for x in H))
for h in H:
 if 'OCR'in h['location'] and (h['kind']in['ARG_or_ARB_phrase','annotation_database','proxy','ARB_phenotype']or h['kind']=='expanded_resistance_context'and re.search('(?i)resistan|tet|sul|vancomycin',h['term'])):print(h['record_id'],h['location'],h['term'],h['context'][:750])
# Write candidate contexts with main phrases newly recognized by hyphen normalization.
for r in sorted({h['record_id']for h in H if h['kind']=='ARG_or_ARB_phrase'}):
 if r not in direct:
  hh=[h for h in H if h['record_id']==r and h['kind']=='ARG_or_ARB_phrase'];print('PHRASE',r,len(hh),hh[0]['location'],hh[0]['context'][:200])
