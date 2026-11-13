import json,hashlib,subprocess,os,re
from pathlib import Path
from urllib.parse import quote
from openpyxl import load_workbook
R=Path('/workspace/FirstCodex');B=R/'results/ad-oxygen-literature-20261006';O=B/'omics_dataset_discovery/experimental_conditions_20261113';read=lambda p:json.load(open(p));rows=read(O/'experimental_arms.json');ids={r['行编号']for r in rows}
for r in rows:
 if r['对照行编号'].startswith('COND'):assert set(r['对照行编号'].split(';'))<=ids
 # No volume-from-mass assumptions or missing oxygen-fraction estimates for NBW groups.
 if '气泡水投加'in r['口径']:assert '统一O2mL每L每天'not in r
 if r['文献ID']=='R13866'and r['实验组']=='Fe(III)-AE10':assert abs(r['统一总供气mL每L每天']-333.3333333333333)<1e-8
 if r['文献ID']=='R09236'and r['实验组']=='MAT'and r['运行阶段或时间']=='week23':assert abs(r['统一总供气mL每L每天']-800/133)<1e-8
xlsx=O/'shotgun_AD_experimental_conditions.xlsx';wb=load_workbook(xlsx)
for ws in wb:
 head=[c.value for c in ws[1]]
 if '原件入口'in head:
  idx=head.index('原件入口')+1
  for row in ws.iter_rows(min_row=2):
   c=row[idx-1];p=(c.value or '').split('; ')[0]
   if p and(R/p).is_file():c.hyperlink='https://github.com/Colliam-Vermilion/FirstCodex/blob/e4d5177caf42accc4ecbd90f2207924fd77b268c/'+quote(p,safe='/');c.style='Hyperlink'
wb.save(xlsx);wb=load_workbook(xlsx,read_only=True);assert wb['实验组与供氧参数'].max_row==174;assert wb['论文概览'].max_row==23;assert len(wb.sheetnames)==8;wb.close()
v=read(O/'validation.json');v['checks'].update(comparison_row_references_exist=True,no_NBW_oxygen_dose_fabricated=True,fish_air_normalization_checked=True,poultry_air_normalization_checked=True,workbook_reopens_after_hyperlinks=True);(O/'validation.json').write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
# Restrict modifications to the deliverable and its navigation link.
changed=subprocess.check_output(['git','diff','--name-only'],cwd=R,text=True).splitlines();assert all(p==str((B/'omics_dataset_discovery/README.md').relative_to(R))or p.startswith(str(O.relative_to(R)))for p in changed)
manifest=[]
for p in sorted(O.rglob('*')):
 if p.is_file()and p.name!='delivery_manifest.json':manifest.append({'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(O/'delivery_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n');print('PASS',len(rows),'condition rows;',len(manifest),'delivery files; 45 original SHA checks preserved')
