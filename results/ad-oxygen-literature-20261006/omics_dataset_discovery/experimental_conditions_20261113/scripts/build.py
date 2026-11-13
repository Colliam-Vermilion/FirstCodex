import json,re,hashlib,os,csv,zipfile,io,shutil,collections
from pathlib import Path
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
R=Path('/workspace/FirstCodex');B=R/'results/ad-oxygen-literature-20261006';D=B/'omics_dataset_discovery';O=D/'experimental_conditions_20261113';O.mkdir(exist_ok=True)
read=lambda p:json.load(open(p))
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
A=read(D/'existing_articles_availability_audit.json');S={r['record_id']:r for r in read(B/'omics_screening/screening_records.json')};assets=read(O/'source_assets.json');cfg={};rows=[]
NR='未报告';NA='不适用';UNC='原文不明确'
def setup(id,scope,reactor,V,feed,seed,T,mix,duration,source,**kw):
 cfg[id]={'口径':scope,'研究规模':'实验室','反应器类型':reactor,'有效体积原文':V,'底物及比例原文':feed,'接种来源':seed,'温度原文':T,'搅拌原文':mix,'实验总时长原文':duration,'实验条件出处':source,**kw}
def add(id,exp,group,phase,**kw):
 r={'文献ID':id,'独立实验编号':id+'-'+exp,'共享研究编号':'PL-133L-PRJNA1013451' if id in ['R09236','R12985']else id+'-'+exp,'比较编号':id+'-'+exp,'实验组':group,'运行阶段或时间':phase,**cfg[id],**kw};rows.append(r);return r
setup('R07202','A 直接产甲烷AD','CSTR','2.0 L（原文称反应器，未独立区分总/有效）','象草；OLR1.5→5.0 g VS/L/day','引用Nguyen 2019；本篇未详述','未报告（本篇方法未给）','continuous-stirred；转速未报告','各重复稳态取样日不同','正文PDF2 §2.1；SI Table S1',HRT原文=NR,SRT原文=NR,OLR原文='1.5→5.0 g VS/L/day',控制方式='ORP反馈；相对厌氧基线+25 mV，每隔一天',供氧阶段='产甲烷AD')
for rep,base,target,day in [(1,'−495±7','−470','149'),(2,'−475±15','−450','192'),(3,'−500±20','−475',UNC)]:
 for mode in ['厌氧阶段','微曝气稳态']:
  add('R07202','E1',f'Rep{rep}',mode,生物学重复='3次独立重复；同一重复前后非独立平行',气体='oxygen（纯度未报告）'if mode!='厌氧阶段'else'无O₂投加',频率='每隔一天'if mode!='厌氧阶段'else NA,ORP设定值原文=target+' mV'if mode!='厌氧阶段'else base+' mV（基线实测）',实际ORP原文=base+' mV厌氧基线',实际测序='是；1文库'if mode!='厌氧阶段'and rep<3 else '否；Rep3 DNA降解'if rep==3 else '本篇未测',采样时间='Rep'+str(rep)+'_D'+day if mode!='厌氧阶段'else NA)
setup('R08462','A 直接产甲烷AD（旁流供氧）','半连续主消化器＋旁流；另DMA单器','SMA/SD：3.0+0.7 L；DMA：0.7 L（SI Table S2a）','模拟FW：米饭400/卷心菜300/猪肉200/豆腐100 g，稀释至2 L','重庆唐家沱WWTP厌氧消化污泥','35±1 °C','搅拌轴；旁流回流190 mL/min，每日18%系统浆液','110 d','正文PDF2 §2.1–2.2；SI Table S2a/S2b（段79–140）',HRT原文='20 d',SRT原文='20 d（SI）',供氧阶段='旁流参与产甲烷AD',生物学重复='原文triply operated；MG独立n未明确')
for st,period,olr in [('I','10–25 d',2.5),('II','26–45 d',4),('III','46–65 d',5),('IV','66–90 d',5),('V','91–110 d',5.5)]:
 for group in ['SD','SMA','DMA']:
  air=st in ['IV','V']and group!='SD';q=20 if air else 0
  add('R08462','E1',group,st+' '+period,OLR原文=f'{olr} g VS/L·day（SI表头省day，正文有）',气体='空气'if air else'无空气投加',进气位置='旁流单元液下'if group=='SMA'else'主器直接曝气'if group=='DMA'else NA,供气装置='注射器＋气管/aerator',供氧模式='每日间歇10 min'if air else'无曝气',单次时长='10 min'if air else NA,频率='每日进料后'if air else NA,气体流量原文='约2 mL/min'if air else'0',氧剂量原文='20 mL air/d；0.03 L Air/L reactor.d（0.7L单元）'if air else'0',控制方式='固定体积/手动缓注',总供气mL每天=q,进气O2mL每天_空气21假定=q*.21,统一O2mL每L每天=q*.21/.7 if group=='DMA'else q*.21/3.7 if group=='SMA'else 0,换算说明='F1：20×0.21/3.7=1.135按全SMA系统；局部0.7L为6.0；不沿用0.03为全系统'if air else NA,实际测序='SMA供氧前III/后IV；本阶段是'if group=='SMA'and st in ['III','IV']else'未证实本组/阶段MG；勿将16S作MG',备注='SD/DMA仅前66d平行运行（Fig1），IV/V后续范围未明确'if group!='SMA'and st in ['IV','V']else'')
for id in ['R09236','R12985']:
 setup(id,'A 直接产甲烷AD；共享实验','半连续208 L聚乙烯罐','digestate 133 L；75 L顶空（R09236）','禽垫料PL；wk6 400g/wk、wk23 600g/wk、wk42 1kg/wk；启用400g+4L水','商业中温消化器20 L消化液，来源约43 °C','26.7 °C温室（R09236）；R12985称ambient','未报告；声处理1 kHz连续','wk6/23/42；完整进料计划见正文','R09236 PDF3–4 §2.1；R12985 PDF18–19 §4.1；ZIP Sample key.xlsx',研究规模='试验规模',供氧阶段='产甲烷AD',HRT原文=NR,SRT原文=NR,生物学重复='每处理1反应器；无独立生物重复')
 for wk,feed in [(6,'400 g PL/wk'),(23,'600 g PL/wk'),(42,'1 kg PL/wk')]:
  for group in ['CON','SND','MAT','MST']:
   q=800 if wk>6 and group in ['MAT','MST']else 0
   add(id,'E1',group,f'week{wk}',底物及比例原文=feed,气体='空气'if q else'无空气投加',进气位置='底部污泥层H-manifold，约380 mL'if q else NA,供气装置='H型分配管，孔0.3175 cm',供氧模式='间歇'if q else'无曝气',单次时长='15 min'if q else NA,频率='4次/24h，等间隔'if q else NA,气体流量原文='200 mL/15 min'if q else'0',氧剂量原文='200 mL air×4/d'if q else'0',控制方式='固定供气；声处理为另一因子',总供气mL每天=q,进气O2mL每天_空气21假定=q*.21,统一O2mL每L每天=q*.21/133,换算说明='F1：200×4×0.21/133=1.263；133L消化液而非208L罐',实际测序='是；每反应器/时间1样本',备注='week6尚未施加声/空气，不作处理后比较；两论文同实验同21 BioSample。文库等量混合是上机pool，不是生物样本混合。')
