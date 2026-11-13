import json,pathlib,re,collections,hashlib,datetime,csv,shutil,os
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.table import Table,TableStyleInfo
R=(pathlib.Path(__file__).resolve().parents[4] if pathlib.Path(__file__).parent.name=='scripts' else pathlib.Path('/workspace/FirstCodex'));B=R/'results/ad-oxygen-literature-20261006';O=B/'arg_screening_20261113'
def read(p):return json.load(open(p))
def dump(n,x):(O/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
P={p['record_id']:p for p in read(O/'locked_388.json')};F=read(O/'file_scan_register.json');H=read(O/'hits_all.json');D={d['文献ID']:d for d in read(O/'direct_studies.json')};S=read(O/'segments_all.json');E=read(O/'outcome_evidence.json');Q=read(O/'ocr_results.json')
# Independent ARG screen leaves original inventory, classifications and data status untouched.
PROXY={
'R13834':('抗生素残留/生物转化（SMX、TMP等）','UASB 1–6mL air/min；实际终点为七种微污染物浓度/去除率及群落。抗性病原风险仅引言，未发现ARG/ARB实测。','PDF p2–3 方法/Table1；p3–6 Table2/Fig1；p8 Fig3'),
'R13837':('SMX/TMP残留及转化','AQDS、空气、硝酸盐策略比较；去除率改善不能推导ARG或耐药表型变化。','PDF p2–3 §2；p4–6 §3、Table2；p1引言ARG背景'),
'R13860':('CIP/SMX等药物残留与16S群落','R1未微曝气/R2微曝气/R3微曝气+回流；UHPLC-MS/MS及生物转化动力学。存在氧对照，但终点不是ARG/ARB。','PDF p4–5 §2.3；p8–14 §3、Figs3–4/Table2；归属待核SI另列'),
'R13861':('SMX/TMP等药物浓度','厌氧/微曝气UASB；HPLC-DAD测污染物，群落PCR-DGGE；没有直接ARG/ARB实测。','PDF p2–3 Materials and methods；p3–4 Table2/Results'),
'R13938':('18种抗生素残留','微曝气预处理串联IC-AO2；测6磺胺/4四环素/2大环内酯/4喹诺酮/2氯霉素类；不是18项ARG。','PDF p4 HPLC-3Q-MS；p7–8抗生素结果；SI DOCX para18–22及相关表')}
false_phrase={'R02282':'ARB明确为anode-respiring bacteria（阳极呼吸菌），不是耐药菌。', 'R04899':'ARB为SILVA/ARB序列软件引用。','R09147':'arb-silva网址；MIC来自期刊名/DOI，未见抗性终点。','R12951':'arb-silva网址及MIC期刊引用；PICRUSt2为一般功能预测，未发现ARG特异终点。','R13944':'ARB为SILVA软件引用；MIC为期刊缩写。','R13945':'ARB为Greengenes兼容软件，MIC为期刊缩写。','R13973':'ARB/SILVA用于探针设计；card是包装材料，非CARD抗性库。','R10191':'ARG命中是Arg氨基酸；归属待核代谢组Excel有Vancomycin resistance通路注释，非已证实ARG测序/表型。'}
false_more={'R05173':'CARD为JCPDS晶相卡片，非抗性数据库。','R06587':'card为数据采集卡。','R13853':'Card是文献作者姓氏。','R13912':'PDF card为纤维素晶相卡片。','R07202':'catB在K03781/EC1.11.1.6为catalase，非氯霉素乙酰转移酶。','R11751':'catB/katE/CAT在EC1.11.1.6是过氧化氢酶。','R06611':'aac/Vana是菌群图文字OCR碎片；非抗性基因/耐药检测。','R06623':'Meca是被引作者姓名。','R10097':'MCR为预处理工况/样品标签；Mecc为网址/机构，并非mcr基因。','R11041':'MSRD是EXAFS均方相对位移；并非msr耐药基因。','R13968':'Cata为作者姓名；非耐药基因。'}
# Confirmed ARG-specific background mentions. Software/acronym false positives are separately rejected.
phraseids={h['record_id']for h in H if h['kind']=='ARG_or_ARB_phrase'and h['eligible_source']}
BG=phraseids-set(D)-set(PROXY)-set(false_phrase)
# Broader related literature background is retained with a clear non-ARG label.
proxyids={h['record_id']for h in H if h['kind']=='proxy'and h['eligible_source']}
not_background={'R13819','R13973','R10191'} # plasmids used for cloning or pending metabolomics, not environmental MGE measurement
BG |= proxyids-set(D)-set(PROXY)-not_background
BG |= {'R05728','R09649','R11724','R11751','R13817','R13840','R13881'}
BG -= {'R11041'} # retained separately below as drug-residue background
BG.add('R11041')
CUSTOM={
'R09219':'综述§展望转述Guo2021 ARG控制，引用79=R06626；本综述不另计原始研究。',
'R09221':'综述正文/补表转述Guo2021（R06626），不是本文新测ARG。',
'R06967':'综述提出未来应研究NBW对ARG/ARB，属研究建议，没有本文实测。',
'R13280':'综述p2将ARG/MGE下降作为微曝气潜在效益；引用24=R08665，19=R06626，不重复计数。',
'R13281':'综述/元分析附件引用R08665；主题是甲烷而非新ARG实测。',
'R09236':'本文只在参考63引用R06626，未进行resistome结果分析；同一PRJNA1013451的ARG再分析见R12985，不能把本篇再计1个ARG研究。',
'R13920':'ARG/intI1等在参考文献中；正文展望NB可能氧化抗生素。本文未见ARG检测与结果，不能从宏基因组存在推断已分析ARG。',
'R11534':'catA/catB在苯酚降解EC1.13.11.1/5.5.1.1，非氯霉素抗性基因；ARG仅参考文献。',
'R13939':'ARB是序列软件；PICRUSt2一般功能预测不是ARG实测；ARG仅参考27。',
'R13937':'arb-silva网址不是ARB表型；ARG出现在被引参考32。',
'R13864':'讨论引用其他研究中Clostridium的oxytetracycline resistance及抗菌代谢产物；本文实测为硅氧烷降解/群落。',
'R13896':'AMR/耐多药猪场研究仅参考1。',
'R13941':'参考文献题名含antibiotic resistance gene profiles，未见本研究抗性检测。',
'R10199':'Amr是作者名字，不能作为AMR命中；ARG确在参考12的biochar研究题名。',
'R13819':'plasmids仅TOPO克隆/蓝白筛选步骤，不是环境质粒/MGE定量。',
'R00915':'综述以抗生素发酵为工艺例子；没有ARG/ARB新数据。',
'R05065':'四环素/EPS、SMX与菌群关系是引用解释；本文为2-butenal制造废水处理。',
'R09585':'综述讨论真菌/放线菌抗生素生产及抑制；非ARG/ARB实测。',
'R09240':'综述称生物膜可保护细菌免受抗生素影响，未给本文ARG/ARB实验。',
'R06897':'antimicrobial compounds指硅氧烷降解产物的抑制性，未做耐药表型或ARG检测。',
'R12384':'antibiotics只是对甲烷菌抑制物的讨论举例。',
'R08308':'抗生素替代物和其他堆肥ARG文章为讨论/参考，非本文ARG实测。'}
# Relevant rows include explicitly quarantined indirect hints without promoting them to measured evidence.
RELATED=[]
for r in sorted(set(PROXY)|BG|{'R10191'}):
 p=P[r];hs=[h for h in H if h['record_id']==r];eligible=[h for h in hs if h['eligible_source']];phrase=[h for h in eligible if h['kind']=='ARG_or_ARB_phrase'];broader=[h for h in eligible if h['kind']=='proxy' or h['kind']=='expanded_resistance_context'and h['term'].lower()in['tetracycline','sulfamethoxazole','trimethoprim']]
 chosen=(phrase or broader or hs)[:1]
 if r in PROXY:cat='3 只有相关代理指标';metric,reason,loc=PROXY[r]
 elif r=='R10191':cat='5 待核实（附件归属）；非直接ARG证据';metric='待归属代谢组通路注释；Arg氨基酸假阳性';reason=false_phrase[r];loc='Excel supporting statement!F633/P633（未确认归属），B90等为氨基酸；正文p1、p3方法为16S及代谢组'
 else:
  cat='4 背景/综述转述';metric='ARG/ARB背景引用'if r in phraseids and r not in false_phrase else'药物/抗菌相关背景（非ARG实测）';reason=CUSTOM.get(r,'命中在引言、讨论、综述或被引用文献；复核未发现本文ARG/ARB检测方法与结果。');loc='；'.join(dict.fromkeys(h['location']for h in phrase or broader or hs))
 RELATED.append({'文献ID':r,'题名':p['title'],'DOI':p['doi'],'本轮分类':cat,'实际测量或背景类型':metric,'判定理由与引用线索':reason,'原文位置':loc,'关键上下文':chosen[0]['context']if chosen else'无','来源文件':chosen[0]['path']if chosen else p['main_paths'][0],'供氧能否回答ARG': '不能；测的是抗生素残留而非ARG/ARB'if r in PROXY else'不能据本文该命中判断供氧影响ARG/ARB','原分类（保留）':p['category_unchanged']})
dump('related_not_direct.json',RELATED)
# Keep unresolved association gaps distinct from parse failures. Do not edit old resolution records.
G=[]
for f in F:
 if not f['use_for_article_conclusion']:G.append({'文献ID':f['record_id'],'文件':f['path'],'SHA256':f['sha256'],'格式':f['format'],'缺口类型':'附件唯一归属待核实','解析状态':f['status'],'本轮处置':'已扫描；命中仅作隔离线索，不用于该论文实测判定','位置':'全文件','续跑步骤':'核对附件内题名/作者/独特样品标签与正文；只补本专题判定，不更改原人工分类'})
for g in read(O/'parse_gaps.json'):G.append({'文献ID':g['record_id'],'文件':g['path']+'::'+g.get('member',''),'SHA256':g['sha256'],'格式':pathlib.Path(g.get('member','')).suffix,'缺口类型':'格式不可解析','解析状态':'ZIP内SketchUp .skp，未得到文本','本轮处置':'正文与其他可解析附件已查；3D模型不作无ARG的证据','位置':'ZIP member '+g.get('member',''),'续跑步骤':'使用SketchUp可读工具查看模型附带标签/元数据，或确认其仅为几何模型'})
for a in read(B/'inventory/assets.json'):
 if a['role']=='uncertain' and (a['record_id']in P or set(a.get('associated_record_ids',[]))&set(P)):
  G.append({'文献ID':' / '.join(a.get('associated_record_ids',[])),'文件':a['canonical_path'],'SHA256':a['sha256'],'格式':a['format'],'缺口类型':'多论文归属未决原件（不替代主文件）','解析状态':'未作为388篇锁定主文/已归属SI使用','本轮处置':'原清单uncertain角色保留；同组已核验主文件均已扫描','位置':'全文件','续跑步骤':'核对R02863/R04721/R13966版本关系后再决定归属；不扩充388分母'})
G.append({'文献ID':'R09568','文件':'正文引用Annex A–C；锁定清单无SI原件','SHA256':'不适用','格式':'未有原件','缺口类型':'正文引用SI未存为已归属原件','解析状态':'本轮没有可复用附件；依用户要求未重下载','本轮处置':'本文正文方法/结果足以确认ARG+ARB；Annex C额外基因曲线未读','位置':'PDF pp6/10/14','续跑步骤':'若以后获得Annex A–C，再补qPCR引物/标准和sul2/intI1膜两侧数据，不改变本轮直接证据判断'})
dump('attachment_gaps.json',G)
# Each paper retains old labels; pending files are not silently treated as negative.
STATUS=[];reviewby={r['文献ID']:r for r in RELATED};falseall={**false_more,**false_phrase}
for i,(r,p)in enumerate(sorted(P.items()),1):
 fs=[f for f in F if f['record_id']==r];hs=[h for h in H if h['record_id']==r];elig=[h for h in hs if h['eligible_source']];g=[g for g in G if r in g['文献ID'].split(' / ')];pending=[f for f in fs if not f['use_for_article_conclusion']];d=D.get(r);rr=reviewby.get(r)
 if d:cat='1 直接测量ARG（兼ARB）'if r=='R09568'else'1 直接测量ARG';reason=d['主要结果'];depth=d['阅读深度'];loc=d['方法位置']+'；'+d['结果位置']
 elif rr:cat=rr['本轮分类'];reason=rr['判定理由与引用线索'];depth='全部解析文本/已归属附件扫描，相关命中上下文复核'+('；相关测定方法及结果回看'if r in PROXY else'');loc=rr['原文位置']
 else:
  cat='5 待核实'if g else'5 本轮未发现';reason=falseall.get(r,'未在本轮可读正文及已归属附件中发现ARG/ARB研究证据。'if not hs else'命中为普通词/人名/期刊DOI/基因同名/与抗性无关的环境耐受；本轮未发现ARG/ARB实测证据。');depth='全部解析文本与附件扫描；命中上下文复核（如有）；未逐页通读无命中文章';loc='；'.join(dict.fromkeys(h['location']for h in hs if h['kind']not in['named_gene','expanded_resistance_context']))or'文件范围见扫描登记表；命中详见hit_contexts.jsonl.gz'
 progress='正文与已归属可解析附件筛查完成'
 if g:progress+='；附件问题待核实（不等同阴性）'
 STATUS.append({'文献ID':r,'题名':p['title'],'DOI':p['doi'],'本轮证据分类':cat,'直接ARG':'是'if d else'本轮未确认','直接ARB':'是'if r=='R09568'else'本轮未确认','仅ARB未测ARG':'否','供氧比较':d['供氧比较']if d else'未有可用于ARG/ARB的直接比较证据','判定与限制':reason,'完成状态':progress,'阅读深度':depth,'关键位置':loc,'正文文件数':len([f for f in fs if f['role']=='main']),'随附文件及ZIP成员数':len([f for f in fs if f['role']=='supplementary']),'归属待核文件数':len(pending),'附加读取缺口数':len(g),'正文及附件可检索片段数':sum(f.get('segments',0)for f in fs),'扫描命中数（非研究数）':len(hs),'主文件':'\n'.join(p['main_paths']),'主文件SHA256':'\n'.join(p['main_sha256']),'原分类（保留）':p['category_unchanged'],'原纳入判断（保留）':p['included_for_analysis'],'原组学结论（保留）':p['current_screening'].get('conclusion','未记录'),'续跑位置':'；'.join(x['文件'] for x in g)if g else'已完成本轮筛查；如新增原件/已确认附件仅重跑增量'})
 if i%20==0:dump('checkpoints/REVIEW'+str(i).zfill(3)+'.json',{'papers_with_screening_status':i,'scope':'context adjudication and flags; direct paper-level evidence kept separately','confirmed_direct_ARG_so_far':sum(x['直接ARG']=='是'for x in STATUS)})
dump('paper_screening_status_388.json',STATUS)
# Specific comparison keys avoid treating stages/genes as independent papers.
C=[]
def cp(r,key,t,c,stage,both,attrib,note):C.append({'比较编号':r+'-'+key,'文献ID':r,'处理':t,'对照':c,'阶段及样本':stage,'ARG两侧均测':both,'ARB两侧均测':'是（膜两侧）'if r=='R09568'and key=='UF'else'否/不适用','归因层次':attrib,'主要限制':note,'原文位置':D[r]['方法位置']+'；'+D[r]['结果位置'],'独立实验组':'禽粪PRJNA1013451（与R09236共用）'if r=='R12985'else r})
for stage,hrt in enumerate([5,4,3,2],1):
 for dose in [5,10,50,150]:cp('R06626',f'S{stage}-O{dose}',str(dose)+' mg O2/g CODfeed/cycle','0 mg O2/g CODfeed/cycle',f'Stage{stage}, HRT{hrt}d','是','可直接比较供氧效应','1 SBR/剂量；HRT阶段重复非独立罐；ANOVA主效应非每配对显著')
cp('R08665','P3','微曝气160 mL air/d','不供气/不加铁','phase3终点d125','是','可直接比较供氧效应','2罐/条件；不能为前两供气阶段补造ARG')
for week in [23,42]:
 cp('R12985','MAT-CON-W'+str(week),'MAT（供氧，无声）','CON（无氧供给，无声）','week'+str(week),'是','可直接比较供氧效应','1罐/条件；处理week6后才开始')
 cp('R12985','MST-SND-W'+str(week),'MST（供氧+声）','SND（无氧供给+声）','week'+str(week),'是','可直接比较供氧效应（同声背景）','1罐/条件；注意交互，不能合并作独立重复')
cp('R12985','MST-CON','MST（供氧+声）','CON（无氧供给无声）','week23/42','是','有供氧但无法单独归因','同时变化供氧与声音；不可单独归因O2')
for dose in [0,2,20]:cp('R12562','A'+str(dose)+'-C'+str(dose),'A'+str(dose)+' 空气NBW','C'+str(dose)+' 去离子水',f'TC{dose} mg/L，MGd0/4/17/38','是','有供氧但无法单独归因','可评价空气NBW整体效果；缺等气泡惰性气体对照；非测得氧转移量')
for t,c,tmp in [('MN','MD','37°C'),('PN','PD','25°C')]:cp('R13671',t+'-'+c,t+' 空气NBW',c+' 蒸馏水',tmp+'，d21/49；主文另d0','是','有供氧但无法单独归因','温度内配对；缺等气泡惰性气体对照，不能分离O2与气泡性质')
cp('R13904','SH-CK','SH短期好氧自热','CK70°C烘箱','d51产酸残渣','是','有供氧但无法单独归因','预处理热历程/时长/氧共同改变；非AD内微曝气vs厌氧')
cp('R09568','DRUG','投药后（保持微曝气）','投药前（保持微曝气）','P.I–IV','是','与供氧无直接比较','供氧均相同，变化为抗生素与时间')
cp('R09568','UF','UF渗透液','污泥bulk','各运行期','是','与供氧无直接比较','膜两侧不是氧对照；ARB两侧也测')
cp('R12509','OPEN','开封暴露d3/6/9','开封前d0','各LAB处理','是（时间基线）','与供氧无直接比较','没有同时继续厌氧保存组；非AD，接种与腐败相混')
dump('oxygen_comparisons.json',C)
# Map each key and ambiguous hit family to an explicit reviewed interpretation.
REJECT={
'ARG_or_ARB_phrase':'核查是否真为抗性；Arg氨基酸/ARB软件/阳极呼吸菌/作者Amr不计。',
'annotation_database':'仅CARD/RGI明确用于耐药注释才有效；晶相卡/硬件/人名不计。',
'named_gene':'bla*宽检中的blank/blackwater/BLAST、tetra/Teter等假阳性剔除；catA/B核对EC与功能；aac/Vana OCR、人名不计。',
'ARB_phenotype':'MIC在期刊DOI或工况Mic中不计；须有选择培养/药敏检测方法及结果。',
'proxy':'plasmid克隆载体、抗生素生产/背景与环境MGE实测区分；抗生素残留不等于ARG。',
'expanded_resistance_context':'一般氧耐受/传质阻力/抗生素生物合成不计ARG；按基因名及方法复核。'}
for h in H:
 r=h['record_id'];h['paper_evidence_class']=next(x['本轮证据分类']for x in STATUS if x['文献ID']==r)
 h['screening_interpretation']='附件归属未确认，隔离，不用于实测计数'if not h['eligible_source']else ('论文有直接ARG方法/结果；此单个命中本身仍不是实测证明，见逐篇证据卡'if r in D else reviewby[r]['判定理由与引用线索']if r in reviewby else falseall.get(r,REJECT[h['kind']]))
# Compress extensive context occurrences, retain every actual match and location. Do not preserve duplicate 38MB parsed fulltexts.
import gzip
with gzip.open(O/'hit_contexts.jsonl.gz','wt',encoding='utf8')as z:
 for h in H:z.write(json.dumps(h,ensure_ascii=False)+'\n')
# Relevant table/proxy/source pages are readable in evidence cards, independent of compressed hit log.
(O/'evidence_cards').mkdir(exist_ok=True)
for r,d in D.items():
 md='# '+r+' — '+d['题名']+'\n\n'
 md+='DOI: '+d['DOI']+' · [正文](../'+os.path.relpath(B/d['主文件'],O).replace('\\','/')+')\n\n'
 for k,v in d.items():
  if k in ['文献ID','题名','DOI','主文件']:continue
  md+='**'+k+'**：'+str(v)+'\n\n'
 md+='**关键终点（各口径分开）**\n\n'
 for e in E:
  if e['文献ID']==r:md+='- '+e['终点']+'：'+e['原文结果']+'；'+e['比较']+'；'+e['统计及边界']+'。位置：'+e['位置']+'。\n'
 (O/'evidence_cards'/(r+'.md')).write_text(md)
# A compact primary-source extract includes complete relevant pages/paragraphs, without duplicating whole papers.
EX=[]
for r in D:
 for f in F:
  if f['record_id']!=r or not f['use_for_article_conclusion']:continue
  for seg in S.get(f['path'],[]):
   if f['role']=='main':
    pg=seg.get('pdf_page');selected={'R06626':[2,3,7,9],'R08665':[2,3,4,8,10],'R09568':[6,9,10,11,12,13,14,15,16,17],'R12509':[2,3,4,5,7,12],'R12562':[3,6,7],'R12985':[4,5,18,19,21],'R13671':[2,3,6,7,8],'R13904':[3,5,8,10,11]}[r]
    if pg in selected:EX.append({'record_id':r,'path':f['path'],'sha256':f['sha256'],'location':seg['location'],'text':seg['text']})
   elif re.search(r'ARG|resistan|qPCR|tet\(|sul[12]|Methods S1|Table S[123]|intI',seg['text'],re.I)and len(seg['text'])<9000 and r!='R12985':EX.append({'record_id':r,'path':f['path'],'sha256':f['sha256'],'location':seg['location'],'text':seg['text']})
dump('selected_source_excerpts.json',EX)
# Workbook: paper-level direct table, comparison table, outcome data, all 388 statuses, all files and supplementary gaps.
METHOD=[
{'项目':'本轮分母与锁定','说明':'merge_20261023/paper_status.json verified_fulltext=true的388个ID；与最新omics_screening相同集合。402个主文文件（多版本仍按ID只计1篇）；153个随附登记文件，ZIP内另5个可解析成员。','来源':'../inventory/merge_20261023/paper_status.json；locked_388.json'},
{'项目':'实际覆盖','说明':'全部388篇正文及清单内可解析附件已扫描，命中上下文复核；8篇直接研究定向精读方法/结果/图表。不是388篇逐页精读。','来源':'file_scan_register.json；paper_screening_status_388.json'},
{'项目':'分类','说明':'1直接ARG；2仅ARB无ARG；3抗生素/MGE/16S代理；4背景/综述引用；5可读部分本轮未发现或待核实。ARG和ARB可重叠；仅ARB须排除有ARG实测者。','来源':'direct_studies.json；related_not_direct.json'},
{'项目':'供氧比较口径','说明':'3篇常规微曝气有两侧ARG；另2篇空气NBW vs水对照有两侧ARG，可评整体NBW处理，不能分离O2与气泡性质；预处理、青贮、单一微曝气投药时间序列另列。','来源':'oxygen_comparisons.json'},
{'项目':'扫描检索式','说明':json.dumps(read(O/'patterns.json'),ensure_ascii=False),'来源':'patterns.json；hit_contexts.jsonl.gz（每次命中，不是研究数）'},
{'项目':'匹配规则','说明':'NFKC、Unicode连字符归一、跨行断词合并、大小写不敏感；检索正文与参考文献，之后分上下文。包含具体tet/sul/erm/bla/qnr/van/mcr/aac/aph/acr/mex等；宽检假阳性必须复核。','来源':'scripts/scan.py；scripts/finalize_scan.py'},
{'项目':'OCR','说明':'对46个低/异常文字或上下文回看发现文字破碎的且有实质图像的PDF页运行Tesseract eng、220dpi、PSM3；保留原文字并追加OCR。初轮34页外，增加R02274全10页、R06611图页及R11844表页共12页。低输出页目视确认主要为空页、章节照片、页码、DGGE图等，无新增抗性证据。不能以OCR成功等同识别全部图中文字。','来源':'ocr_queue.json；ocr_results.json；parsed_gaps/'},
{'项目':'附件归属与读取缺口','说明':'51份归属待核文件均扫描但隔离；1个ZIP中SketchUp模型不可解析；2个多论文uncertain原件未用作主文/已归属SI；R09568正文引Annex A–C但无已归属保存件。','来源':'attachment_gaps.json；附件及解析缺口'},
{'项目':'原分类保护','说明':'本专题另设科学体系/证据分类；不修改原始PDF/SI、原库ID、人工分类、组学筛查或数据状态。R12509原库类别1仍保留，但本轮识别为非AD青贮参照。','来源':'locked_388.json；validation.json'},
{'项目':'数值口径','说明':'绝对copies/g sludge、copies/mL、ARG/rpoB、ARG/16S、归一化相对丰度、比对reads、基因检出种类分开；没有将RNA/TPM字样直接当表达，未合并计算统一ARG去除率。','来源':'outcome_evidence.json；直接ARG／ARB研究'},
{'项目':'本轮换算','说明':'未跨论文换算氧剂量或ARG定量。08665原给60/120/160mL air/d及40/80/106mL air/L/d照录；09568原给120mL air/d≈25mL O2/d照录，非实测氧转移。未把总气量、O2进气量、氧转移量互换。','来源':'直接ARG／ARB研究；来源原文定位'},
{'项目':'统计限制','说明':'qPCR技术重复、同反应器多个时间点、测序run不作为独立生物学重复；ARG与群落相关/MGE共定位不等于实测HGT或耐药表型；总体不显著不等于排除所有基因效应。','来源':'逐篇证据卡'},
{'项目':'缺失值','说明':'未报告=原文无相应报告；原文不明确=来源含糊或矛盾；不适用=问题不适用；本轮未发现不作绝对阴性。','来源':'各工作表'},
{'项目':'日期/原始分支','说明':'2026-11-13；results/ad-oxygen-literature-20261006；基线da505b9b80e8924c9e9aa9fe407bb7bb45c70437。本轮无外部检索、无PDF重下载、无FASTQ下载。','来源':'progress.json'},
{'项目':'原文问题保留','说明':'R13904 ermC/qnrB抗性类别正文错置；R13671摘要3.92%与正文分温度0.1%/4.1%；R12562 A2总ARG下降/四环素微增及文字混用；R08665摘要/Fig5d与p10文字的MGE排序不同。均在卡中说明，不静默修补原文件。','来源':'evidence_cards/'}]
FILE_ROWS=[]
for f in F:FILE_ROWS.append({'文献ID':f['record_id'],'文件':f['path'],'角色（原清单）':f['role'],'格式':f['format'],'字节数':f['bytes'],'SHA256':f['sha256'],'归属状态':f['association'],'能否用于该论文结论':f['use_for_article_conclusion'],'解析状态':f['status'],'解析器及复用来源':f.get('parser','ZIP container'),'文本片段数':f.get('segments',0),'字符数':f.get('text_characters','ZIP/member/not counted'),'OCR页数':sum(q['path']==f['path']for q in Q)})
# Each relevant paper has a compact context sample and full machine log available.
HUMAN=[]
for row in STATUS:
 r=row['文献ID'];hh=[h for h in H if h['record_id']==r];focused=[h for h in hh if h['kind']in['ARG_or_ARB_phrase','annotation_database','ARB_phenotype','proxy']];focused=focused or ([h for h in hh if h['kind']=='named_gene'and not h['term'].lower().startswith('bla')][:2] or [h for h in hh if h['kind']=='named_gene'][:1]);seen=set()
 for h in focused:
  k=(h['path'],h['location'],h['kind'])
  if k in seen:continue
  seen.add(k)
  # direct papers' main evidence is in the curated sheets; do not flood with hundreds of SI gene cells.
  if r in D and len(seen)>14:break
  HUMAN.append({'文献ID':r,'命中位置':h['location'],'检索类':h['kind'],'实际命中词':h['term'],'上下文':h['context'],'复核解释':h['screening_interpretation'],'文件':h['path'],'可用归属':h['eligible_source']})
REAL_PATHS={f['path']for f in F if '::'not in f['path']}
wb=Workbook();wb.remove(wb.active)
def sheet(name,rows):
 ws=wb.create_sheet(name)
 if not rows:rows=[{'状态':'本轮未确认此类研究'}]
 keys=list(dict.fromkeys(k for x in rows for k in x));ws.append(keys)
 for row in rows:
  vals=[]
  for k in keys:
   v=row.get(k,'未报告');v=json.dumps(v,ensure_ascii=False)if isinstance(v,(dict,list))else v
   if isinstance(v,str):v=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',v)[:32760]
   vals.append(v)
  ws.append(vals)
 ws.freeze_panes='D2'if len(keys)>4 else'A2';ws.auto_filter.ref=ws.dimensions;ws.row_dimensions[1].height=32
 for c in ws[1]:c.font=Font(color='FFFFFF',bold=True);c.fill=PatternFill('solid',fgColor='183C55');c.alignment=Alignment(wrap_text=True,vertical='center')
 for j,k in enumerate(keys,1):
  col=ws.cell(1,j).column_letter;ws.column_dimensions[col].width=18 if 'ID'in k or k in ['直接ARG','直接ARB','仅ARB未测ARG']else 58 if any(t in k for t in ['题名','上下文','结果','限制','判定','说明','方法','处理','对照'])else 38
 for cells in ws.iter_rows(min_row=2):
  ws.row_dimensions[cells[0].row].height=90 if name not in ['文件扫描登记','388篇逐篇筛查状态']else 58
  for c in cells:c.alignment=Alignment(wrap_text=True,vertical='top');c.font=Font(name='Calibri',size=11)
  for c in cells:
   if isinstance(c.value,str)and c.value in REAL_PATHS:
    c.hyperlink='../'+c.value;c.font=Font(color='0563C1',underline='single',size=11)
  if cells[0].row%2==0:
   for c in cells:c.fill=PatternFill('solid',fgColor='EEF5F8')
 return ws
sheet('直接ARG／ARB研究',list(D.values()));sheet('供氧比较与归因',C);sheet('关键终点及原文依据',E);sheet('相关但未直接测量',RELATED);sheet('388篇逐篇筛查状态',STATUS);sheet('附件及解析缺口',G);sheet('来源及口径说明',METHOD);sheet('文件扫描登记',FILE_ROWS);sheet('命中上下文示例与复核',HUMAN)
wb.save(O/'ARG_screening_388_fulltexts.xlsx')
for name,rows in [('direct_studies_utf8.csv',list(D.values())),('paper_screening_status_388_utf8.csv',STATUS),('attachment_gaps_utf8.csv',G)]:
 with open(O/name,'w',newline='',encoding='utf-8-sig')as z:
  w=csv.DictWriter(z,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
# Exact scope/completeness accounting; unresolved association files do not become a zero-hit conclusion.
summary={'locked_papers':len(P),'main_files':sum(f['role']=='main'for f in F),'supplementary_registered_files':sum(f['role']=='supplementary'and '::'not in f['path']for f in F),'zip_members_scanned':sum('::'in f['path']for f in F),'all_files_or_members':len(F),'scanned_papers':len(STATUS),'confirmed_direct_ARG_papers':len(D),'confirmed_ARB_only_papers':0,'confirmed_ARG_and_ARB_papers':1,'conventional_microaeration_vs_anaerobic_ARG_papers':3,'air_NBW_vs_water_ARG_papers':2,'oxygen_intervention_vs_no_oxygen_ARG_papers_including_NBW':5,'pretreatment_confounded_ARG_papers':1,'non_AD_silage_ARG_papers':1,'microaerated_only_drug_phase_ARG_and_ARB_papers':1,'proxy_only_in_read_sources_papers':len(PROXY),'background_in_read_sources_papers':len(BG),'paper_class_counts':dict(collections.Counter(s['本轮证据分类']for s in STATUS)),'unresolved_attachment_identity_files':sum(not f['use_for_article_conclusion']for f in F),'unresolved_attachment_identity_papers':len({f['record_id']for f in F if not f['use_for_article_conclusion']}),'unsupported_zip_members':1,'uncertain_multi_paper_originals_not_ascribed':2,'ocr_pages_attempted':len(Q),'ocr_new_ARG_evidence':0,'specific_comparison_records':len(C),'outcome_records':len(E),'no_pdf_downloads':True,'no_fastq_downloads':True}
dump('summary.json',summary)
# Bundle exact scripts for reproducibility; they use only saved local originals/caches.
(O/'scripts').mkdir(exist_ok=True)
for name in ['scan.py','ocr.py','extra_scan.py','finalize_scan.py','curate.py','build.py']:
 src=pathlib.Path(__file__).resolve().parent/name;dst=O/'scripts'/name
 if src.resolve()!=dst.resolve():shutil.copyfile(src,dst)
# Only core source control evidence, no changes to legacy record files.
manifest=[]
for rel in ['inventory/merge_20261023/paper_status.json','inventory/assets.json','omics_screening/screening_records.json','omics_screening/pending_related.json','omics_dataset_discovery/existing_articles_availability_audit.json']:
 p=B/rel;manifest.append({'source':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
dump('input_source_manifest.json',manifest)
dump('progress.json',{'date':'2026-11-13','branch':'results/ad-oxygen-literature-20261006','baseline_commit':'da505b9b80e8924c9e9aa9fe407bb7bb45c70437','status':'388/388 scan and contextual screening completed; 8 direct papers curated; unresolved associations/formats retained','next':'attachment_gaps.json in listed order; do not rescreen completed papers unless new verified originals/supplements added','completed_paper_ids':sorted(P),'remaining_unscreened_paper_ids':[],'pending_attachment_tasks':len(G),'summary':summary})
print(json.dumps(summary,ensure_ascii=False,indent=2))
