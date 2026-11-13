# 388篇已核验全文的ARG／ARB专题筛查

2026-11-13，数据分析分支 `results/ad-oxygen-literature-20261006`。**已确认8篇直接测量ARG，其中1篇同时研究ARB；仅ARB而未测ARG为0篇。** 3篇常规微曝气研究具备供氧与未供氧两侧ARG测量；另2篇有空气纳米气泡水与普通水对照，可比较该处理的整体效果，但不能将气泡、水性质与分子氧的作用分开。

[下载Excel：ARG_screening_388_fulltexts.xlsx](ARG_screening_388_fulltexts.xlsx) · [388篇逐篇状态CSV](paper_screening_status_388_utf8.csv) · [8篇直接研究CSV](direct_studies_utf8.csv) · [附件缺口](attachment_gaps_utf8.csv) · [精读证据卡](evidence_cards/)

## 8篇全文精读与综合判断（2026-11-13）

[中文全文精读报告：ARG_fulltext_synthesis_zh.md](ARG_fulltext_synthesis_zh.md)包含8篇逐篇总结、横向对照、组会结论与证据边界。本次重新阅读正文及已确认归属补充材料，不重筛388篇；原筛查结果、原分类和人工判断保留。精读进一步核实了剂量与甲烷代价、总ARG与单基因相反方向、声音与供氧的区别，以及DNA功能注释不能当作表达或水平转移实测。

报告另记录R06626引物表疑点、R13671 Highlights的3.92%与正文4.1%口径、R09568缺失Annex A–C及正文另引Annex D等尚待核实事项。

## 先读哪些论文

|ID与正文|实测内容|供氧比较能回答什么|先看的图及发现|
|---|---|---|---|
|[R06626，Guo et al. 2021](../original_files/R06626/fulltext/fulltext__published__3cbb8b7c1720fcfa.pdf) · [证据卡](evidence_cards/R06626.md)|6项ARG的qPCR相对定量，另有MGE|0、5、10、50、150 mg O₂/g CODfeed/cycle均测ARG；1个SBR/剂量，qPCR重复不是独立反应器|PDF p9 Fig.7：高氧组多项ARG较低，但低剂量不普遍低于厌氧组；联读Fig.1的甲烷损失|
|[R08665，Azizi et al. 2023](../original_files/R08665/fulltext/fulltext__published__1681f2540263ce5e.pdf) · [证据卡](evidence_cards/R08665.md)|11项ARG，绝对copies/g sludge|单独微曝气与无曝气/无铁对照；2罐/条件；仅phase3测ARG|PDF p8 Fig.5：总ARG较低，但tetW、sul2、ermC等可较高。不要只看总量柱|
|[R12985，Agga & Loughrin 2026](../original_files/R12985/fulltext/fulltext__published__f42e1cfc61ed462e.pdf) · [证据卡](evidence_cards/R12985.md)|DNA宏基因组resistome检出数与read counts|MAT/CON可比；MST/SND可在相同声音背景下比较；每条件仅1罐|PDF p4–5 Figs.2–4：微曝气并未显著降低总ARG读数；仅声音单独处理p=.035。与R09236共用实验和数据，不重复计ARG研究|
|[R09568，Piaggio et al. 2023](../original_files/R09568/fulltext/fulltext__published__393322098ea47587.pdf) · [证据卡](evidence_cards/R09568.md)|ARG qPCR及SMX/TMP选择平板ARB计数|全程微曝气，变化为投药/停药和膜两侧；没有ARG/ARB的同期厌氧对照|PDF pp13–15 Figs.5–7：ARB、ARG相对丰度与膜截留的绝对浓度是不同结果|
|[R12562，Xu et al. 2026](../original_files/R12562/fulltext/fulltext__published__5e2da5c213ea560e.pdf) · [证据卡](evidence_cards/R12562.md)|DNA ARGs-OAP/SARG，ARG/16S|3个TC剂量下空气NBW/去离子水均测；可比较NBW处理，不能单独归因O₂|PDF p6 Fig.3及SI Fig.S3：总ARG下降幅度依TC而异；2 mg/L时四环素ARG反而微增0.4%|
|[R13671，Shan et al. 2026](../original_files/R13671/fulltext/fulltext__published__7c2c100619417848.pdf) · [证据卡](evidence_cards/R13671.md)|DNA ARGs-OAP/SARG，ARG/16S|37°C和25°C分别有NBW/水对照；不跨温度混比，不把NBW效应全部归于氧|PDF p6 Fig.3：正文d49总量差异仅0.1%/4.1%，且部分基因升高；Highlights 3.92%的口径未解决|
|[R13904，2026](../original_files/R13904/fulltext/fulltext__published__16094176f2327e81.pdf) · [证据卡](evidence_cards/R13904.md)|产酸后残渣DNA CARD注释|好氧自热预处理与70°C烘箱预处理，热历程/时长/氧一起改变；不是产甲烷AD内微曝气对照|PDF p10 Fig.5：5项ARG相对丰度较低；不代表所有ARG或O₂单独效应。正文误置ermC/qnrB抗性类别，卡中注明|
|[R12509，Liao et al. 2026](../original_files/R12509/fulltext/fulltext__published__8c04deeda2dde15d.pdf) · [证据卡](evidence_cards/R12509.md)|香蒲青贮DNA CARD/RGI|非AD；开封前后时间序列，没有同期继续厌氧保存组|PDF p5 Fig.1：接种和暴露时间相关的先升后降，不能用于判断微曝气AD效应|

