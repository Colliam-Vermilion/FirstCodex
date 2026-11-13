import json,re,hashlib,zipfile,io,csv,unicodedata,subprocess,concurrent.futures,time
from pathlib import Path
import fitz
from openpyxl import load_workbook
R=(Path(__file__).resolve().parents[4] if Path(__file__).parent.name=='scripts' else Path('/workspace/FirstCodex'));B=R/'results/ad-oxygen-literature-20261006';O=B/'arg_screening_20261113';O.mkdir(exist_ok=True);(O/'checkpoints').mkdir(exist_ok=True);(O/'parsed_gaps').mkdir(exist_ok=True)
def read(p):return json.load(open(p))
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
S={r['record_id']:r for r in read(B/'omics_screening/screening_records.json')};P=[r for r in read(B/'inventory/merge_20261023/paper_status.json')if r['verified_fulltext']];assert len(P)==388 and {p['record_id']for p in P}=={r['record_id']for r in S.values()if r['verified_fulltext']}
A=read(B/'inventory/assets.json');AI={a['canonical_path']:a for a in A};pending={p['path']:p for p in read(B/'omics_screening/pending_related.json')if p.get('issue_type')=='附件唯一归属待核实'}
cache={}
for d in ['parsed','parsed_attachments']:
 for f in (B/'omics_screening'/d).glob('*.json'):
  z=read(f);cache[z.get('source_sha256')]=(f,z)
# Older extraction metadata binds pages/chunks to exact source SHA.
for f in (B/'papers').glob('*/extracted/*/chunks.jsonl'):
 try:
  first=json.loads(f.open().readline());h=first.get('source_sha256');pf=f.parent/'pages.jsonl'
  if h not in cache and pf.exists():cache[h]=(pf,{'pages':[json.loads(l)for l in pf.open()if l.strip()]})
  elif h not in cache:cache[h]=(f,{'chunks':[json.loads(l)for l in f.open()if l.strip()]})
 except Exception:pass
PAT={
 'ARG_or_ARB_phrase':r'antibiotic[-\s]+resistan\w*|antimicrobial[-\s]+resistan\w*|resistan\w*[-\s]+gene\w*|\bresistom\w*|\bARGs?\b|\bARB\b|\bAMR\b|抗生素.{0,8}(?:抗性|耐药)|耐药(?:菌|性)|抗性基因',
 'annotation_database':r'\bCARD\b|\bResFinder\b|\bARG[- ]?OAP\b|\bSARG\b|\bMEGARes\b|\bDeepARG\b|Comprehensive Antibiotic Resistance Database',
 'named_gene':r'\b(?:sul[123]|tet\s*\(?[A-Z][A-Z0-9]?\)?|erm\s*\(?[A-Z]\)?|bla(?:[A-Z][A-Z0-9_-]{0,12})?|qnr[ABSCD]|aac\(?[36]|aph\(?[23]|aadA\d*|dfrA\d*|cat[AB]\d*|cmlA\d*|floR|str[AB]|van[ABCD]|mec[AC]|mcr[- ]?[1-9]|mef[AE]|msr[AD])\b',
 'ARB_phenotype':r'antibiotic susceptibility|antimicrobial susceptibility|minimum inhibitory concentration|\bMIC\b|Kirby[- ]Bauer|(?:disk|disc)[- ]diffusion|antibiogram|resistan\w*[-\s]+bacteri\w*|\bCLSI\b|\bEUCAST\b',
 'proxy':r'\bintI[12]\b|\bintegron\w*|\bplasmid\w*|mobile genetic element\w*|\bMGEs?\b|\bqacE(?:delta|Δ)?1?\b|antibiotic\w*|antimicrobial\w*'}
