"""python index.py NAV.csv DATA_CHECKOUT REVIEW_CHECKOUT"""
import csv,hashlib,sys,re,subprocess,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
nav,data,review=map(Path,sys.argv[1:])
D=Path('results/ad-oxygen-literature-20261006')
out=review/'review_synthesis'
out.mkdir(exist_ok=True)
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(name,rows):
 with (out/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def sha(p):return subprocess.check_output(['git','-C',str(p),'rev-parse','HEAD'],text=True).strip()
db=sha(data);rv='b6918970754081a45ea13f93142a45846be7b323'
url='https://github.com/Colliam-Vermilion/FirstCodex/blob/'
catalog=D/'final_results/ad_oxygen_download_review_utf8.csv'
records=read(data/catalog); lib={r['稳定记录ID']:r for r in records}
rows=read(nav);keys=list(rows[0]); ids=[r[keys[0]] for r in rows]
assert hashlib.sha256(('\n'.join(sorted(ids))+'\n').encode()).hexdigest()=='0b81c63e7e380981aad3fdd5ee7f2e6e5e224f62cfbb7577283382357a469d98'
def inspect(p):
 if not (data/p).is_file():return '路径缺失'
 if not p.lower().endswith('.pdf'):return '非PDF；需人工打开'
 try:
  s=subprocess.run(['pdftotext','-f','1','-l','3',str(data/p),'-'],capture_output=True,timeout=45)
  return '前三页有文本层' if len(s.stdout.strip())>250 else '前三页文本不足'
 except subprocess.TimeoutExpired:return '提取超时'
S=[];C=[];assets=[]
paths=sorted({p for r in rows for p in r[keys[9]].split(' | ') if p})
with ThreadPoolExecutor(5) as ex: checks=dict(zip(paths,ex.map(inspect,paths)))
for r in rows:
 i,order,question,cat,title,year,doi,typ,locked,raw,alen,prop,match,omics,arg,hit=r.values()
 l=lib[i];assert l['最终分类'].startswith(cat[0])
 ps=raw.split(' | ') if raw else [];link=url+db+'/'+quote(ps[0] if ps else str(catalog))
 for n,p in enumerate(ps,1):assets.append(dict(文件键=f'{i}-{n}',文献ID=i,路径=p,文件检查=checks[p],固定链接=url+db+'/'+quote(p)))
 S.append(dict(文献ID=i,固定队列='是',原分类=cat,题名=title,作者=l['作者'],年份=year,DOI=doi.strip().lower(),载体=typ,别名=l['合并候选ID别名'],旧清单=locked,文件数=len(ps),版本及路径=raw,可读性=' | '.join(checks[p] for p in ps) or '旧清单无路径',命题=prop,组学=omics,耐药专题=arg,旧范围判断=l['判断理由'],来源=link,旧记录入口=url+db+'/'+str(catalog),缓存摘要字符数=alen,导航命中=hit))
 C.append(dict(文献ID=i,原分类=cat,题名=title,优先组=order,本轮状态='待确认',既有体系记录=l['反应器或实验形式（原文）'],已有供氧位置判断=l['供氧位置或阶段'],本轮问题=question,旧阅读范围='；'.join(filter(None,[prop,omics,arg])) or '范围分类；机制阅读未核定',本轮深度='只看题名',对照='未知，须分终点核对',后续甲烷阶段='待确认',旧判断定位=l['证据定位'],旧范围证据=l['简短证据摘录'],本轮机制发现='待核',定位='待定位',下一动作=question or '核对正文实验方法、同期对照及结果图表',来源=link))
save('sources',S);save('assets',assets);save('screening_265',C)
