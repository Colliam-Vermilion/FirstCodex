import json,pathlib,hashlib,gzip,re,ast,collections,subprocess
from openpyxl import load_workbook
R=(pathlib.Path(__file__).resolve().parents[4] if pathlib.Path(__file__).parent.name=='scripts' else pathlib.Path('/workspace/FirstCodex'));B=R/'results/ad-oxygen-literature-20261006';O=B/'arg_screening_20261113';V={};errors=[]
def read(n):return json.load(open(O/n))
P=read('locked_388.json');F=read('file_scan_register.json');D=read('direct_studies.json');S=read('paper_screening_status_388.json');summary=read('summary.json');G=read('attachment_gaps.json');A={a['canonical_path']:a for a in json.load(open(B/'inventory/assets.json'))}
ids={p['record_id']for p in P};assert len(ids)==388
assert ids=={x['文献ID']for x in S};assert len(D)==8 and len({d['DOI'].lower()for d in D})==8
assert sum(d['ARB实测'].startswith('是')for d in D)==1
V['locked_ids_388_and_status_coverage']=True
orig=[]
for f in F:
 if '::'in f['path']:continue
 p=B/f['path'];h=hashlib.sha256(p.read_bytes()).hexdigest();assert h==f['sha256']and p.stat().st_size==f['bytes']
 if f['path']in A:assert h==A[f['path']]['sha256']
 orig.append(f['path'])
for p in P:
 actual={f['sha256']for f in F if f['path']in p['main_paths']};assert actual==set(p['main_sha256'])
V['original_files_rehashed_unchanged']=len(orig);V['main_file_SHA_matches_locked_inventory']=True
for m in read('input_source_manifest.json'):assert hashlib.sha256((B/m['source']).read_bytes()).hexdigest()==m['sha256']
V['legacy_classification_and_status_inputs_unchanged']=True
wb=load_workbook(O/'ARG_screening_388_fulltexts.xlsx',read_only=False,data_only=False)
assert wb['直接ARG／ARB研究'].max_row==9;assert wb['388篇逐篇筛查状态'].max_row==389;assert wb['供氧比较与归因'].max_row==32;assert wb['附件及解析缺口'].max_row==len(G)+1
bookids={wb['388篇逐篇筛查状态'].cell(i,1).value for i in range(2,390)};assert bookids==ids
links=0
for ws in wb:
 for row in ws:
  for c in row:
   if c.hyperlink:
    assert (O/c.hyperlink.target).is_file(),(ws.title,c.coordinate,c.hyperlink.target);links+=1
V['workbook_sheets_and_data_rows']={s.title:s.max_row-1 for s in wb};V['valid_workbook_relative_links']=links
for p in [O/'README.md',*list((O/'evidence_cards').glob('*.md'))]:
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if '://'in target or target.startswith('#')or (p.parent/target).resolve()==(O/'validation.json').resolve():continue
  assert (p.parent/target.split('#')[0]).exists(),(p,target)
V['README_and_8_evidence_card_links_valid']=True
cnt=0;reviewids=set();unknown=0
with gzip.open(O/'hit_contexts.jsonl.gz','rt',encoding='utf8')as f:
 for line in f:
  h=json.loads(line);assert h['record_id']in ids and h['screening_interpretation'];cnt+=1;reviewids.add(h['record_id']);unknown+=not h['eligible_source']
V['retained_occurrence_log_entries_not_study_count']=cnt;V['papers_with_logged_occurrences']=len(reviewids);V['quarantined_hit_occurrences']=unknown
for p in (O/'scripts').glob('*.py'):ast.parse(p.read_text())
V['saved_scripts_syntax_valid']=True
V['pending_files_count_matches']=sum(not f['use_for_article_conclusion']for f in F)==51
V['unresolved_gaps_are_retained']=len(G)
V['OCR_pages_completed']=len(read('ocr_results.json'));assert V['OCR_pages_completed']==46
V['scope_and_counts']=summary
V['validation_status']='passed';V['date']='2026-11-13'
(O/'validation.json').write_text(json.dumps(V,ensure_ascii=False,indent=2)+'\n')
(O/'checkpoints/FINAL388.json').write_text(json.dumps({'papers_completed':388,'direct_ARG_confirmed':8,'ARB_only_confirmed':0,'ARG_and_ARB':1,'conventional_microaeration_compared':3,'air_NBW_compared_separately':2,'unresolved_attachment_tasks':len(G),'next':'attachment_gaps.json; no unscreened papers','validation':'validation.json'},ensure_ascii=False,indent=2)+'\n')
print(json.dumps(V,ensure_ascii=False,indent=2))
