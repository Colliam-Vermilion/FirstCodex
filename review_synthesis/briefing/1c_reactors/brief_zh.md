# 微曝气消化中的残酸、转化时间与甲烷回收

## 汇报先讲这三点

**原稿表2可保留，图上请将“呼吸损失”写成“直接氧化的条件上限”。** [Zhu 等 2022a，Fuel，Table 3](https://doi.org/10.1016/j.fuel.2022.123604) 的高剂量组，第13天名义投氧至多覆盖甲烷平均缺口的 **20.1%**，第40天相对第13天的缺口缩小 **47.1%**。两数都以第13天的51.8为分母，不能相加拆分损失。只看第40天，氧量在计量上似乎足够，这个解释在前26天不成立。条件为同气体状态、同VS分母和按日投氧，详见下表。

**相似酸峰可以先于相反的甲烷响应。** 同一批玉米秸秆中，低、高剂量峰值分别为2368±81和2396±56 mg/L，峰日却为第6和9天，40天甲烷为262.0和215.9 mL/g VS，对照243.3。Fig.3a–b还显示两处理第12天的纤维素酶峰均高于对照。原稿§2.3宜把峰日称为采样到的最大值出现日。它限制了净积累转为净下降的时间范围，不能精确定位生产与消费通量的交点，更不能确认哪种菌消费了酸。

**教授可能追问：酸没有明显积累，能否排除甲烷受损？** [Taiwo 等 2025，§3.1.3、Fig.7](https://doi.org/10.3389/frsus.2025.1681014) 的一对连续反应器中，跨期VFA约384与365 mg/L，未见显著积累，投气罐三期甲烷指标却均低于各期对照。总COD去除率61.32%与63.90%也未检出显著差异。相同残余量可来自生成和消费一起减少，或消费去向改变。这里酸为跨期汇总，不能把它配给单期甲烷或视为等速转化。换气体、pH和咖啡因扰动也限制因果归属。

[英文投屏表、可编辑复算及原件定位](reactor_table.xlsx) · 首批6篇、6个研究系列、12组比较，含一个无匹配零量的高空气组。按论文或实验系列看证据，未把多剂量与多时期作为独立重复。

## §4.2 时间分辨的反证

[1] §2.2与Table 1，37°C三重复，5.6 g秸秆TS和2.0 g接种物TS，200 mL工作液，每日用注射器注氧，非空气体积。§2.5.6水置换测气、GC测甲烷与分项酸；Fig.1明示扣除接种物空白。未见逐剂量空白、注氧和收气温压及干湿统一的充分说明。Table 3给各段量，逐段相加，不用Gompertz拟合终点。投氧量单位为 mL O₂/(g VS·d)，下表为 mL CH₄/g VS。

|截至日|无氧累计|0.2累计|0.8累计|0.8 缺口 / 上限|1.6累计|1.6 缺口 / 上限|1.6 超出量 D−B|
|---:|---:|---:|---:|---:|---:|---:|---:|
|13|91.6|113.0|88.5|3.1 / 5.2|39.8|51.8 / 10.4|41.4|
|26|201.8|221.0|191.6|10.2 / 10.4|159.9|41.9 / 20.8|21.1|
|40|243.3|262.0|238.2|5.1 / 16.0|215.9|27.4 / 32.0|−4.6|

D 为无氧累计减处理累计。还原2 mol O₂与从CO₂生成1 mol CH₄对应相同电子数。B = 日剂量 × 天数 × k / 2，k 包含同摩尔气体体积的基准换算与投氧VS/计产VS。表取 k=1，假设所有投氧都氧化原可产甲烷的供体。若投氧按总VS而产气按秸秆VS，仅分母就使k约1.269（示例，未认定论文如此）。高剂量第13、26、40天需k分别达到4.98、2.01、0.86才可覆盖均值差。未转移的氧及氧化硫化物等会压低可用上限。

高剂量中、末两段相对对照分别多9.9和14.5，故缩小量24.4/51.8。Fig.2中日产峰由对照第10天推到第15天。反之，低剂量第13天领先21.4，终点只领先18.7。第13天从0.8升至1.6时额外氧化容量仅5.2，缺口却增加48.7。支持存在时序变化，不能把超出量全解释为延迟，残余底物、细胞合成、气体回收偏差也需考虑。反过来D≤B只说明计量上容许。

**误差边界。** Fig.1误差棒为三重复SD，Table 3未另定义分段±。高剂量13天的两组均值各向内移一个所报±，D−B仍为26.8；前两段均如此移动则第26天余2.1。这只是敏感性情景，重复瓶跨期协方差未知，不能直接加总SD或声称新差异显著。0.8组第26天余量仅0.2，四个一位小数的舍入极限已达0.2。作者报告低剂量+7.8%，分期显示值重算约+7.7%，写作标明口径。

## §2.3 和 §4.1 可用于对照的反应器证据

- [Zhu 等 2022b，Figs.1–2](https://doi.org/10.1016/j.renene.2022.06.106) 同团队另一实验。1.1 g VS/L/d下第51–77天处理甲烷先低于对照，末30天中位反高6%。第238天较高残酸与较高末段甲烷并存。中间阶段酸比较的对照和处理写作第177和178天，0.53到0.65 g/L也与作者所报45.7%不符。建议写“阶段末附近”，不引该百分比。
- [Zhan 等 2023，Fig.4、Table 4](https://doi.org/10.1016/j.biortech.2022.128351) R2从停气到投空气再撤气，出水酸265→430→306 mg乙酸当量/L，日甲烷116→141→128 NmL/g添加VS。投气期甲烷比例却从52.85%降至50.60%。对自身前期增21.5%，对同期R1作者报增18.34%。R1表列跨期均值不可替换同期值。此例同时挑战用残酸或气体比例判断甲烷回收。
- [Kozera 等 2026，Table 3及酸结果](https://doi.org/10.1016/j.biteb.2026.102593) 5和8 mL O₂/g VS实际通过空气投加。相对同期对照甲烷均高，残酸方向反转，第二次仅数值略高。先后期与剂量不能分离，且气体组分按CH₄与CO₂归一，气体衡算需核氮稀释。
- [Morello 等 2021，Table 2、Fig.4](https://doi.org/10.3390/su13179869) 第二次取泥改变初始酸背景。高投气组第17天起有积酸。不能把不同污泥批次拼成“无积酸仍减产”的干净梯度，故以上述Taiwo作限定性反例。

### English text for the transition from §2.3 to §3

A residual acid concentration records the balance of several fluxes. In corn straw batches, nearly identical peak VFA concentrations preceded a gain in methane yield at the lower oxygen dose and a loss at the higher dose (Zhu et al., 2022a). During continuous codigestion of wheat straw and poultry litter, daily air injection increased both effluent VFAs and methane yield relative to the preceding period. Both declined when aeration stopped (Zhan et al., 2023). Conversely, Taiwo et al. (2025) reported no significant buildup of VFAs across the study, although methane production in the aerated reactor fell below the concurrent control in each dosing phase. These observations leave two distinct possibilities open. Oxygen exposure may change how rapidly fermentative products become available, or it may change which organisms consume them. Following the parent acid, its products and methane through the same interval helps distinguish these possibilities.

### 版本

输入综述 [ddd83a4](https://github.com/Colliam-Vermilion/FirstCodex/tree/ddd83a41967d406710d62910045dc8d684b9f3fd/review_synthesis/briefing/3_mechanisms)，只读数据 [87d719c](https://github.com/Colliam-Vermilion/FirstCodex/tree/87d719cd5ad7820928c378abd43b18fd6f849e3d/results/ad-oxygen-literature-20261006)。已读机制简报、证据表和日志，按新版 AD_manuscript_mechanisms.docx 的45篇及三表定位。未附原Excel，按任务书24篇DOI索引核对，重合7篇，即新版[1,2,3,35,37,39,45]，不声称复原原29行。核读深度按比较记录。
