import json,hashlib,subprocess,shutil,collections,csv,os
from pathlib import Path
from openpyxl import load_workbook
R=Path('/workspace/FirstCodex');B=R/'results/ad-oxygen-literature-20261006';D=B/'omics_dataset_discovery';O=D/'experimental_conditions_20261113';read=lambda p:json.load(open(p))
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
rows=read(O/'experimental_arms.json');summary=read(O/'paper_summary.json');A=read(D/'existing_articles_availability_audit.json');S=read(B/'omics_screening/screening_records.json')
# Exact subset identity confirmation; unknown strategies remain outside positives.
positive=[r['record_id']for r in S if r['conclusion']in ['确认宏基因组','确认宏转录组','确认兼有宏基因组与宏转录组']]
checks={'baseline22_matches_latest_confirmed_ids':set(positive)=={a['paper_id']for a in A}and len(A)==22,'MG21_MT1':collections.Counter(a['omics']for a in A)=={'宏基因组':21,'宏转录组':1},'all22_have_conditions':{r['文献ID']for r in rows}==set(positive),'row_ids_unique':len(rows)==len({r['行编号']for r in rows}),'no_assumed_air_oxygen_column':all('进气O2mL每天_空气21假定'not in r for r in rows),'sources_present_and_sha_valid':all((R/a['path']).stat().st_size==a['bytes']and hashlib.sha256((R/a['path']).read_bytes()).hexdigest()==a['sha256']for a in read(O/'source_assets.json'))}
wb=load_workbook(O/'shotgun_AD_experimental_conditions.xlsx',read_only=True,data_only=True);checks.update(excel_overview22=wb['论文概览'].max_row==23,excel_arms_match_json=wb['实验组与供氧参数'].max_row==len(rows)+1,excel_design22=wb['测序设计与数据状态'].max_row==23,required_sheets_present=all(n in wb.sheetnames for n in ['论文概览','实验组与供氧参数','测序设计与数据状态','来源及换算说明']));wb.close()
for r in rows:
 if r['文献ID']=='R11724':checks['R11724_original_O2_units_preserved']=abs(next(r['统一O2mL每L每天']for r in rows if r['文献ID']=='R11724'and r['实验组']=='R4')-21)<1e-8
 if r.get('统一氧转移mg每L每天'):checks['OTR_daily_conversion']=abs(next(r['统一氧转移mg每L每天']for r in rows if r['文献ID']=='R13086')-1.21*24)<1e-8
