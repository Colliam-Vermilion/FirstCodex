# 从酸的去向判断甲烷回收

[投屏、原件定位及三组可编辑衡算](reactor_table.xlsx) · [逐篇核读与待核清单](progress_delta.csv) · [第一批快照](https://github.com/Colliam-Vermilion/FirstCodex/tree/dc813dc1ceca453953bde1164ab724057f89befe/review_synthesis/briefing/1c_reactors)

## 汇报先讲的三个修订

**1．§2.3 保留相似酸峰和相反甲烷响应，收窄对“消耗速度”的表述。** 玉米秸秆低、高剂量的酸峰为2.37与2.40 g/L，40天甲烷相对无氧约增8%与降11% [1]。相近峰高不能预测甲烷，采样峰日也不能定位总消费超过总生成的精确时点。黑水中把投氧从50增至150 mg O₂/L/周期，出水酸从325降至199 mg/L，同时水解效率从37.7%降至25.1%，甲烷生成效率虽回升至24.6%，仍低于无氧的39.9% [3，Fig.1]。**底物少生成也会留下更少的酸。** 建议将 “The peaks indicate when acid consumption overtook production” 改为 “The sampled maxima mark a change in net acid accumulation. They do not resolve the rates of acid formation and uptake.”

**2．§4.1 在象草恢复案例之后加入同一配比的负荷反例。** 餐厨垃圾与污泥按VS 80∶20共消化，低、中、高负荷下甲烷产率依次表现为显著增加、数值略降但未显著、显著下降。已有酸积累并不保证增加一个消费者就能解除限制。只有当积累的产物确实抑制上游、清除它能恢复通量、下游还有转化余量时，才预期有动力学收益；能否增产另取决于释放的电子有多少回到甲烷。下表给出了目前最值得加进正文的一组数。

**3．§4.2–4.3 将日速率、累计缺口和离开系统的底物分开。** 保留原稿表2，把20.1%标为直接氧化至多可覆盖的比例，47.1%标为累计缺口缩小比例。补一项独立的同条件日速率核验和一次换气导致的短时下降。§4.3 的 [45] 将 *unmixed controls* 改为 *controls without air injection*，所有组每天都手摇。能否追回早期缺口取决于恢复时还剩多少可利用底物；换气造成的稀释、取气及溶解气变化须先排除。

### 最值得投屏的负荷对照

[Chuenchart 等，2025](https://doi.org/10.1016/j.biortech.2025.132398)，Fig.2a–k、§3.2.2、补表S2与补图S1b。35°C，HRT 20 d，均有沼气回流，无氧→隔日按ORP升高25 mV控制投氧。表取补图同一负荷试验的显示均值，显著性沿用作者对甲烷的检验。

|进料负荷 g VS/L/d|总酸 mg乙酸当量/L|乙酸 / 丙酸 mmol/L，各自前→后|甲烷 NmL/g VS|解释|
|---:|---:|---|---|---|
|2.25|758→802|1.90→1.80 / 0.21→0.15|385→403，+4.4%|总滴定量略升，两项单酸均值略降|
|4.0|1434→2109|2.33→7.95 / 0.22→1.61|434→430，未显著|酸已明显累积，产率的均值差仍小|
|6.0|2757→5925|18.11→79.42 / 1.87→6.78|470→419，−10.9%|失稳前已以乙酸积累为主，sCOD也升高|

最强反例是 [Nguyen 等，2019，Fig.2B–C](https://doi.org/10.1016/j.watres.2019.115080)。象草在5 g VS/L/d失稳后启动间歇投氧，12天内总酸9.2→3.0 g乙酸当量/L，甲烷40→114 NmL/g VS。另两次运行也恢复，却均缺同历史无氧恢复对照。[38] 的两个组学样本系列复用了这些运行，不能增加独立支持。关键在于原来积累的酸能否被下游利用。仅用负荷高低、原料名称或起始酸浓度预测方向，都会遇到反例。

**限定与可检验预期。** 共消化各阶段的氧输入随ORP调整，29–82 mL O₂/L/d是全研究范围。高负荷失稳点被剔除，部分化学指标只剩一次运行。氨、时期和进料负荷共变。配比试验在同为80∶20、2.25负荷时为378→377，负荷试验合并运行才见385→403，不能挑一个当作第二项独立验证。配比试验40∶60的VFA/碱度正文与补图也不符。故不采纳普适的碱度分界。若原有限制是产物抑制，应先见乙酸等下降伴随母酸净转化加速，并在产物利用能力保留时才见额外甲烷；若乙酸本身已不能及时利用，则预期乙酸留存或外排增加。负荷系列支持条件性预测，未直接分解通量。

## §4.1 先区分解除抑制和增加底物供给

[上一任务的机制证据](../3_mechanisms/evidence.csv)给出了真正能分辨机制的参照。2BE.a 中 *Syntrophomonas wolfei* 与 *Methanospirillum hungatei* 已受乙酸抑制，引入 *Methanosarcina barkeri* 后丁酸转化才恢复。2MG.c 中 *S. zehnderi* 与 *M. formicicum* 的辛酸共培养在2%顶空氧下有无 I1 和 I2 伙伴时辛酸消耗分别为2.1与0.1 mmol/L；2DU.a 是另瓶甲酸和氢的去向。不能把这些结果拼成反应器内的碳收支。在本轮直接消化案例中，残酸与甲烷确有分离，尚未找到同一中间物消费速率与其碳最终进入甲烷比例的直接双测。建议把“决定”降为“限制可能获得的收益”，保留原稿提出的无氧基线活性比较。

- [Fu 等，2016，Figs.1、4](https://doi.org/10.1016/j.cej.2015.11.070) 的热消化玉米秸秆低量组VS去除49.3%→54.3%，累计甲烷增加16.5%。另瓶乙酸和氢营养产甲烷速率也较高，但接种物分别来自不同处理且测定时供气也不同，无法识别投气前的限速步。[35] 的麦秸高量组可溶糖峰反而升约15%、累计甲烷降约4%。两例共同限定“更多可溶物足以增产”。
- [Mahdy 等，2020，Figs.1–3](https://doi.org/10.1016/j.chemosphere.2020.126687) 鸡粪批次30 mL空气/g投入VS时H₂S降低58%，甲烷190→335 mL/g投入VS。50剂量降至199，仍略高于无氧。硫化物缓解及无机硫耗氧都是替代解释，气相H₂S降幅不能直接换算氧分配。
- [Wang 等，2025，Fig.1、3及Table S1](https://doi.org/10.1021/acs.est.5c04187) 的两台UASB同加铁，N₂同时间表对间歇氧。第104–124天酚去除28.64%→78.31%，甲烷0.83→1.53 L/L/d。自由基检测提示铁循环可能参与难降解底物转化，不能把增益一概归为兼性伙伴耗酸。按正文对照日量与去除负荷重算约236 mL/g去除COD，与所报248.71不合，建议只引体积速率。此例限于富铁含酚系统。

## §4.2 另外三种时间证据各能排除什么

**同负荷日均速率允许核验名义氧量。** [Zhao 等，刊年2027、在线2026，Table 2、Fig.1c、Table S3](https://doi.org/10.1016/j.biortech.2026.135704) 每天投空气1分钟。以各自无空气组为参照，33.3 mL/L/min下9/9均值较高，66.7下6高3低。分母为一个试验系列的9种TS×HRT条件，每行两个处理共用一个对照。高量在全部9格都低于中量。按同温压、21%氧算，高量上限约7.0 mL CH₄/L/d，三处日均缺口却为40、70、30（负荷4.7、4.8、6.7）。三处差额都小于两组SD之和（仅作敏感性提示），不能确认真实差额显著超限。每天开盖换料、吹氮和混合还会改变气体回收。表2的比产率表头为TS而正文为VS，故仅复算体积速率。详见 **Dry digestion**。

**顺序改变剂量只能检验量级。** [Xiong 等，2026，§2.2、§3.1、Figs.1–2](https://doi.org/10.1016/j.jece.2026.125159) 每日4次，每次100 min × 0.5 mL空气/min × 0.21，除以4 L，最高量10.5 mL O₂/L/d。按约2 g VS/L/d，直接氧化容量约2.63 mL CH₄/g投入VS。6%与10% TS的最高剂量期相对早先无氧期分别低144.9、139.3，约为上限的55、53倍。即使把前两期的氧也全部算给末期进料，上限也仅约4.59。两条曲线来自同一研究，每期15 d短于28.6或47.6 d的HRT。比较的是阶段产率，缺少同时运行的无氧反事实，不能把差额写成氧引起的累计损失。10% TS下，末期酸从约1.6升至3.0 g/L，却仍低于第15天的约4.6。选错参照日会把积累写成缓解。详见 **Food waste**。

**短时下降也有物理原因。** [Sheets 等，2015，§3.2及Fig.1a、c](https://doi.org/10.1016/j.biortech.2015.01.011) 的柳枝稷固态批次在第10、20、30天各换入100 mL空气，顶空氧达5–8%，甲烷比例很快回升，70天累计甲烷未检出空气处理效应。置换和稀释即可造成短时读数下降，不能仅凭反弹认定微生物已复苏。相反，[35] 的连续麦秸与牛浆体系第一HRT未见改善，第二HRT稳态才由259升到276 mL/g VS。两例表明短窗可高估损害，也可漏掉后期增益。接种前介质预曝的[40]两批峰速率均低、仅一批终点趋近，适合作旁证。

**建议修改[41]的计量措辞。** [Piaggio 等，§2.1、pp6–7及SI A](https://doi.org/10.1021/acsestwater.3c00544) 是液相间歇通空气、膜分离出水。约55 mL O₂/d在0°C、1 atm下相当于约78.5 mg O₂/d。文中112 mg COD/d计入作者所用动力学和计量常数，不能直接称为同一电子上限。约1300 mg COD/d来自最大日产气估算，气路受阻。可保留量级对照，建议写 “Their kinetic and stoichiometric estimate of potential aerobic degradation was 112 mg COD per day.” 总气均值乘甲烷比例均值不能给出同窗累计甲烷。

## §4.3 只有离开系统的那部分才构成外排损失

[Yang 与 Deng，2020，Table 1和Fig.5](https://doi.org/10.1016/j.biortech.2020.124047) 的猪场废水试验特别适合接在[45]之后。同一空气混合组相对静置组，残酸434→351 mg/L、甲烷1.147→1.371 L/L/d；改用等流量沼气混合作参照，残酸313→351、甲烷1.288→1.371，甲烷比例却60.6%→53.8%。后一个对照把速率优势缩至6.4%。气提、溶解气和气体组成仍然不同，不能把余差完全分配给氧。两组比较只计一个系列。

[Li 等，2022，Table 1、Fig.1、SI S1–2](https://doi.org/10.1016/j.watres.2022.118850) 的侧流装置在相同负荷下，III末到IV期乙酸1.77→0.33、丙酸1.42→0.56 g/L，甲烷245.6→287.8 mL/g VS。对照提前失稳，直接曝气组又没有同体积回路。不能把阶段均值和崩溃末点配成供氧位置效应。内部循环量也不能从净出流直接扣除。

[Duarte 等，2018，实验1、Fig.2及讨论](https://doi.org/10.1021/acs.est.8b00894) 的进料槽接触空气组与还原对照在高油酸负荷下均停产；停料23天后，前者留存棕榈酸降91%，后者无可测下降。取泥后改喂乙醇才有另一次甲烷活性测定。不能把这瓶甲烷记在原先棕榈酸名下。若要判定延迟是否变成外排损失，比较恢复前各酸净出流积分 ∫Q外排 C酸 dt、罐内库存变化及恢复后的累计甲烷，扣除进料携入并核溶解甲烷。若外排确为瓶颈，减少净外排应在下游恢复后缩小同进料累计缺口；若酸留在系统内而缺口持续，则应另查持续抑制、其他终产物和生物量。

### English text for §4.1 and §4.3

The response to aeration changed with loading even when the feed mixture remained the same. Chuenchart et al. (2025) codigested food waste and sewage sludge at an 80:20 ratio on a volatile solids basis. In their loading experiment, intermittent aeration increased methane yield from 385 to 403 NmL per gram of VS at 2.25 g VS per litre per day. At a loading of 4, acetate and propionate accumulated without a significant change in methane yield. At 6, acetate accounted for most of the measured acid pool and methane yield fell from 470 to 419 NmL per gram of VS before reactor failure. These responses qualify the recovery observed in acidified grass digesters (Nguyen et al., 2019). Removing a fermentation product can accelerate an upstream reaction if that product was inhibiting it. The methane benefit then depends on how much of the additional supply the downstream community can use.

The choice of mixing control can change the interpretation of residual acids. In swine wastewater digesters, Yang and Deng (2020) measured lower VFA concentrations with air mixing than without mixing, but higher concentrations with air than with biogas supplied at the same flow rate. Volumetric methane production was highest with air in both comparisons. A reduction in residual acids therefore provides little evidence of improved retention on its own. If delayed uptake limits recovery, the amount of acid discharged before uptake resumes should help explain how much of the initial methane deficit persists.

### 证据范围及交接

两批共22篇、23个实验系列、35组比较记录，含多剂量合并展示和原证据复用。主表 **Full comparisons** 16篇、17系列、28组，保留前后比较和气混，但明示参照类型；**Other evidence** 6篇7组，包括无明确方向、气体口径、侧流或配置不同、进料或接种前暴露、产酸专用。比较键是一组共享设计的记录，非独立效应数。仅在[45]内按相同端点作方向计数，整个试集不投票。28组中有一组高空气内部比较无匹配零量。Zhu 2022a/b 是两项实验；Tsapekos 批式与连续分列；同篇多负荷、顺序期和共用对照不作独立复现。

任务书24篇中18篇已有逐组记录，另4篇为R13876和新版[40–42]。其余6篇与7项扩展候选见 **Queue** 及CSV，R07202只登记关联。原工作簿未随附件提供，24篇DOI重合核对结果见 **DOI crosswalk**，不能据此认定旧表29行已逐行验收。本次没有修改手稿、共享表、总状态或另一任务的文件。以下保留首批数值依据和§2.3过渡段。

## 第一批 · 汇报图与原始比较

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