setup('R10163','A 直接产甲烷AD','AnMBR原型顺序批次','22.5 L','淀粉AD1–3；蛋白胨AD4–6；每批4 g COD/L，COD:N:P200:5:1，NaHCO3 4g/L','先前6个月淀粉驯化AnMBR活性污泥','20–22 °C','沼气回流15 L/min混合和膜冲刷','每批至无甲烷产生；绝对批时见Fig1曲线，未给固定时长','正文PDF2–4 §2.1–2.5；SI FigS1/S2',HRT原文=NA,SRT原文=NR,OLR原文='不适用（批次4 g COD/L不是OLR）',pH原文='6.7–8.1；未外加酸碱',生物学重复='顺序实验；各条件独立n未报告',供氧阶段='产甲烷AD')
for n in range(1,7):
 on=n in [2,5];add('R10163','E1',f'AD{n}','顺序批次',气体='空气经膜'if on else'无曝气/冲突待核'if n in [3,6]else'无曝气',进气位置='ZeeLung膜腔供气，无泡扩散；膜面积0.25m²',供气装置='微曝气泵0–5 kPa，根据ORP调压',控制方式='ORP反馈'if on else'无/原文冲突',ORP设定值原文='−150至−100 mV'if on else NA,实际ORP原文='−400至−300 mV（无曝气批次）'if not on else'−150至−100 mV运行范围',实际测序='是；AD2末/AD5末'if on else'否；初始Sludge-Blank另列',备注='§2.2开头AD3/6写with，后文称other tests without；保留冲突。AD3后移走一半污泥补水，前后不可当平行对照。')
add('R10163','E1','Sludge-Blank','实验前原污泥',实际测序='是；初始1样本',供氧模式=NA)
setup('R10492','A 产甲烷AD；气泡水投加','250 mL血清瓶','原文未明确有效液体量；250 mL为瓶容量','稻草:接种物=1:1.5 VS；加水至TS5%','北京WWTP稳定AD','37±2 °C','每日手动摇匀','45 d','accepted PDF2–4 §2.1–2.4',HRT原文=NA,SRT原文=NA,OLR原文=NA,生物学重复='每组3瓶',供氧阶段='气泡水制备后用于产甲烷AD')
for g in ['DW','CO2NW','O2NW','Blank']:
 add('R10492','E1',g,'day0–45',气体='O₂制备气'if g=='O2NW'else'CO₂制备气'if g=='CO2NW'else'无氧气投加',进气位置='独立制备NBW，不是AD直接曝气',供气装置='TL-MBG10-A；20L水，气1 L/min',单次时长='制备O₂NW15 min/CO₂NW10 min',气体流量原文='制备1 L/min；不是进入AD气流',实际测序='DW/CO2NW/O2NW于day30；本组是'if g!='Blank'else'未证实',换算说明='不换算：缺NBW投加体积、有效液体积及气体截留率；制备气不能作投氧量')
setup('R10605','B 产酸阶段','批次血清瓶/半连续CSTR','批次500mL working volume但装400mL；CSTR4 L','初沉污泥；半连续每天排/加1 L','37°C、SRT6d VFAs反应器发酵污泥','37 °C','批次水浴100 rpm；CSTR机械100 rpm','批次9 d；半连续day30取样','正文PDF2 §2.1–2.5；SI FigS1',供氧阶段='VFAs产酸；不是产甲烷AD',控制方式='固定供气；ORP仅监测')
for exp in ['批次','半连续']:
 for g in ['Control','Micro-aeration']:
  add('R10605',exp,g,'9d'if exp=='批次'else'day0–30',HRT原文=NA if exp=='批次'else'4L/1L每日置换→4d（计算；初始只写3L，保留不确定）',SRT原文=NA if exp=='批次'else NR,OLR原文=NA if exp=='批次'else NR,气体='空气'if g!='Control'else'无空气',供气装置='蠕动泵；CSTR底部diffuser',气体流量原文='0.001 vvm（并称4 mL/min）'if g!='Control'else'0',供氧模式='连续'if g!='Control'else'无曝气',频率='连续',实际测序='是；day30控制/微曝气'if exp=='半连续'else'否',换算说明='批次：0.001×400mL=0.4 mL/min，与4mL/min矛盾，禁强算；4L CSTR可对应4mL/min')
setup('R10819','A 直接产甲烷AD','半连续有载体搅拌器','0.7 L','模拟FW（配方引前作）；聚氨酯载体0/10/20/30% Vcarrier/Vreactor','唐家沱WWTP厌氧污泥','35±1 °C','搅拌轴；图S1标90 r/min','称85d，分期1–35/36–80d，末5d不明确','正文PDF2–3 §2.1/2.4；SI FigS1、TableS1',HRT原文='20 d',SRT原文=NR,OLR原文='2.5 g VS/L·d',生物学重复='理化n=3，独立反应器n未说明',供氧阶段='产甲烷AD')
for st in ['I day1–35无曝气','II day36–80微曝气']:
 for g in ['D0','D10','D20','D30']:
  q=5 if st.startswith('II')else 0
  add('R10819','E1',g,st,气体='空气'if q else'无空气',进气位置='液下气管（SI FigS1）',供气装置='注射器',氧剂量原文='5 mL air/次，每日进料后'if q else'0',控制方式='固定体积；ORP上升30–50mV为观察，不是反馈设定',实际ORP原文='相对增加30–50 mV'if q else NR,频率='每日进料后',总供气mL每天=q,进气O2mL每天_空气21假定=q*.21,统一O2mL每L每天=q*.21/.7,换算说明='F1，0.7L；供气时长缺，不能算瞬时流量',实际测序='D0/D20供氧前后有MG结果；阶段映射原文不明确'if g in ['D0','D20']else'未证实MG',备注='§2.4称StageII/III，§2.1仅I/II；不强行校正标签。')
