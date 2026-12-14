# 交付模板

用目标子体与日期命名，在“最终输出/”填写对应 Excel。工作表、栏目和样式沿用模板。重复执行时更新对应区域，保留人工修改。

| 交付物 | 模板与填写依据 |
|---|---|
| 页面改动建议 | [建议表模板](../assets/本品资料与页面改动建议空模板.xlsx)。按现文和本品事实逐项写建议及理由，缺失原文留空。 |
| 投放分级关键词与问句 | [投放表模板](../assets/投放分级关键词与问句空模板.xlsx)。按[分级归页、否定与派生数据](targeting-workbook.md)填入该子体的结果。 |
| QA 与 A+ | [问答模板](../assets/QA与A+问答空模板.xlsx)。附实际采用的原问、变体、回答依据和译文。 |
| 描述素材 | [描述模板](../assets/描述素材空模板.xlsx)。按[长描述规则](description.md)核对正文与采用明细，保留分类、未采用原问及对应来源。 |

完整商品事实、差异、已确认核心、投放策略和共用场景写在“步骤备份/00_本品资料/本品过程资料.xlsx”，使用[过程资料模板](../assets/00_本品过程资料空模板.xlsx)。过程 ID、逐行映射和排除明细写入步骤备份。正式成果文件名沿用 ASIN_YYYY-MM-DD_交付物.xlsx。

## 亚马逊批量广告表


全套整理的四份素材表定稿后直接生成。单独要求批量广告表时复用已定稿的投放表。以已复核的投放表和确认参数组织 JSON，放在「步骤备份/」，然后执行：

```powershell
python "<Skill目录>/scripts/build_amazon_bulksheet.py" --plan "<步骤备份>/sp-plan.json" --output "<最终输出>/ASIN_YYYY-MM-DD_亚马逊SP批量广告.xlsx"
```

脚本使用 Python 3.10+ 和 openpyxl 3.1+，由 agent 在本地运行。默认使用随 Skill 保存的[官方卖家模板](../assets/Amazon_AdvertisingBulksheetTemplate-seller.xlsx)。如项目已有较新且字段兼容的官方英文模板，用 `--template` 指定。每份 XLSX 限一个广告账户与站点，同范围可含多个组合。保留官方表头、工作表和 Config。

- 读取[词海规则](../../amazon-ads-word-sea/SKILL.md#1-从已复核的分级表取词)，核对账户、站点、SKU 对应子 ASIN、组合 ID、等级范围、词句和竞价预算。按确认的一词一活动结构准备每条关键词或问句。以下字段示例仅演示格式，所有业务值按项目填写。材料齐全时直接运行；缺少上线所需参数时只集中补问缺项。
- 精准否定取两张 0～1 级页和「额外精准否定」中应投到对应组的完整原词，遵照跳过否定、自有品牌、保留测试项及已确认的分流范围，覆盖适用的广泛关键词组和问句组。词组否定取[已确认适用的词组](applicability-and-advertising.md#词组否定)。广告组和活动层级的词组否定均不得单独填 `round` 或 `lens`。生成 JSON 时检查近义及相关搜索意图的误伤，程序额外检查同字面精准冲突及连续词组冲突。
- 每个活动必须明确填 `negative_exact` 和 `negative_phrase` 两个广告组级数组，复核后确实为空则填 `[]`。明确指定活动级时可另填 `campaign_negative_exact`、`campaign_negative_phrase`。不互换匹配类型。活动级不填广告组 ID。精准否定最多 10 词、词组否定最多 4 词，两者最多 80 字符。超限、冲突、重复和工作簿校验失败会拦截输出，保留完整原词并核对处理。
- CLI 在发布文件前重新读取 XLSX，逐活动／广告组核对精准与词组否定的层级、匹配类型、实际文本及行数，同时对照全部生成行。依据脚本输出报告活动数、组数、两种否定行数。需要修改时更新计划并重跑。账号上传或创建按另行授权执行。

```json
{
  "account": "VIVIENFANG",
  "marketplace": "CA",
  "campaigns": [{
    "name": "Example SP 2",
    "ad_group_name": "Example group",
    "portfolio_id": "1234567890",
    "sku": "EXAMPLE-SKU",
    "keyword": "oversized aviator sunglasses",
    "match_type": "broad",
    "start_date": "2027-01-01",
    "daily_budget": 5,
    "bid": 0.50,
    "bidding_strategy": "Dynamic bids - up and down",
    "negative_exact": ["reading glasses"],
    "negative_phrase": ["blue light"]
  }]
}
```

可选字段为 `end_date`、`state`（`enabled` 或 `paused`，默认启用）、`ad_group_default_bid`（默认用 `bid`）及 `placement_adjustments`（按模板广告位值到百分比的映射，如 `{"placementTop": 10}`）。数值按所选站点币种及已确认参数填写。需要当前脚本未覆盖的模板字段时，生成前核对并补上对应支持。
