# 机械清洗与候选排序

用 Python 标准库运行随 Skill 附带的 `scripts/clean_materials.py.txt`。Excel 先转 CSV 或 JSON 行对象数组，保留文件名、原行号、原文和来源字段。普通模式用 `Keyword`、`Type` 或 `kind`（keyword、question、unknown），跨页带 `sheet`，跨站带 `Marketplace`。核心、报表模式用各自字段。

## 00 提取与 01 入池

```sh
python scripts/clean_materials.py.txt --mode core-terms --input 各版本素材.json --output "步骤备份/00_本品资料/核心候选.json"
python scripts/clean_materials.py.txt --mode sales-terms --input 年度搜索词.csv --output "步骤备份/01_基础去重/年度出单词.json"
python scripts/clean_materials.py.txt --mode dedup --input 输入.csv --output "步骤备份/01_基础去重/基础清洗.json"
```

- `core-terms` 逐版原样提取 CoreTerm/Category，无需 Keyword。按[核心词候选与确认](core-terms.md)预填表单。
- `sales-terms` 从[完整报表](applicability-and-advertising.md#广告搜索词报表的三种用途)派生出单子集。默认读「用户搜索词」「订单数」，异名用 `--term-column`、`--orders-column` 映射。用户确认的导出表头后首行为总计，脚本默认跳过。已去总计或首行为真实数据时加 `--keep-first-row`。
- 另去汇总行、空查询、零单及整格商品 ASIN（B 开头、10 位字母数字且含数字，忽略大小写）。短语中含 ASIN 或普通 B 开头单词保留。只取订单明确大于 0 的行，缺失或不明集中核对。每份报告独立执行，格式重复合计订单后降序排列。`terms` 为两列结果，`records` 按 keyword 入池。
- 只有销售额的另一类报表按真实字段取销售额大于 0 的行，不调用 `sales-terms`。核对搜索词或关键词、商品范围、店铺、时间、金额及币种，在依据或备注保留来源、金额和期间。销售额与订单分别记录。
- `dedup` 在同页、同站、同类型内只合并大小写、空格、全半角及无实质尾标点规范化后完全相同的原文。保留词序、单复数、所有格、women/womens、for women 等变体及各自业绩。`records` 中 `row` 为代表行，`originals` 和 `source_rows` 追溯原文与行号。

## 02 排序、03 去品牌与 06 格式化

02 读取 01 的 records，按字面重合或实际计算的 embedding 排近候选，脚本只做字面处理。同序整词连续包含记入 `containment_candidates`，short_id/long_id 对应 original_order，保留双方文本和 pending_applicability 状态。sun 与 sunglasses、men 与 women 不构成整词包含。保存临时 JSON，03 核事实后由 04 比较，排序、包含链和相似度都不删行。

```sh
python scripts/clean_materials.py.txt --mode strip-brands --brands brands.json --input 输入.csv --output "步骤备份/03_本品适用性/去品牌待筛.json"
python scripts/clean_materials.py.txt --mode ad-a --input 广告A列及原文.json --output "步骤备份/06_提炼复核分级/广告A列清理.json"
```

- `strip-brands` 在 03 筛选前按字符串数组移除已确认他牌，排除名单不含自家品牌。保留原文及移除记录，按[03 适用性](applicability-and-advertising.md)复核剩余表达。
- `ad-a` 只格式化[06 原文判重](grading.md#06去重标准属性内部等价与核心前后位置)后的 Keyword，保留其他字段，清理结果相同也逐行保留。长问由代理先提炼并另存 OriginalQuestion。未提炼超限问句与含义不明的数字逗号进入 pending。英文千位分隔转为原数值，普通分隔逗号换空格，否定缩写先展开再去撇号。
- pending 先回查原文，仍缺依据时[集中确认](intake-and-materials.md#集中提问规则)。结果和映射存步骤备份，按当前块接续。

## 脚本拿不到时

在项目临时目录用 Python 标准库 `csv.DictReader`（UTF-8 BOM）或 `json` 实现所需模式，保留原文件、代表行、全部来源及比较候选。无代码环境用文件或表格工具按同一规则处理，记录实际完成步骤。先试几行，确认格式重复合并，01 分别保留 sunglasses for women、sunglasses womens、sunglasses women，属性跨核心换位或框片颜色对调也分别保留。