setup('R11724','A 直接产甲烷AD','批次瓶','200 mL','玉米秸秆10g+WAS40g+HZ接种30mL+DL20mL，水补200mL；VS56g/L','杭州牛粪AD＋大连WAS/厨余AD','37 °C','120 rpm','40 d','正文PDF2–3 §2.1/2.2/2.5；FigS1',HRT原文=NA,SRT原文=NA,OLR原文=NA,pH原文='初始7.33',生物学重复='3平行反应器/组；MG n不能据此取3',供氧阶段='产甲烷AD')
for g,q,orig in [('R1',0,'0'),('R2',5,'0.094'),('R3',10,'0.188'),('R4',20,'0.375')]:
 add('R11724','E1',g,'day0–40',气体='空气'if q else'无空气',进气位置='液下（FigS1长针）',供气装置='注射器',频率='每日1次',供氧模式='脉冲',氧剂量原文=f'{q} mL air/d；{orig} mL O₂/(g VS·day)',控制方式='固定体积',总供气mL每天=q,进气O2mL每天_空气21假定=q*.21,统一O2mL每L每天=q*.21/.2,换算说明='F1；气体体积测量温压未给，非STP摩尔剂量',实际测序='是；day40，官方每组1 MG BioSample'if g in ['R1','R4']else'官方仅扩增子，未证实本组MG')
setup('R11751','A 直接产甲烷AD','连续流UASB','1000 mL','葡萄糖→苯酚；Fe(III)15mM水铁矿；初始300mL接种+700mL合成水','大连市政污泥处理厂厌氧池','33±1 °C','未报告；UASB流态','124 d','正文PDF2–3 §2.1–2.5；SI TableS1/TextS1/S4',HRT原文='30 h',SRT原文=NR,供氧阶段='产甲烷AD',生物学重复='每组1反应器；PCoA3点/组层级不明')
for period,feed in [('0–40 d','葡萄糖；COD2500→8000mg/L'),('41–58 d','苯酚500mg/L'),('59–70 d','苯酚1000mg/L'),('71–124 d','苯酚2000mg/L')]:
 for g in ['Control','IMA']:
  add('R11751','E1',g,period,底物及比例原文=feed,气体='含O₂气体，供气空气/纯氧原文不明确'if g=='IMA'else'N₂同频对照',供氧模式='间歇',单次时长='30 min',频率='每3 h',氧剂量原文='14 mL O₂/(Lreactor·day)'if g=='IMA'else'0',控制方式='固定剂量/定时',统一O2mL每L每天=14 if g=='IMA'else 0,换算说明='F2：原文O₂体积归一剂量，直接保留；气体组成未明确，不反推总气量',实际测序='是；末日124d'if period=='71–124 d'else'否；其他阶段未证实')
setup('R12127','A 直接产甲烷AD','500mL瓶顺序批次','100mL接种+350mL牛粪=450mL；原文供气百分比用500mL瓶容','牛粪6%固体；Fe(III)10mM；IMA-P初始2g湿菌丝/450mL，其他加灭活菌丝','杭州有机废物厂后用牛粪驯化污泥','37 °C','未报告','3×36d=108d','正文PDF2–4 §2.1–2.5/Fig2；SI TextS1/S7',HRT原文=NA,SRT原文=NA,OLR原文=NA,供氧阶段='产甲烷AD',生物学重复='每组3平行')
for st,q in [(1,20),(2,20),(3,40)]:
 for g in ['Control','IMA','IMA-P']:
  qa=q if g!='Control'else 0
  add('R12127','E1',g,f'Stage{st}；36d/阶段',气体='空气'if qa else'无空气',供气装置='注射器',频率='每天1次',供氧模式='脉冲',氧剂量原文=f'{qa} mL air/d；作者4%/8% VAeration:VReactor/d',控制方式='固定体积',总供气mL每天=qa,进气O2mL每天_空气21假定=qa*.21,统一O2mL每L每天=qa*.21/.45,换算说明='F1：按配料450mL而非500mL瓶容计算；作者4%/8%使用瓶容，不能混同',实际ORP原文='Stage3约−460→−300mV；6h IMA−429.5，IMA-P−461.25mV（Fig2）'if st==3 and qa else NR,实际DO原文='未报告液相DO；顶空O₂为另一量',测点及阶段='Stage3顶空3h/6h：IMA0.912%/0.070%，IMA-P0.542%/0.036%',实际测序='末日108d各条件MG；各平行独立建库未报告'if st==3 else'否')
setup('R12509','D 非AD参照：青贮复氧','真空袋→开放塑料桶','青贮约2.0kg/袋；复氧1.0L桶容量非有效液体积','香蒲；CK/LB/LP/M；接种10⁶ CFU/g fresh matter','自分离LAB；无AD接种','复氧25 °C','无搅拌','60d青贮后复氧0/3/6/9d','正文PDF2–3 §2.1/2.3；SI TableS1',HRT原文=NA,SRT原文=NA,OLR原文=NA,供氧阶段='青贮后空气复入，不是微曝气AD',生物学重复='4处理×4时间×3=48设计样本；实送文库未核')
for g in ['CK','LB','LP','M']:
 for day in [0,3,6,9]:add('R12509','E1',g,f'复氧day{day}',气体='环境空气'if day else'尚未复氧',进气位置='桶开放/粗棉布覆盖',供氧模式='被动暴露'if day else'厌氧终点基线',控制方式='非定量通气',实际测序='设计48样本后续MG，单样本映射未公开核实',备注='day0是复氧前同历史基线，不是持续至day9的匹配厌氧对照')
setup('R12562','A 产甲烷AD；气泡水投加','批次消化器','2 L working volume（装料1760g，不按密度强改）','种泥160g+脱水泥960g+Air-NBW/DW640g；TC0/2/20mg/L','兰州WWTP浓缩污泥35°C预消化12d','35±1 °C',NR,'38 d','正文PDF2–3 §2.1–2.4；SI TableS1/S2、FigS1',HRT原文=NA,SRT原文=NA,OLR原文=NA,供氧阶段='NBW加入产甲烷AD',生物学重复='各组3平行')
for prefix in ['C','A']:
 for dose in [0,2,20]:
  add('R12562','E1',f'{prefix}{dose}','day0–38',气体='空气NBW'if prefix=='A'else'无NBW/DW',氧剂量原文='640g Air-NBW'if prefix=='A'else'0',供气装置='制备JXWNP-AL01；0.4–0.5MPa，22±1°C15min',实际DO原文='NBW8.83±0.37 mg/L（非消化液；SI TableS2段54–67）'if prefix=='A'else NR,实际测序='day0/4/17/38 MG；具体送样/是否混样未明确',换算说明='不换算：NBW质量、DO与气泡含氧不等于消化器氧转移量')