RX={k:re.compile(v,re.I)for k,v in PAT.items()}
def norm(t):return re.sub(r'\s+',' ',re.sub(r'(\w)[-\u00ad]\s*\n\s*(\w)',r'\1\2',unicodedata.normalize('NFKC',str(t))))
OCR=[];FILES=[];HITS=[];SEG={};ERR=[]
def segments(z):
 if z.get('pages'):return [{'location':'PDF p'+str(p['pdf_page']),'pdf_page':p['pdf_page'],'text':p['text'],'text_method':p.get('text_method',z.get('parser','saved native'))}for p in z['pages']]
 if z.get('paragraphs'):return [{'location':'DOCX paragraph '+str(i+1),'text':t}for i,t in enumerate(z['paragraphs'])]
 if z.get('worksheets'):return [{'location':s['name']+'!'+c['cell'],'text':str(c['value'])}for s in z['worksheets']for c in s['cells']]
 if z.get('chunks'):return [{'location':str(c.get('location',i+1)),'text':c['text']}for i,c in enumerate(z['chunks'])]
 if z.get('text'):return [{'location':'saved full text; '+str(z.get('parser')),'text':z['text']}]
 return []
def extract(p,sha):
 if sha in cache:
  f,z=cache[sha];sg=segments(z)
  if sg and sum(len(x['text'])for x in sg)>0:return sg,'reused SHA-bound '+str(f.relative_to(B))
 ext=p.suffix.lower()
 if ext=='.pdf':
  d=fitz.open(p);return [{'location':'PDF p'+str(i+1),'pdf_page':i+1,'text':pg.get_text(),'text_method':'PyMuPDF native'}for i,pg in enumerate(d)],'native PDF'
 if ext=='.docx':
  from docx import Document
  import xml.etree.ElementTree as ET
  z=zipfile.ZipFile(p);root=ET.fromstring(z.read('word/document.xml'));ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};return [{'location':'DOCX paragraph '+str(i+1),'text':''.join(x.itertext())}for i,x in enumerate(root.findall('.//w:p',ns))],'DOCX XML paragraphs incl tables'
 if ext in ['.xlsx','.xls']:
  wb=load_workbook(p,read_only=True,data_only=False)if ext=='.xlsx'else None
  if not wb:
   import xlrd
   wb=xlrd.open_workbook(p);return [{'location':s.name+' R'+str(i+1),'text':' | '.join(str(v)for v in s.row_values(i))}for s in wb.sheets()for i in range(s.nrows)],'xlrd'
  result=[]
  for s in wb:
   for row in s:
    cells=[c for c in row if c.value is not None]
    if cells:result.append({'location':s.title+'!'+cells[0].coordinate+':'+cells[-1].coordinate,'text':' | '.join(str(c.value)for c in cells)})
  wb.close();return result,'openpyxl all nonempty rows incl formulas'
 if ext in ['.txt','.csv']:
  b=p.read_bytes()
  for enc in ['utf-8-sig','utf-16','gb18030','latin1']:
   try:t=b.decode(enc);break
   except UnicodeError:pass
  return [{'location':'line '+str(i+1),'text':t}for i,t in enumerate(t.splitlines())],'decoded lines'
 if ext in ['.jpg','.jpeg','.png','.tif','.tiff']:
  t=subprocess.run(['tesseract',str(p),'stdout','-l','eng','--psm','3'],capture_output=True,text=True,timeout=120);return [{'location':'image OCR','text':t.stdout}],'tesseract image OCR'
 raise ValueError('Unsupported format '+ext+' and no reusable parser cache')
