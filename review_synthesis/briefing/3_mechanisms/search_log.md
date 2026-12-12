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

第一批12篇、13个系列标签、13个比较，其中7篇已在Word，5篇两表均无。Weng、Mao、Zhou 从库内题录或摘要升级至相关正文，Wessel、Daigger 复用已核空间材料。另重释[12] Fig.2。[9]沿用稿件DOI设临时键。Felchner-Żwirełło 等 10.1007/s00253-012-4616-9 有库内摘要，暂不加，不能把潜在通量当作氧下实测。仅群落丰度、颗粒直径或反应器总产气的题录不作为空间因果依据。下一步核对供体分流及乙酸途径。