setup('R13086','B 水解产酸（染料废水；非产甲烷AD）','连续MAHA有载体','25 L','合成染料水；Acid Red GR/PVA/淀粉/葡萄糖各100mg/L；聚氨酯30%','西安第五WWTP二沉污泥，驯化3–5d','ambient laboratory temperature','100/120/140/160 rad/min（原单位）',NR,'正文PDF2–3 §2.1–2.7、PDF6 §3.2；SI FigS1/S3',HRT原文='8 h',SRT原文=NR,OLR原文=NR,供氧阶段='水解产酸',生物学重复='每条件1个多位置复合生物膜样本，非多个独立重复')
for n,(speed,do,otr) in enumerate(zip([100,120,140,160],['0.11±0.01','0.14±0.02','0.18±0.02','0.24±0.04'],[1.21,1.37,1.39,1.29]),1):
 add('R13086','E1',f'R{n}','稳定运行末',搅拌原文=f'{speed} rad/min',气体='空气',进气位置='底部曝气盘，孔0.16mm',供气装置='流量计＋气室＋曝气盘',供氧模式='连续',气体流量原文='0.6 m³/(h·m³)',控制方式='稳定期固定气率；启动DO控制0.1–0.3mg/L，不能把稳定期称DO反馈',实际DO原文=do+' mg/L',测点及阶段='主体DO（PDF6）；SI FigS3另为生物膜深度µm剖面，不混用',实测或推定氧转移原文=f'OTR={otr} mg/(L·h)；停曝DO下降OUR斜率，在稳态OTR=OUR假设下推定',统一氧转移mg每L每天=otr*24,换算说明='F3：OTR×24；这是反应耗氧推定转移，不是进气量',实际测序='是；末期R1–R4各1个复合生物膜MG；没有无曝气组')
setup('R13274','B 产酸阶段；MT','半连续玻璃搅拌器','1500 mL','狗粮:白米饭=1:1质量；TS5.0±0.2%；1400mL底物+100mL种泥','500t/d厨余AD厂沼液','35±1 °C','磁力60 rpm','22 d','正文PDF2–5 §2.1–2.5；SI XLSX',HRT原文='3 d',SRT原文=NR,OLR原文='14.7 g VS/(L·d)',供氧阶段='乳酸发酵',生物学重复='每条件1反应器；独立MT生物重复未报告')
for g,q,ph in [('A0',0,'3.37±0.03'),('A5',5,'3.20±0.03'),('A15',15,'3.08±0.03'),('A40',40,'3.25±0.05')]:
 add('R13274','E1',g,'day22稳态终点',气体='空气'if q else'无空气',进气位置='液下微孔陶瓷扩散器；130×130mm',供气装置='BT100-3J蠕动泵',供氧模式='连续'if q else'无曝气',气体流量原文=f'{q} mL/min',控制方式='固定流量',pH原文=ph+'（稳态实测，无控制设定）',总供气mL每天=q*1440,进气O2mL每天_空气21假定=q*1440*.21,统一O2mL每L每天=q*1440*.21/1.5,换算说明='F1：Q×1440×0.21/1.5；连续供气假设；不与产甲烷组混合',实际测序='是；Fig2四条件MT；重点差异A0/A15；独立文库数未报')
setup('R13671','A 产甲烷AD；气泡水投加','2L瓶批次','2L为瓶容量；实际1350g装料，液体有效体积未报告','牛粪600g+NBW/DW600g+种泥150g；CM:water1:1质量','WAS分别37/25°C预消化10d','37±1或25±1 °C','每日摇1 min','49 d','正文PDF2–3 §2.1–2.4；SI TableS2/MethodsS1',HRT原文=NA,SRT原文=NA,OLR原文=NA,供氧阶段='NBW投加产甲烷AD',生物学重复='每条件3平行')
for g,temp in [('MN','37±1 °C'),('MD','37±1 °C'),('PN','25±1 °C'),('PD','25±1 °C')]:
 add('R13671','E1',g,'day0–49',温度原文=temp,气体='Air-NBW'if g.endswith('N')else'DW无NBW',供气装置='NB制备0.4–0.5MPa，20min，20°C',实际DO原文='NBW8.8±0.2 mg/L；不是消化液',实际ORP原文='NBW+291.5±5.0mV；不是消化液',实际测序='正文day0/21/49，SI方法只称21/49；官方12WGS样本，组名映射不确定',备注='N/Z官方别名不得仅字面配MN/MD；保持原数据状态')
setup('R13817','A 直接产甲烷AD','血清瓶分期批次','450 mL（500mL瓶）','蔬菜40%/肉15%/米饭25%/果皮20%湿重；III/IV各初始补葡萄糖0.5g','市政WWTP种泥37°C，OLR1.5gVS/(L·d)驯化30d','37 °C',NR,'40 d；另同位素及50d实际消化液实验','正文PDF2–4 §2.1–2.6/Fig1；SI §1.1–1.10',HRT原文=NA,SRT原文=NA,OLR原文=NA,供氧阶段='产甲烷AD',生物学重复='主实验未明确；50d验证每组3重复')
for st,period,dose in [('I','0–12d',95),('II','12–32d',190),('III','33–40d内子阶段，确切分界原文不明确',95),('IV','33–40d内子阶段，确切分界原文不明确',190)]:
 for g in ['CK','MG','SMG']:
  on=g!='CK';add('R13817','E1',g,st+' '+period,气体='纯O₂≥99.995%'if on else'无氧投加',进气位置='细孔扩散器液下；SI CFD明确底部',供气装置='注射器针头＋diffuser',供氧模式='每日脉冲',频率='每日',氧剂量原文=f'{dose/1000} L O₂/(L·d)'if on else'0',控制方式='定量脉冲/相位ORP峰目标；未明确闭环开关，非连续DO反馈',ORP设定值原文='峰约−150mV'if dose==95 else'峰约−50mV',测点及阶段='液面下2cm ORP每10s；各相位峰值不等于全期ORP',统一O2mL每L每天=dose if on else 0,进气O2mL每天_原文基准=dose*.45 if on else 0,换算说明='F2：0.095/0.190 L/L/d×1000；×0.45L算单瓶O₂输入',实际测序='是；CK/MG相位II/IV末'if g!='SMG'and st in ['II','IV']else'否/未证实',备注='SMG121°C30min灭活；同位素/CFD不反推真实供气质量流量')