原文题名、DOI、运行条件、基因、统计及独立重复情况均见Excel及逐篇卡。原库的分类没有重写；例如R12509仍保留原库“类别1”，本专题另标“非AD青贮参照”。

## 怎样理解本轮结果

**现有证据不支持一句话概括为“微曝气使ARG下降”。** 黑水研究显示剂量依赖，污泥研究总ARG与单基因方向不同，禽粪研究对微曝气总ARG效应未显示显著降低。空气NBW研究还受抗生素背景、温度及气泡性质影响。8篇中未确认ARG的RNA表达测量；DNA宏基因组文中的“expression”“upregulated”或TPM字样不能自动升级成转录证据。

5篇只直接测了抗生素残留或生物转化：**R13834、R13837、R13860、R13861、R13938**。即使有微曝气/厌氧处理对照，也不能把药物去除率当ARG去除率。R10191待归属的代谢组表出现“Vancomycin resistance”通路名，同时“Arg”主要为氨基酸；这既不能确认ARG测量，也没有被计入上述5篇已确认代理指标研究。

背景表还保留84篇相关背景或引用记录：51篇有ARG/ARB背景引用，33篇只涉及药物/抗菌背景，**并非84篇ARG研究**。原始研究被综述转引时不另计研究数；R09236与R12985共用PRJNA1013451，但只有后者在本文实际做resistome结果分析。

## 覆盖范围与仍待核实的部分

以合并清单中 `verified_fulltext=true` 的388个ID锁定，核对最新组学清单得到相同集合。实际扫描 **402个主文文件、153个随附登记文件、ZIP内5个可解析成员**。同ID多个版本不扩充分母；旧标SI但已知为接受稿的版本保留其原记录。所有可解析正文、Word表格、Excel工作表/单元格、CSV/TXT及图片文本均纳入；复用已有SHA绑定解析，必要时才本地解析。

46个低/异常文字层或上下文回看发现文字破碎的PDF页补做OCR（首轮34页，另补R02274全10页、R06611菌群图页、R11844表页共12页）。低输出页面另目视核查，主要为空页、章节照片、符号表或凝胶图，无新增ARG证据。可读来源中未发现证据只写“本轮未发现”，没有据关键词阴性宣称绝对不存在。

**51份附件（涉及42篇）的唯一归属仍未确认**：已扫描，但相关命中被隔离，不能据此给该论文确认实测或绝对阴性。另有1个ZIP中的SketchUp模型不可解析、2个多论文归属未决原件未作为已归属正文/SI使用，R09568引用的Annex A–C在锁定清单中无已归属原件。具体路径、SHA、问题、处置及下一步均列在[附件缺口表](attachment_gaps.json)。正文已有直接证据的论文不因某个附件待核而被删除；背景/未发现状态也同时保留附件限制。

388篇均已完成本轮可读来源扫描和命中判读；其中258篇状态为“本轮未发现”，33篇以未决附件/格式等问题标为“待核实”，其余8篇直接、5篇代理、84篇背景。**附件缺口与证据分类是两个维度**，已确认直接/代理/背景中也可能另有附件待核，不能把这些状态相加当成新的论文。

## 文件与复核入口

- [Excel](ARG_screening_388_fulltexts.xlsx)：9个工作表，含直接研究、供氧比较、关键终点、相关背景、388逐篇状态、附件缺口、口径说明、文件登记及上下文示例；原件链接为相对路径。
- [逐篇结构化结果](paper_screening_status_388.json) · [直接研究](direct_studies.json) · [31项处理/阶段比较](oxygen_comparisons.json) · [18项关键终点](outcome_evidence.json)。比较行不是31个独立实验。
- [锁定388清单](locked_388.json) · [文件扫描登记](file_scan_register.json) · [既有输入SHA清单](input_source_manifest.json)。原ID、原分类、原纳入及原组学结论一并保留。
- [实际执行检索式](patterns.json) · [全部命中与复核解释，JSONL gzip](hit_contexts.jsonl.gz) · [关键原文页/段节录](selected_source_excerpts.json)。命中日志包含假阳性，用于追溯，不作为研究数量。
- [OCR记录](ocr_results.json) · [OCR文本](parsed_gaps/) · [方法脚本](scripts/) · [检查点](checkpoints/) · [校验结果](validation.json)。

本轮没有检索或重新下载PDF，没有下载FASTQ。没有改动原始文献库、原件、人工分类、已有数据状态、main或综述分支。

## 续跑点

[progress.json](progress.json)中 `remaining_unscreened_paper_ids=[]`；388篇扫描没有遗留未处理批次。后续只需按[attachment_gaps.json](attachment_gaps.json)逐项确认附件归属/模型内容，获得R09568 Annex后补读；新增有效原件再做增量上下文核查。附件缺口未解决前，8篇是**本轮已确认的直接ARG研究数**，不宣称已排除所有未知附件藏有其他实测结果。

脚本保留本次实际本地扫描、OCR、检索扩展及经阅读后建立的判定规则；`curate.py`是本次阅读判读的结构化保存，不能代替未来新增文章的重新阅读。全量派生文本没有再复制一份入库，可由SHA绑定旧解析及脚本重建。中间文本归工作目录，最终保存命中、节录与新OCR。
