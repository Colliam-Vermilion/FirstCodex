# 机制补检记录 · 2026-12-12 UTC

- 综述分支输入 `ac3f87183f66e22b3c15948bfa6150ec2e64796f`，只读数据 `87d719cd5ad7820928c378abd43b18fd6f849e3d`。定向核对 progress.json、claims.csv、study_links.csv、pending.csv、screening_summary_zh.md，按 DOI 对照 sources.csv、数据总表和 scientific_guide 的命题表、证据卡、空间阅读图，沿用已有编号与比较关系。未重审265条，未变更阶段验收或1C。
- 读取最新 Microaeration_AD_manuscript_revised.docx（SHA256 `8c533716751c163c0b9fbc1bbd8d5669af9b5475f5fd334302a5be24a2d14b91`），正文、表1–3及参考文献。规范化后34个DOI及顺序与任务书一致，24篇按任务书附表比对。没有修改稿件。
- 计量单位为规范化 DOI、实验系列标签、比较ID。比较是一个预先指明组别的对照问题，可含多水平或时间序列，不按每个时间点拆行。同一来源的不同底物、体外测定或分期不互作独立复现。系列标签仅用于分组，不代表已排除共享样品。表中无数字的定性结果不估读。PMC链接可由阅读深度栏的编号在 https://pmc.ncbi.nlm.nih.gov/articles/ 后定位，数值来自正文或表，图注核对不等于复测图像。

## PubMed E-utilities
ESearch 默认排序，每式至多取前35条题录（ESummary）。下列为当时命中，不是纳入数。按能否区分局部暴露、载体通量、上游抑制及恢复筛选，非系统穷尽。a–e、j、m 为空间与氧，f–i、k–l、n 同步探查第二批。

式 | 实际检索 | 命中
---|---|---:
a | `(anaerobic granules OR methanogenic biofilm) AND (oxygen penetration OR oxygen microprofile OR oxygen tolerance)` | 28
b | `(syntrophy OR syntrophic) AND (interspecies distance OR coaggregation OR spatial organization) AND (propionate OR butyrate OR formate)` | 9
c | `(microaeration OR micro-aerobic OR oxygen-limited OR microoxic) AND (syntrophic OR methanogenic) AND (activity OR oxidation)` | 61
d | `syntrophic AND (aggregation OR proximity OR distance) AND methanogenesis` | 25
e | `(anaerobic sludge OR methanogenic) AND (microsensor OR microelectrode) AND granules` | 10
f | `syntrophic fatty acid oxidation AND product inhibition` | 84
g | `interspecies formate transfer AND (hydrogen OR energetics)` | 69
h | `syntrophic acetate oxidation AND (isotope OR radiolabelled OR tracer)` | 66
i | `hydrogen scavenging AND methanogenesis AND (facultative OR oxygen)` | 5
j | `anoxic microniches activated sludge flocs oxygen respiration` | 0
k | `syntrophic acetate oxidation ammonia shift methyl labelled acetate` | 2
l | `methanogenic syntrophic coculture hydrogen formate mutants butyrate` | 0
m | `oxygen methanogenic granules Kato anaerobic sludge tolerance` | 0
n | `ethanol syntrophy formate methanogen inhibition acetate butyrate` | 0

## 追引及第一批去向

OpenAlex 用 works/doi 输入 Ishii 2005、Weng 2025，前向 filter=cites:作品ID，后向用 referenced_works 前80个ID作 openalex 并集，每向至多100条。实返题录（后向/前向）为 ish 36/100、dis 80/13。Ishii 的被引集同时命中 Weng 与 Mao，分别补扰动和时间依赖，不当作三种独立氧试验。用 PMC ID Converter、PMC HTML 正文/表/图注，另用 OpenAlex DOI 摘要及仓库 PDF。早期扫描版仅可解析摘要者按摘要使用。

第一批12篇、13个系列标签、13个比较，其中7篇已在Word，5篇两表均无。Weng、Mao、Zhou 从库内题录或摘要升级至相关正文，Wessel、Daigger 复用已核空间材料。另重释[12] Fig.2。[9]沿用稿件DOI设临时键。Felchner-Żwirełło 等 10.1007/s00253-012-4616-9 有库内摘要，暂不加，不能把潜在通量当作氧下实测。仅群落丰度、颗粒直径或反应器总产气的题录不作为空间因果依据。供体与途径的后续核查见下。

## 第二批 · 供体归宿与功能补偿

同日追加 PubMed 检索，题录上限与第一批相同。第二批从 `ed6dd6401fa2ad6bea7cfc2afb8f721200352e0a` 接续。