for g in ['Control','Micro-aeration']:
 add('R13817','E3高氨验证',g,'50d',有效体积原文='800mL（1000mL瓶）',底物及比例原文='实际消化液COD4193.70mg/L；TAN3167.44mg/L，无外加种泥',pH原文='初始7.8±0.1',控制方式='间歇氧脉冲峰ORP约−50mV'if g!='Control'else'无曝气',实际测序='未报告此独立实验MG',实验条件出处='SI §1.3段23',生物学重复='每组3')
setup('R13856','C AD化学释氧，非直接通气','半连续CSTR','1.8 L工作；0.2 L顶空','FW米饭400/卷心菜300/猪肉200/豆腐100g/kg；稀释2L','唐家沱WWTP厌氧种泥','35±1 °C',NR,'稳定期；总天数见运行图，方法未明确','正文PDF2–3 §2.1–2.4；SI TextS1',HRT原文='20 d',SRT原文=NR,OLR原文='2.5 g VS/L·d',供氧阶段='产甲烷AD内化学释氧',生物学重复='实验重复3次，MG独立n未知')
for g,additive in [('Control','无添加'),('R1','CaO₂0.01g/L'),('R2','磁铁矿0.4g/L'),('R3','CaO₂0.01g/L＋磁铁矿0.4g/L')]:add('R13856','E1',g,'半连续稳定期',气体='无外源O₂通气；CaO₂化学释氧'if g in ['R1','R3']else'无释氧剂',氧剂量原文=additive,控制方式='每日投料后补至原浓度；非DO/ORP反馈',实际测序='稳定期MG；各组具体独立送样n未报',换算说明='不将CaO₂质量折为实际O₂；理论产率、纯度与真实释放/消耗不同')
setup('R13866','A 直接产甲烷AD','批次圆柱玻璃器','1.5 L','鱼泥700g+接种300g，水补1.5L；VS比3:1；铁泥10g','海口白沙门种泥，鱼泥＋铁泥35°C富集2个月','35 °C',NR,'28 d','正文PDF2–4 §2.1–2.4；PDF6/8；SI FigS1/S5',HRT原文=NA,SRT原文=NA,OLR原文=NA,pH原文='6.7–7.6（实测PDF8）',供氧阶段='产甲烷AD',生物学重复='各组2瓶；末期双瓶混样后MG')
for g,mins,fe in [('Control',0,0),('Fe(III)',0,10),('Fe(III)-AE5',5,10),('Fe(III)-AE10',10,10),('Fe(III)-AE15',15,10),('AE10验证',10,0)]:
 q=150*mins/3;add('R13866','E2无铁验证'if g=='AE10验证'else'E1',g,'day4起每3d；day28末',氧剂量原文=f'150mL air/min×{mins}min/3d；铁泥{fe}g',气体='空气'if mins else'无空气',进气位置='底部液下diffuser',供气装置='12V气泵＋定时开关',供氧模式='间歇'if mins else'无曝气',气体流量原文='150mL/min'if mins else'0',频率='每3d，从day4起',单次时长=f'{mins} min',控制方式='固定气率/定时',实际DO原文={0:NR,5:'0.06mg/L',10:'0.14mg/L',15:'0.20mg/L'}[mins]+'；day4单周期，停曝30–60min不可检出（PDF6、FigS5）',总供气mL每天=q,进气O2mL每天_空气21假定=q*.21,统一O2mL每L每天=q*.21/1.5,换算说明='F1：150×min/3×0.21/1.5；为3日周期平均，不是每天曝气；day0–3无曝气',实际测序='是；主5组末期双瓶混样；AE10独立验证是否MG未明确'if mins else'是；末期混样')
setup('R13884','B 微曝气水解预处理→产甲烷','3L水解罐→36L工作甲烷器','水解3L容量/有效未明；甲烷36L＋24L顶空','厨余米饭/蔬菜咖喱/豆汤/chapati；预水解24h后日进料','当地牛粪中温沼气装置种泥','水解43–48°C；甲烷37→46°C','搅拌器均匀传热，转速未报','中温120d/高温150d分段（Table1）','正文PDF2–3 §2.1–2.3、Table1；SI Tablex1',供氧阶段='氧仅水解预处理；后端AD无持续供氧')
add('R13884','E1串联系统','水解预处理','每批24h',pH原文='7.2–7.5',气体='空气',供氧模式='连续预处理',气体流量原文='0.19–0.22 vvm',单次时长='24 h',控制方式='固定曝气范围',实际测序='否；后端/初始样本MG',换算说明='不换算：3L为fermenter capacity，实际液量不明；不能把水解投氧分摊到36L甲烷器')
for temp,stages in [('37 °C',[('1–18',1.14,51),('19–41',1.48,51),('42–77',1.68,45),('78–120',1.68,40)]),('46 °C',[('1–12',1.14,73),('12–26',1.69,51),('27–49',1.69,45),('50–84',1.84,40),('85–98',1.95,36),('99–115',2.6,30),('116–150',2.98,30)])]:
 for period,olr,srt in stages:add('R13884','E1串联系统','MP-EBD'if temp.startswith('37')else'TP-EBD',period+' d',温度原文=temp,OLR原文=f'{olr} gVS/L/D',SRT原文=f'{srt} d',HRT原文=NR,气体='甲烷器未供气；底物已微曝气水解',实际测序='MG MP day54，TP day75（原文各自阶段时轴；仅对应含采样日的行）'if (temp.startswith('37')and period=='42–77')or(temp.startswith('46')and period=='50–84')else'本阶段未证实MG',备注='不同温度/负荷时轴，非有氧与厌氧平行；Table1的12d边界重叠原样保留')
