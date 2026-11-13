import fitz,json,zipfile,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
R=Path('/workspace/FirstCodex');B=R/'results/ad-oxygen-literature-20261006';O=B/'omics_dataset_discovery/experimental_conditions_20261113';(O/'parsed').mkdir(parents=True,exist_ok=True)
S={r['record_id']:r for r in json.load(open(B/'omics_screening/screening_records.json'))};A=json.load(open(B/'omics_dataset_discovery/existing_articles_availability_audit.json'));assets=[]
for a in A:
 rid=a['paper_id'];r=S[rid];sources=[]
 for rel in r['fulltext_paths']+r['supplementary_paths']:
  p=B/rel;h=hashlib.sha256(p.read_bytes()).hexdigest();z={'id':rid,'path':str(p.relative_to(R)),'sha256':h,'bytes':p.stat().st_size}
  if p.suffix=='.pdf':
   d=fitz.open(p);data=[{'pdf_page':i+1,'text':pg.get_text()}for i,pg in enumerate(d)];z['pages']=len(d);f=O/'parsed'/f'{rid}_{h[:12]}.json';f.write_text(json.dumps(data,ensure_ascii=False,indent=2));z['parsed']=str(f.relative_to(R))
  elif p.suffix=='.docx':
   root=ET.fromstring(zipfile.ZipFile(p).read('word/document.xml'));ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};data=[{'paragraph':i+1,'text':''.join(el.itertext())}for i,el in enumerate(root.findall('.//w:p',ns))];f=O/'parsed'/f'{rid}_{h[:12]}.json';f.write_text(json.dumps(data,ensure_ascii=False,indent=2));z['parsed']=str(f.relative_to(R))
  elif p.suffix=='.zip':z['members']=zipfile.ZipFile(p).namelist()
  assets.append(z)
(O/'source_assets.json').write_text(json.dumps(assets,ensure_ascii=False,indent=2));print(len(A),'papers',len(assets),'sources',str(O))
