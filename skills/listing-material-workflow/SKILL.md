---
name: listing-material-workflow
description: 主推款全量词海、八面马 CSV 分级、非主推款子体投放整理、给剩余配色逐款补词和问句、做投放表。支持清洗、语义去重、标题五点、QA、A+、长描述和整套四表。
---

# Listing 素材整理

先定交付物、站点与目标子 ASIN。单项任务查下表，做词海或投放表再分商品角色。复用同范围、同周期的结果，缺什么就先按对应规则补什么。
按本轮指定和已确认的角色分流，先看要处理的款，再看引用的资料。「非主推款」按完整说法识别。「子 ASIN」「八面马」和「每款一表」都不能单独确定角色。混合任务分款走各自流程，角色不明且影响步骤时只问这款是主推款还是其他子体。

## 主推款词海

「主推款词海整理」「主推款全量拓词」「主打款重新跑一遍」「用这版八面马做主推款投放表」按[材料清单](references/intake-and-materials.md)核对本款 00 事实、已确认核心和指定版本。本品出单原词、可比竞品反查词和本轮拓词全量入池。按 [01—06](references/stages.md) 筛选、分级、判重后交付投放表，保留全部合格代表，不按档限量。

## 非主推款子体词海

「非主推款子体投放整理」「按八面马的方法做剩下的款」「沿用主推款词池给其他配色补词和问句」走[逐款整理与验收](references/variant-word-sea.md)。按本款事实复核候选，分别补关键词和问句，每款一表。仅找同色竞品或精选反查词走[竞品入口](../amazon-competitor-targeting/SKILL.md)。

## 单项任务与完整交付

单项只做到用户要求的步骤。复用已完成的前置结果，缺项先按表中链接补齐，再回到原任务。

| 用户要做什么 | 先取得什么 | 执行与交付 |
|---|---|---|
| 修改标题或五点 | [00 本品事实、现文及本品自然流量词](references/product-analysis.md#本品事实与页面改稿) | 按[页面写作规则](references/five-point-copy.md)交付对应位置的原文、建议与理由 |
| 清洗 CSV、初筛、核对待确认项 | 01 读取本轮原始素材，03 筛选另需 [00 本品事实](references/product-analysis.md) | [01 机械去重](references/mechanical-cleaning.md) → 02 排相似候选 → [03 适用性](references/applicability-and-advertising.md) → [集中确认真实缺项](references/intake-and-materials.md#集中提问规则) |
| 关键词与问句分级、语义去重 | [01—04](references/stages.md) 核验的原词、完整原问和比较候选，以及 [05 已确认核心词](references/core-terms.md) | [06 重判核心与属性、按原文去重，再生成投放表达](references/grading.md)。需要正式投放表时接[归页与交付前确认](references/targeting-workbook.md) |
| 复查一级词周搜量、整理出单词或否定词 | 周搜和低等级出单词需 06 的实际属性数；额外精准否定按来源核对竞品周搜、本品历史报表或指定原词意图 | 按[派生页及分流](references/targeting-workbook.md#等级页与派生页)或[否定词规则](references/applicability-and-advertising.md#额外精准否定)交付 |
| 写 QA 或 A+ | 00 已确认事实、相关完整原问及变体、已有 QA/A+ 和展示位置 | 按[07 选题、作答与覆盖核对](references/qa.md)交付。问句的广告等级不决定 QA 价值 |
| 写长描述 | 00 本品事实与现有描述、06 实际 2～4 级词句，以及已采用的 QA/A+ 问句和原问关联。已有 QA/A+ 直接核对；只做描述时按实际采用清单排重 | 按[08 选材、09 成稿](references/description.md)交付 |
| 完整素材流程、从中途续做 | 按[材料清单](references/intake-and-materials.md)核对已有结果，从首个缺失依赖接续 | 按[四块执行顺序](references/stages.md)更新对应工作簿；四表定稿后依[批量广告表规则](references/templates.md#亚马逊批量广告表)生成第 5 份 Excel |

完整流程每块发“1”后连续执行，四表定稿后直接生成批量广告表。用户已指定执行方式或[竞品分析同轮交付](../amazon-competitor-targeting/SKILL.md#子体竞品分析后整理投放表和长描述)时沿用该约定。实际建广告按[词海广告入口](../amazon-ads-word-sea/SKILL.md)和本轮授权执行。

涉及多份初始 CSV 或大量词句时，按[并行处理与复核](references/parallel-processing.md)分派、汇总和核验。文件工具负责机械清洗和读写，语义判断由执行任务的代理完成。写表使用[交付模板](references/templates.md)。
