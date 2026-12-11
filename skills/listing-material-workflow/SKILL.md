---
name: listing-material-workflow
description: 整理主推款全量词海、八面马拓词及非主推款子体投放表，按本品事实去重分级；支持标题、五点、QA、A+、长描述和完整四表。
---

# Listing 素材整理

先定交付物、站点与目标子 ASIN。复用范围、周期相符的结果，仅补缺少的前置步骤；集中问仍会影响判断的事项。

## 主推款词海

「主推款词海整理」「全量整理主推款」「用这版八面马做主推款投放表」：先核对本款 00 事实、已确认核心与指定版本。把本品出单原词、可比竞品反查词和本轮拓词全量入池，保留全部合格代表，不按每档数量截断。经 01—06 筛选、分级、去重后交付本款投放表。只要投放表到此结束；要求完整四表才继续后续各块。材料与确认方式见[材料清单](references/intake-and-materials.md)。

## 非主推款子体词海

「非主推款子体投放整理」「给其他配色做词海」「按子体整理剩下的款」「每款分别补词和问句」走[非主推款子体词海](references/variant-word-sea.md)。产品有子 ASIN、文件名含“八面马”都不足以判定角色。先用已确认的主推款和本轮范围判断，仍无法区分再问。只要求清洗、分级等单项时直接用下表。

## 单项任务与完整交付

| 用户要做什么 | 先取得什么 | 执行与交付 |
|---|---|---|
| 修改标题或五点 | [00 本品事实、现文及本品自然流量词](references/product-analysis.md#本品事实与页面改稿) | 按[页面写作规则](references/five-point-copy.md)交付对应位置的原文、建议与理由 |
| 清洗 CSV、初筛、核对待确认项 | 01 读取本轮原始素材；03 筛选另需 [00 本品事实](references/product-analysis.md) | [01 机械去重](references/mechanical-cleaning.md) → 02 排相似候选 → [03 适用性](references/applicability-and-advertising.md) → [集中确认真实缺项](references/intake-and-materials.md#集中提问规则) |
| 关键词与问句分级、语义去重 | 已核验的原词、完整原问、04 比较候选和 [05 已确认核心词](references/core-terms.md) | [06 重判核心与属性、按原文去重，再生成投放表达](references/grading.md)。需要正式投放表时接[归页与交付前确认](references/targeting-workbook.md) |
| 复查一级词周搜量、整理出单词或否定词 | 周搜和低等级出单词需 06 的实际属性数；额外精准否定分别需要竞品周搜明细、本品原搜索词报表 | 按[派生页及分流](references/targeting-workbook.md#等级页与派生页)或[否定词规则](references/applicability-and-advertising.md#03-初筛与否定词判断)交付 |
| 写 QA 或 A+ | 00 已确认事实、相关完整原问及变体、已有 QA/A+ 和展示位置 | 按[07 选题、作答与覆盖核对](references/qa.md)交付。问句的广告等级不决定 QA 价值 |
| 写长描述 | 00 本品事实与现有描述、06 实际 2～4 级词句，以及已采用的 QA/A+ 问句和原问关联。已有 QA/A+ 直接核对；只做描述时按实际采用清单排重 | 按[08 选材、09 成稿](references/description.md)交付，尽量接近 20,000 字符 |
| 完整素材流程、从中途续做 | 按[材料清单](references/intake-and-materials.md)核对已有结果，从首个缺失依赖接续 | 按[四块执行顺序](references/stages.md)更新对应工作簿；四表定稿后依[批量广告表规则](references/templates.md#亚马逊批量广告表)生成第 5 份 Excel |

完整流程每块集中补齐材料，用户发“1”执行该块，块内连续完成。用户已明确指定本轮范围和执行方式时按其要求；从竞品分析衔接的同轮交付沿用[竞品入口](../amazon-competitor-targeting/SKILL.md)的约定。四表定稿后的批量广告文件随同交付，无需另发“1”。实际创建广告另按[词海广告入口](../amazon-ads-word-sea/SKILL.md)和本轮授权执行。

涉及多份初始 CSV 或大量词句时，按[并行处理与复核](references/parallel-processing.md)分派、汇总和核验。文件工具负责机械清洗和读写，语义判断由执行任务的代理完成。写表使用[交付模板](references/templates.md)。