for n,paper in enumerate(sorted(P,key=lambda x:x['record_id']),1):
 rid=paper['record_id'];ss=S[rid];paths=list(dict.fromkeys(paper['main_paths']+ss['fulltext_paths']+ss['supplementary_paths']));lock={**paper,'current_screening':ss,'locked_main_paths':paper['main_paths']};
 if n==1:LOCK=[]
 LOCK.append(lock)
 for path in paths:
  p=B/path;a=AI.get(path,{});sha=hashlib.sha256(p.read_bytes()).hexdigest();role='main'if path in paper['main_paths']or '/fulltext/'in path else 'supplementary';pend=pending.get(path);assoc='verified main'if role=='main'else'prior resolved: '+pend.get('resolution','')if pend and pend.get('resolution_status')=='已解决'else'identity pending; scan quarantined'if pend else a.get('association_status','not explicitly verified')
  row={'record_id':rid,'path':path,'sha256':sha,'bytes':p.stat().st_size,'role':role,'association':assoc,'use_for_article_conclusion':role=='main'or('pending'not in assoc and 'not explicitly'not in assoc),'format':p.suffix.lower(),'segments':0,'status':'pending'}
  try:
   if p.suffix.lower()=='.zip':
    z=zipfile.ZipFile(p);row.update(status='ZIP container; supported members scanned separately',members=z.namelist());FILES.append(row)
    for info in z.infolist():
     if info.is_dir()or'__MACOSX'in info.filename:continue
     if Path(info.filename).suffix.lower()not in ['.pdf','.docx','.doc','.xlsx','.xls','.txt','.csv','.jpg','.png']:
      ERR.append({**row,'member':info.filename,'issue':'ZIP member format outside parsers; retained gap'});continue
     tmp=Path('/tmp/arg_zip')/sha[:12]/Path(info.filename).name;tmp.parent.mkdir(parents=True,exist_ok=True);tmp.write_bytes(z.read(info));ms=hashlib.sha256(tmp.read_bytes()).hexdigest()
     try:sg,method=extract(tmp,ms);key=path+'::'+info.filename;SEG[key]=sg;FILES.append({**row,'path':key,'member':info.filename,'sha256':ms,'status':'parsed ZIP member','parser':method,'segments':len(sg),'bytes':info.file_size})
     except Exception as e:ERR.append({**row,'member':info.filename,'issue':str(e)})
    continue
   sg,method=extract(p,sha);row.update(status='parsed',parser=method,segments=len(sg),text_characters=sum(len(x['text'])for x in sg));SEG[path]=sg
   if p.suffix.lower()=='.pdf':
    d=None
    for seg in sg:
     t=seg['text'];pg=seg.get('pdf_page')
     if not pg:continue
     bad=len(t)<80 or t.count('\ufffd')>max(3,len(t)*.03)
     if bad:
      if d is None:d=fitz.open(p)
      page=d[pg-1];imagearea=sum(r.get_area()for im in page.get_images(full=True)for r in page.get_image_rects(im[0]));ratio=imagearea/max(page.rect.get_area(),1)
      if ratio>.15 or t.count('\ufffd')>3:OCR.append({'path':path,'record_id':rid,'pdf_page':pg,'sha256':sha,'image_area_ratio':ratio,'reason':'low/abnormal text with raster content'})
      else:seg['low_text_disposition']='low text; no substantial raster image; no hidden scan text inferred'
   FILES.append(row)
  except Exception as e:row.update(status='parse failure',error=str(e));FILES.append(row);ERR.append({**row,'issue':str(e)})
 if n%20==0:dump(O/'checkpoints'/f'SCAN{n:03d}.json',{'papers_scanned':n,'files':len(FILES),'ocr_pending':len(OCR)});print('SCANNED',n,len(FILES),'OCR queue',len(OCR),flush=True)
# Additional OCR selected after the context-quality review; native fragments remain preserved.
for rid,pages in [('R02274',range(1,11)),('R06611',[42]),('R11844',[7])]:
 f=next(f for f in FILES if f['record_id']==rid and f['role']=='main')
 for pg in pages:
  if not any(q['path']==f['path']and q['pdf_page']==pg for q in OCR):OCR.append({'path':f['path'],'record_id':rid,'pdf_page':pg,'sha256':f['sha256'],'reason':'additional OCR selected after fragmented-text context review'})
dump(O/'locked_388.json',LOCK);dump(O/'file_scan_register.json',FILES);dump(O/'parse_gaps.json',ERR);dump(O/'ocr_queue.json',OCR);dump(O/'segments_all.json',SEG);dump(O/'patterns.json',PAT)
# This checkpoint deliberately precedes human context review and does not assign relevance.
def findhits():
 hits=[];fm={x['path']:x for x in FILES}
 for path,sg in SEG.items():
  for seg in sg:
   t=norm(seg['text'])
   for k,rx in RX.items():
    for m in rx.finditer(t):hits.append({'record_id':fm[path]['record_id'],'path':path,'sha256':fm[path]['sha256'],'association':fm[path]['association'],'eligible_source':fm[path]['use_for_article_conclusion'],'location':seg['location'],'kind':k,'term':m.group(),'context':t[max(0,m.start()-250):m.end()+650]})
 return hits
HITS=findhits();dump(O/'hits_all.json',HITS)
print('FINISH',len(P),'papers',len(FILES),'files/members',len(HITS),'hits','OCR',len(OCR),'gaps',len(ERR),flush=True)