add('R13884','E1串联系统','SM-EBD','初始接种',实际测序='是；初始污泥，不是处理匹配对照')
setup('R13904','B 好氧预处理→厌氧产酸','堆肥箱/热处理→干式产酸器','预处理SH30kg；CK每10L容器10kg；后端每器5kg+7L淋滤液','猪粪:麦秸5:1湿重','底物内源菌；未另报接种','预处理SH自热70°C，CK外加热70°C；后端温度未报告','淋滤循环；速率未报告','SH22h升温后12h；后端51d','正文PDF3–5 Methods/Table1/FigA1；SI TextA1、FigA2',供氧阶段='前端好氧预处理；后端严格厌氧产酸',生物学重复='后端3独立反应器；SH前端30kg单堆后分样不是3堆')
for g in ['CK','SH']:
 add('R13904','E1串联',g,'预处理',气体='环境空气强制通气'if g=='SH'else'热处理空气暴露未定量',供气装置='泡沫箱55×50×80cm，底孔板/曝气管',供氧模式='间歇'if g=='SH'else NA,单次时长='5 min'if g=='SH'else NA,频率='每小时'if g=='SH'else NA,气体流量原文='600–800 mL/min'if g=='SH'else NR,控制方式='定时/固定气率',实际测序='前端16S，不计MG',换算说明='只有通气率/时间，没有可用有效液体积，不作L液体归一')
 for phase in ['I day1–9','II day10–21','III day22–43','IV day44–51']:
  add('R13904','E1串联',g,phase,HRT原文=NA,SRT原文=NA,OLR原文=NA,气体='后端N₂置换后无空气',实际测序='是；day51固体残渣，每反应器采样；独立文库未明确'if phase.startswith('IV')else'否')
setup('R13920','A 产甲烷AD；气泡水投加','500mL Scott Duran BMP瓶','实际242+58+100=400mL；原文total working volume500mL，冲突并列','猪场废水242mL+种泥58mL+NBW/DW100mL；VS比1:1.03','长期稳定实验室AD污泥','37±1 °C','连续120 rpm','28 d','正文PDF2–4 §2.1–2.3；SI TableS2/FigS1',HRT原文=NA,SRT原文=NA,OLR原文=NA,pH原文='实测7.9–8.1（正文PDF4；SI图初期有变化）',供氧阶段='NBW投加产甲烷AD',生物学重复='各处理3瓶；MG独立文库n未报')
for g in ['DW','Air-NBW','O2-NBW','O3-NBW']:
 add('R13920','E1',g,'day0–28',气体={'DW':'无NBW','Air-NBW':'实验室空气','O2-NBW':'O₂99.99%','O3-NBW':'O₃99.99%（原文，非O₂）'}[g],进气位置='独立NBW制备，非AD直接曝气',供气装置='NANOTM MF-5000；液流8 L/min；气0.5 L/h；20min',氧剂量原文='NBW100mL一次性添加'if g!='DW'else'0',控制方式='固定NBW投加；无DO反馈',实际测序='有MG；0/7/14/21/28d仅为液体采样日，不推断各日测序',换算说明='不换算：制备气输入及NB数不等于NBW实际携带或向AD转移O₂；O₃不能视作O₂')
# Figure 1 resolves the phase boundary absent from the prose; never invent stages.
rows=[r for r in rows if not(r['文献ID']=='R08462' and r['实验组'] in ['SD','DMA'] and r['运行阶段或时间'].split()[0]in ['IV','V'])]
for r in rows:
 if r['文献ID']=='R13817':
  if r['运行阶段或时间'].startswith('III '):r['运行阶段或时间']='III days33–36（Fig1b）'
  if r['运行阶段或时间'].startswith('IV '):r['运行阶段或时间']='IV days37–40（Fig1b）'
for phase,period,dose in [('I','0–5d',95),('II','5–10d',95),('III','10–20d',190)]:
 add('R13817','E2同位素','MG转接15N示踪',phase+' '+period,有效体积原文='未报告（转接新反应器有效液量）',底物及比例原文='合成水COD2030.34mg/L、15NH4-N267.75mg/L；Ca10mg/L、Mg10mg/L',气体='纯O₂',频率='每日脉冲',氧剂量原文=f'{dose/1000} L O₂/(L·d)（Fig1c）',统一O2mL每L每天=dose,控制方式='相位脉冲；图1c所示ORP观察范围，不认定连续闭环',实际测序='未报告本示踪独立样本MG',实验条件出处='正文PDF3 Fig1c；SI §1.1–1.2段17–20',HRT原文=NA,SRT原文=NA,OLR原文=NA)
# No measured or normalized inlet oxygen is fabricated for air of unreported composition.
for r in rows:
 if '总供气mL每天'in r:
  v={'R08462':(3.7 if r['实验组']!='DMA'else .7),'R09236':133,'R12985':133,'R10819':.7,'R11724':.2,'R12127':.45,'R13274':1.5,'R13866':1.5}.get(r['文献ID'])
  if v:r['统一总供气mL每L每天']=r['总供气mL每天']/v
  r.pop('进气O2mL每天_空气21假定',None)
  if r['文献ID']not in ['R13817','R11751']:r.pop('统一O2mL每L每天',None)
  r['换算说明']='F1：总气mL/d÷有效液体积L；本行总气='+str(r['总供气mL每天'])+'mL/d，归一气量='+str(r.get('统一总供气mL每L每天','未报告'))+'mL/(L·d)。空气O₂比例未报告，不输出进气O₂剂量；不当作氧转移量。'
  if r['文献ID']=='R08462':r['换算说明']+='SMA按全系统3.7L；局部0.7L另为20/0.7=28.57mL air/(L·d)；DMA0.7L。'
  if r['文献ID']=='R12127':r['换算说明']+='按100+350=450mL配料；作者4%/8%按500mL瓶容，两个基准并列。'
  if r['文献ID']=='R13866':r['换算说明']+='150mL/min×单次分钟/3d；从day4起的周期平均，不是每天曝气。'
 if r['文献ID']=='R11724':
  original={'R1':0,'R2':.094,'R3':.188,'R4':.375}[r['实验组']];r['统一O2mL每L每天']=original*56;r['换算说明']='用原文明示mL O₂/(gVS·d)×初始56gVS/L；例如0.094×56=5.264。不是用空气比例补算；与20mL空气×21%有四舍五入差异。'

