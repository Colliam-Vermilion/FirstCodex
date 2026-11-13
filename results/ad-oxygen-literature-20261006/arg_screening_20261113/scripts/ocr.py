import json,fitz,subprocess,concurrent.futures,pathlib,os
os.environ.setdefault('OMP_THREAD_LIMIT','1')
B=(pathlib.Path(__file__).resolve().parents[4] if pathlib.Path(__file__).parent.name=='scripts' else pathlib.Path('/workspace/FirstCodex'))/'results/ad-oxygen-literature-20261006';O=B/'arg_screening_20261113';D=O/'parsed_gaps';Q=json.load(open(O/'ocr_queue.json'))
def one(q):
 key=q['sha256'][:16]+'_p'+str(q['pdf_page']);dst=D/(key+'.txt')
 try:
  if not dst.exists():
   d=fitz.open(B/q['path']);im=d[q['pdf_page']-1].get_pixmap(dpi=220);p=pathlib.Path('/tmp')/(key+'.png');im.save(p)
   a=subprocess.run(['tesseract',str(p),'stdout','-l','eng','--psm','3'],capture_output=True,text=True,timeout=150);dst.write_text(a.stdout);p.unlink();q.update(status='OCR completed',characters=len(a.stdout),ocr_file=str(dst.relative_to(B)))
  else:q.update(status='OCR completed',characters=len(dst.read_text()),ocr_file=str(dst.relative_to(B)))
 except Exception as e:q.update(status='OCR failed',error=str(e))
 print(q['record_id'],q['pdf_page'],q['status'],q.get('characters'),flush=True);return q
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:r=list(ex.map(one,Q))
(O/'ocr_results.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