式 | 实际检索 | 命中
---|---|---:
o | `(Syntrophomonas OR "syntrophic butyrate") AND (acetate OR removal) AND (inhibition OR competition OR sulfate)` | 55
p | `(syntrophic OR syntrophy) AND formate AND (mutants OR mutant) AND methanogen` | 4
r | `(propionate OR butyrate) AND syntrophic AND (acetate scaveng* OR acetate removal OR acetate inhibition)` | 123
s | `(methanogenesis OR methanogens) AND (interspecies hydrogen transfer OR interspecies formate transfer) AND (competition OR sulfate OR fumarate)` | 41
t | `syntrophic acetate oxidation AND (ammonia OR ammonia inhibition) AND (radiolabeled OR isotope OR 14C)` | 13

- o/r 命中 Tiefensee 2026，反查其[101] Pinela 和[102] Besteman。两篇正文使“降低乙酸总会提速”这一解读失效。其[105] Ahring & Westermann 1987（10.1128/aem.53.2.429-433.1987）摘要显示另一嗜热三培养提速，未核原图，方向与[24]有条件获益相近，暂不新增正文引文。o 还命中 Cavaleiro 2020，作替代受体边界对照。s 的硫酸盐体系同时允许直接氧化与互营，未用来定量甲烷截流。
- p 命中 Day，与本地 ODS-PMID36374033 对齐。另查 Rotaru 2012（10.1128/aem.01946-12，Fig.2及Results），延胡索酸为受体的双载体功能缺失对照有助于限定交换类型，但无甲烷回收终点，不扩写DIET。g/h/k/t 与 [17] 追索同位素途径，保留 McDaniel 和 Westerholm。仅显示类群更替的研究无法判别途径；不以基因丰度替代电子通量。
- R11596、R13862及R10086核固定数据分支原件，复用 E001–005、E054 及任务二已核表项。核对了[6] Table 2 的星号与四舍五入前作者抑制值、[21] Tables 1–3 不同投氧位置、[10] P2实测与理论甲烷。[6] S4沿用既有核查。[17] 的 Fig.1 图注与 Methods 时间细节有差异，保留在2WN.a。
- PMC全文HTML及Europe PMC supplementaryFiles 互补。后者经延长超时重取，核看 Weng S2 和 SE1/2，Besteman Fig.1，Pinela S7，Tiefensee Fig.1、S1、S2表，Cavaleiro Fig.2，McDaniel Fig.2、S4–7表。McDaniel S5 在240、312、408 h的裂解份额为负，未剪裁或重新拟合。其模型文件只核工作表结构。未取到单独图面的 Day、Werner 等按正文与图注标注。早期扫描原文 [19,23,24] 仅用摘要，不据此写培养时长或精确图号。未从任何原始序列推断活性。
- 同团队关系与实验关系分列。Weng 和 Pinela 的接种物均追溯到 Singh 的中温高氨富集工作，不能当作两个独立来源的氧验证。Tiefensee 为嗜热丁酸系列。Westerholm 2011 的 SB 和 DVX 是亲缘接种，另一组渐增氨反应器复用先前运行。Minho 系列共用作者或菌株，不据此认定同次运行。[21] IV/X 是一组分期比较。[6] 1%与2%共享无氧条件。McDaniel 模型与示踪只算一篇。

### 交接计数

批次 | 去重论文 | 系列标签 | 比较行 | Word已有 | Word及24篇表均无
---|---:|---:|---:|---:|---:
第一批 | 12 | 13 | 13 | 7 | 5
第二批 | 16 | 20 | 25 | 9 | 7
合并去重 | 27 | 33 | 38 | 15 | 12

[6]跨批出现，合并只计一次。38行包括机制比较、时间序列、一个纯模型对照等，不是38次独立重复。按任务书所列24篇表匹配为0。对照 sources.csv 与命题表，17篇沿用库内ID，10篇在这两份索引未匹配而设M3临时键，其中5篇已在Word，另5篇为Besteman、Cavaleiro、Tiefensee、Westerholm和McDaniel。未匹配不表示整个仓库从未出现该文。临时键固定，跨任务请按 DOI 合并。

### 尚未解决、可改变判断的观察

优先找同一受氧体系中局部氧暴露相当、改变乙酸消费者、同时报告母酸时序和乙酸碳归宿的研究，区分呼吸截获、互营氧化与延迟。其次补同位素分型后对匹配氧扰动的恢复曲线。§4.3只保留对净外排的预测，后续入口是[33]回流与系统净出流、[34]等气量惰性气体混合及负荷对照。未执行全反应器复算，也未更改1C、手稿、阶段状态或数据分支。