# Fill common fields without conflating unknown, absence and inapplicability.
fields=['HRT原文','SRT原文','OLR原文','pH原文','生物学重复','气体','进气位置','供气装置','供氧模式','单次时长','频率','气体流量原文','氧剂量原文','控制方式','DO设定值原文','ORP设定值原文','实际DO原文','实际ORP原文','测点及阶段','实测或推定氧转移原文','实际测序','采样时间','换算说明','备注']
AM={a['paper_id']:a for a in A}
for i,r in enumerate(rows,1):
 a=AM[r['文献ID']];r['行编号']=f'COND{i:04d}';r['题名']=a['title'];r['DOI']=a['doi'];r['供氧口径']=r['口径'];r['测序类型']=a['omics']
 for f in fields:r.setdefault(f,NR)
 r['原件入口']='; '.join(x['path'] for x in assets if x['id']==a['paper_id']and '/fulltext/'in x['path']);r['测序数据状态_沿用最新']=a['availability'];r['项目号']=';'.join(a['project_accessions'])or NR
# Explicit comparators refer to actual condition-row IDs, including longitudinal limitations.
for r in rows:
 id=r['文献ID'];g=r['实验组'];phase=r['运行阶段或时间'];target=None;targetphase=phase;ex=r['独立实验编号'];why='同阶段同底物对照；独立性另见重复列'
 if id in ['R09236','R12985']:target={'MAT':'CON','MST':'SND','SND':'CON'}.get(g);why='空气与声因素分开；week6未施处理，不构成处理后氧对照'
 elif id=='R10492':target='DW'if g in ['O2NW','CO2NW']else None;why='水处理对照；CO₂NW不等于微曝气'
 elif id=='R11724':target='R1'if g!='R1'else None
 elif id=='R12127':target={'IMA':'Control','IMA-P':'IMA'}.get(g);why='IMA-Control检验供气；IMA-P/IMA检验相同供气下真菌效应'
 elif id=='R12562':target='C'+g[1:]if g.startswith('A')else None
 elif id=='R13671':target={'MN':'MD','PN':'PD'}.get(g)
 elif id=='R13920':target='DW'if g!='DW'else None
 elif id=='R13274':target='A0'if g!='A0'else None
 elif id=='R11751':target='Control'if g=='IMA'else None
 elif id=='R13817'and ex.endswith('E1'):target={'MG':'CK','SMG':'MG'}.get(g);why='MG-CK为氧处理；SMG-MG是灭活对照，非厌氧对照'
 elif id=='R13866':target='Fe(III)'if g.startswith('Fe(III)-')else'Control'if g=='Fe(III)'else None;why='铁泥添加一致时比较供气时长；Fe(III)-Control仅铁效应'
 elif id=='R10605':target='Control'if g!='Control'else None
 elif id=='R13856':target={'R1':'Control','R2':'Control','R3':'R2'}.get(g);why='化学/材料干预，非直接通气氧效应'
 elif id=='R13904':target='CK'if g=='SH'else None;why='前端好氧/热处理对照；后端条件承接，不是产甲烷有无氧对照'
 elif id=='R13086':target='R1'if g!='R1'else None;why='同气率下水动力参照；没有严格无曝气组'
 elif id=='R10163'and g in ['AD2','AD5']:target='AD1'if g=='AD2'else'AD4';why='顺序前后、对照批未MG；不能视为双侧独立shotgun对照'
 elif id=='R10819'and phase.startswith('II'):target=g;targetphase='I day1–35无曝气';why='同载体前后时间比较；阶段标签和MG重复存在歧义'
 elif id=='R07202'and phase=='微曝气稳态':target=g;targetphase='厌氧阶段';why='同一次重复前后；本篇厌氧阶段无MG'
 elif id=='R08462'and g=='SMA'and phase.startswith('IV'):target='SMA';targetphase='III 46–65 d';why='相同OLR5.0的SMA前后；不是独立平行有/无氧MG'
 candidates=[x for x in rows if x['文献ID']==id and x['独立实验编号']==ex and x['实验组']==target and x['运行阶段或时间']==targetphase]if target else []
 r['对照行编号']=';'.join(x['行编号']for x in candidates)or'不适用/本行是基准或无匹配对照'
 r['比较解释']=why if candidates else'本行基准/条件记录；未建立额外对照配对'
 if candidates:r['比较编号']=id+'-PAIR-'+candidates[0]['行编号']

# Global sequencing design ledger keeps exact existing wording and explicit manuscript vs official conflicts.
seq=[]
for a in A:
 id=a['paper_id'];s=S[id];seq.append({'文献ID':id,'题名':a['title'],'口径':cfg[id]['口径'],'测序类型':a['omics'],'数据产生或复用':a.get('data_generation_mode'), '实际测序处理对照_原核实':a['treatment_control'],'实验组行关联':';'.join(r['行编号']for r in rows if r['文献ID']==id),'采样时间及样本数_原核实':a['sequencing_sample_count_as_reported'],'独立生物学重复_原核实':a['biological_replicates_as_reported'],'混样说明':'R13866双反应器混样；R13086多位置复合；其他未明确时不推定'if id in ['R13866','R13086']else'未报告/见原样本设计；文库上机pool不等于生物样本pool','项目号':';'.join(a['project_accessions'])or NR,'最新数据可用状态':a['availability'],'状态代码_原值':a['availability_code'],'测序平台':a.get('platform_as_reported'), '取样与测序证据位置':a['source_locations'],'原筛查方法位置':s['reviewed_locations'],'证据ID':';'.join(a['evidence_ids']),'状态依据文件':'omics_dataset_discovery/existing_articles_availability_audit.json（本分支已有，未再次联网核验）','限制':a.get('prior_audit_availability','')})
# one-paper presentation table, individual experiments remain in detailed sheets
summary=[]
for a in A:
 id=a['paper_id'];rr=[r for r in rows if r['文献ID']==id];summary.append({'文献ID':id,'题名':a['title'],'DOI':a['doi'],'口径':cfg[id]['口径'],'温度':cfg[id]['温度原文'],'反应器及有效体积':cfg[id]['反应器类型']+'；'+cfg[id]['有效体积原文'],'底物':cfg[id]['底物及比例原文'],'供氧设计':a['oxygen_supply'],'处理与测序对照':a['treatment_control'],'MG或MT':a['omics'],'样本/重复限制':a['sequencing_sample_count_as_reported']+'；'+a['biological_replicates_as_reported'],'项目号':';'.join(a['project_accessions'])or NR,'数据状态':a['availability'],'主表行数':len(rr),'共享研究':'同R09236/R12985，禁止加总成两个独立实验'if id in ['R09236','R12985']else'未识别重复实验','出处':cfg[id]['实验条件出处']})