checks['only_output_directory_changed']=all(p.startswith(str(O.relative_to(R))+'/')or p==str((D/'README.md').relative_to(R))for p in subprocess.check_output(['git','diff','--name-only'],cwd=R,text=True).splitlines())
assert all(checks.values()),checks
dump(O/'validation.json',{'passed':True,'checks':checks,'source_assets':len(read(O/'source_assets.json')),'fastq_downloads':0})
manifest={'date_local':'2026-11-13 Asia/Shanghai','baseline_commit':'e4d5177caf42accc4ecbd90f2207924fd77b268c','branch':'results/ad-oxygen-literature-20261006','papers':22,'MG':21,'MT':1,'arms_or_operating_stages':len(rows),'scope_papers':dict(collections.Counter(s['口径'].split()[0]for s in summary)),'source_assets':len(read(O/'source_assets.json')),'originals_copied':0,'fastq_downloads':0,'current_status_source':'existing_articles_availability_audit.json; preserved verbatim; no fresh archive status query','later_confirmed_direct_AD_additions':0,'later_nonAD_methods_references':2,'scope_limit':'仅分支确认shotgun论文，不声称全球检索穷尽；未确认策略8篇不视为阴性或已纳入'};dump(O/'checkpoint.json',manifest)
(O/'README.md').write_text('''# Shotgun微曝气AD实验条件比较（2026-11-13）

[下载Excel](shotgun_AD_experimental_conditions.xlsx) · [每篇一行CSV](paper_summary_utf8.csv) · [实验组CSV](experimental_arms_utf8.csv) · [测序设计CSV](sequencing_design_utf8.csv) · [校验](validation.json)

以数据分析分支提交`e4d5177caf42accc4ecbd90f2207924fd77b268c`为基线读取omics_screening、omics_dataset_discovery和原件。最新确认名单仍是22篇（21 MG、1 MT），无后续新增确认的直接微曝气AD论文。缺公开数据不排除条件比较；仅16S扩增子不纳入。原8篇测序策略待确认继续保持待确认，不伪造完整性。

Excel主表有173行，按论文×独立实验×实验组/运行阶段拆分，包括无氧对照、非送测阶段和已核实独立验证。采样日未改变运行条件时留在测序设计字段，不把每个技术run变成实验组。操作前后、载体差异、供氧时长、温度和底物改变均单列。R09236/R12985为同一组反应器/21个BioSample，按论文保留两次呈现，但共享研究编号明确禁止当两独立实验。原件45件均复用，只新增解析和派生成果。

## 表的口径

|口径|论文数|含义|
|---|---:|---|
|A|15|直接产甲烷AD及NBW投加AD；NBW标明独立供氧途径，不能与直接通气剂量互换|
|B|5|R10605/R13086/R13274产酸；R13884水解预处理→AD；R13904好氧预处理→厌氧产酸|
|C|1|R13856 CaO₂＋磁铁矿，化学释氧AD，不当作直接曝气|
|D|1|R12509青贮复氧，非AD参照|

“实验组与供氧参数”是带口径列的完整比较台账，不能把全表合计称作22篇直接微曝气产甲烷AD。另有直接AD、预处理/产酸、化学/非AD三个筛分视图。后续数据发现里的两篇泥炭/沉积物方法参照另放一张工作表，不计原22。原文年份、原ID、原数据状态与公开性判断不改写。

## 明确的处理—对照和shotgun设计

- **R09236/R12985：**MAT–CON、MST–SND的week23/42两侧均有MG和公开样本键；week6为所有器都未处理的基线。每处理仅1器，论文明确缺独立生物重复；两篇共享同一数据。
- **R11724：**R4–R1末日两侧MG，公开R4-M/R1-M键明确；实验3平行不等于3个独立MG文库。
- **R10492：**正文DW/CO₂NW/O₂NW day30有MG，官方A30/B30/C30与处理名尚不能唯一匹配，不能凭字母启动氧差异分析。
- **R11751、R12127、R13817、R13866：**正文/附件有无曝气对照及双侧MG；分别保留单器/三点层级不明、送测重复未明确、II/IV时间/补碳变化、双器混样等限制，缺公开号仍纳入条件比较。R13866无铁AE10是额外验证，不能无依据认定也送测。
- **R12562、R13671、R13920：**有DW与气泡水条件及MG，但分别存在实际送样组合、正文/附件采样日、官方别名与处理键或文库数不明的问题，不把理化取样时间×组数机械当MG样本数。
- **产酸单列：**R10605半连续Control–microaeration day30为双侧MG；R13274的A0–A15为明确重点MT对照（SI功能表列A0/A15），正文Fig2还呈现四条件转录谱，准确文库数仍未明。R13904为两种前端处理后day51残渣MG，不是直接曝气AD。
- **不满足同条件双侧厌氧MG：**R07202仅两个微氧样本通过质量控制；R08462主要是SMA前后；R10819载体×前后及阶段标签歧义；R10163是顺序批次和初始污泥，R13884是水解后不同温度/时间，R13086全部微氧而无无曝气器。R13856有化学释氧/无添加MG设计，另类解释。

## 哪些剂量能比

总空气输入可在有效体积和供气时间明确时归一为mL air/(L·d)，如133 L禽垫料器、0.7 L载体器、200 mL秸秆器、450 mL牛粪器和1.5 L鱼泥器。原文未给空气O₂比例时不输出进气O₂换算，更不称其为实测氧转移。跨底物/温度/载体/相位仍只比较工程输入，不能合并成同一生物阈值。

R11724原文有mL O₂/(gVS·d)，用初始56gVS/L转换；R11751原文14mL O₂/(L·d)保留；R13817的0.095/0.190L O₂/(L·d)仅换单位。三者单位可对齐，但相位、供氧脉冲与底物不同，不能直接合并效应。R13086的OTR由停曝OUR斜率并假设稳态OTR=OUR取得，另列mg/(L·d)，不与体积进气混用。

NBW制备气流×制备时长不是投给AD的氧量；其水相DO也不含全部气泡氧且不是消化液DO。CaO₂剂量不换成实际释放O₂，水解预处理剂量不摊至后端AD体积。无气体体积温压不擅自转STP或mg。

## 原文冲突与不可强补处

R08462的20mL/d和0.03L/L/d以0.7L局部单元为基准，SMA全系统3.7L另算，DMA 0.7L须据SI；SD/DMA未确认继续运行的IV/V不建虚拟运行行。R10605的0.001vvm/4mL/min在小瓶体系下矛盾。R10163 §2.2关于AD3/AD6的有无曝气前后不一。R10819总85d却仅列至80d，送测称II/III而运行只I/II。R12127作者供气百分比以500mL瓶容计，本表另按配料450mL计算并注明。R13671的2L为瓶容量，不将1350g自动视为1.35L。R13920称500mL工作但配料400mL，不强定一个有效体积。R13817正文33–40d的III/IV分界由PDF3 Fig1b核为33–36/37–40d。

## 来源与复现

[source_assets.json](source_assets.json)逐件记录原路径、大小、SHA；[parsed/](parsed/)保存PDF逐页文字、DOCX段落（含表格单元）以及33个XLSX设计/样本表的读取位置。原件PDF页和SI章节/表图见主表与“来源及换算说明”；未做缺少刻度依据的图像数值精确化。部分pH/DO只以图给出时，保留图位置或原文范围；未报告、不适用和原文不明确分开。

[实验组JSON](experimental_arms.json) · [换算与出处台账](provenance_and_conversions.json) · [检查点](checkpoint.json)。scripts/build.py重建Excel，不改源库；scripts/extract.py从已有原件生成解析；状态来自既有最新审计，不冒充本日逐项目联网核验。无FASTQ下载、无作者联系。
''')
(O/'scripts').mkdir(exist_ok=True)
for name in ['extract.py','build.py','deliver.py']:
 shutil.copy(Path('/workspace/shotgun-conditions-20261113')/name,O/'scripts'/name)
f=D/'README.md';s=f.read_text();anchor='**实验条件比较（2026-11-13）：**[22篇shotgun论文的分组、供氧与测序设计Excel](experimental_conditions_20261113/shotgun_AD_experimental_conditions.xlsx) · [比较口径与来源说明](experimental_conditions_20261113/README.md)。仅新增条件比较成果；原文献库、项目状态和原件未改。\n\n';s=s.replace(anchor,'');s=s.replace('\n\n','\n\n'+anchor,1);f.write_text(s)
print(json.dumps({'checks':checks,'manifest':manifest},ensure_ascii=False))