# machine-readable normalized study/arm records, scoped exports, and exact field-source ledger.
dump(O/'experimental_arms.json',rows);dump(O/'paper_summary.json',summary);dump(O/'sequencing_design.json',seq)
provenance=[]
for a in assets:provenance.append({'类型':'原件','文献ID':a['id'],'字段或规则':'源文件SHA256','原文值/说明':a['sha256'],'出处':a['path'],'核对范围':'全文方法/运行设计＋已存附件；未下载FASTQ'})
for r in rows:
 for f in ['有效体积原文','底物及比例原文','温度原文','HRT原文','SRT原文','OLR原文','气体流量原文','氧剂量原文','实际DO原文','实际ORP原文','实测或推定氧转移原文','换算说明']:
  if r.get(f,NR)!=NR:provenance.append({'类型':'实验参数','文献ID':r['文献ID'],'字段或规则':r['行编号']+' '+f,'原文值/说明':r[f],'出处':r['实验条件出处'],'核对范围':r['独立实验编号']+' '+r['实验组']+' '+r['运行阶段或时间']})
for key,val in {'F1':'气体体积×事件频率/时间→总气mL/d；除有效液体积L得总气mL/(L·d)。原文未给空气O₂比例时不输出O₂换算。只有原文明示O₂剂量才可另行换算；无原始温压不换算到STP。','F2':'原文已给O₂体积/L/d时只换单位，不反推未知总气量；不当作转移量。','F3':'OTR mg/(L·h)×24→mg/(L·d)；保留OUR=OTR稳态假设，与进气O₂另列。','缺失值':'未报告=已核方法/现存附件无明确可填值；原文不明确=冲突或映射/基准模糊；不适用=批次HRT/SRT/OLR或无相应操作。','范围':'A直接产甲烷AD；B产酸/预处理；C化学释氧AD；D非AD参照。无公开数据不影响条件纳入。原22篇21MG+1MT；既有数据发现未新增确认的直接微曝气AD文章。','旧新状态':'仅沿用e4d5177c分支最新状态与依据日期，不把2026-11-13报告日期冒充逐项目当天联网核验。','批次负荷':'批次初始gCOD/L、gVS/L、底物比不填成每天OLR；SRT不自动等于HRT。','对照':'有无曝气匹配组和双组shotgun与公开样本可匹配是三个不同判断。单反应器纵向采样不是独立生物学重复。'}.items():provenance.append({'类型':'规则','文献ID':'全局','字段或规则':key,'原文值/说明':val,'出处':'本轮方法定义；非论文原值','核对范围':'全部'})
dump(O/'provenance_and_conversions.json',provenance)
# Keep later non-AD method references separate, never append them into direct AD counts.
refs=[]
for r in read(D/'reused_cached_fulltext_methods.json'):
 refs.append({'文献ID':r['paper_id'],'项目号':r['project_id'],'口径':'D 后续非AD参照（不计原22）','方法原文位置':r['existing_cached_source'],'已读章节':'；'.join(s['section']for s in r['sections_read']),'条件与方法原文':'\n'.join(s['verbatim']for s in r['sections_read']),'限制':'泥炭/沉积物参照，非微曝气AD；仅保留既有方法证据，不计主表'})
wb=Workbook();wb.remove(wb.active)
mainfields=['行编号','文献ID','题名','DOI','口径','独立实验编号','共享研究编号','比较编号','对照行编号','比较解释','实验组','运行阶段或时间','研究规模','反应器类型','有效体积原文','底物及比例原文','接种来源','供氧阶段','温度原文','pH原文','HRT原文','SRT原文','OLR原文','搅拌原文','实验总时长原文','生物学重复','气体','进气位置','供气装置','供氧模式','单次时长','频率','气体流量原文','氧剂量原文','控制方式','DO设定值原文','ORP设定值原文','实际DO原文','实际ORP原文','测点及阶段','总供气mL每天','统一总供气mL每L每天','进气O2mL每天_原文基准','统一O2mL每L每天','实测或推定氧转移原文','统一氧转移mg每L每天','换算说明','实际测序','采样时间','测序类型','项目号','测序数据状态_沿用最新','实验条件出处','原件入口','备注']
def csvout(name,data,keys=None):
 keys=keys or list(dict.fromkeys(k for r in data for k in r));f=O/(name+'.csv')
 with f.open('w',encoding='utf-8-sig',newline='')as out:
  w=csv.DictWriter(out,fieldnames=keys,extrasaction='ignore');w.writeheader();w.writerows(data)
def sheet(name,data,keys=None):
 keys=keys or list(dict.fromkeys(k for r in data for k in r));ws=wb.create_sheet(name);ws.append(keys)
 for r in data:
  values=[]
  for k in keys:
   v=r.get(k,NR);v=json.dumps(v,ensure_ascii=False)if isinstance(v,(dict,list))else v
   if isinstance(v,str):v=re.sub(r'[\x00-\x08\x0b-\x0c\x0e-\x1f]','',v);assert len(v)<32767
   values.append(v)
  ws.append(values)
 ws.freeze_panes='E2'if name=='实验组与供氧参数'else'B2';ws.auto_filter.ref=ws.dimensions;ws.sheet_view.zoomScale=70
 for c in ws[1]:c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='174B66');c.alignment=Alignment(wrap_text=True)
 ws.row_dimensions[1].height=40
 for i,k in enumerate(keys,1):ws.column_dimensions[get_column_letter(i)].width=18 if i<3 else 35 if '原文'in k or '出处'in k or '限制'in k else 27
 for row in ws.iter_rows(min_row=2):
  ws.row_dimensions[row[0].row].height=72
  for c in row:c.alignment=Alignment(wrap_text=True,vertical='top');c.fill=PatternFill('solid',fgColor='EDF5FA'if c.row%2==0 else'FFFFFF')
 return ws
sheet('论文概览',summary);sheet('实验组与供氧参数',rows,mainfields);sheet('测序设计与数据状态',seq);sheet('来源及换算说明',provenance)
sheet('直接AD实验组',[r for r in rows if r['口径'].startswith('A')],mainfields);sheet('预处理与产酸实验组',[r for r in rows if r['口径'].startswith('B')],mainfields);sheet('化学释氧与非AD参照',[r for r in rows if r['口径'].startswith(('C','D'))],mainfields);sheet('后续非AD方法参照',refs)
wb.save(O/'shotgun_AD_experimental_conditions.xlsx');csvout('experimental_arms_utf8',rows,mainfields);csvout('paper_summary_utf8',summary);csvout('sequencing_design_utf8',seq)
print('PAPERS',len(summary),'ARMS',len(rows),'SCOPE',dict(collections.Counter(r['口径'].split()[0]for r in summary)))
