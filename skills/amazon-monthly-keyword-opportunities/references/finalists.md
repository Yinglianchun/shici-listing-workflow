# 最终精准短名单复核

## 一年历史与实际出价

1. 仅对本轮最后拟精准、拟重测和指定承接的词逐一复核。按站点最近 365 个已完整且数据已更新的日历日取数，注明时区、起止日期及最新数据延迟。分段时日期不重叠。首轮短窗和年度证据分列。
2. 优麦云 query_ads 的 searchQuery 按子 ASIN 限定，searchKeywordsType=query，searchType=2，searchKeywordContentList 分批精确检索买家原词。不得只筛有单词。按 exact、phrase、broad、auto 分查 matchType，保留汇总对照，未匹配差额待核。对活动归档、非归档、暂停及各层级分别核实。用原词、实际投放词、活动、组、匹配、投放 ID 和日期窗去重，状态交叉查询不可加总。
3. 用 keywords 查同名精准及同名其他匹配，扩展至买家原词实际命中的所有投放词和相关近似词，包括词序、单复数、拼写变化。默认排除归档，需查 campaignStatus、adGroupStatus、status 各自 archived、paused，也要查活动和关键词同时 archived、三层同时 archived 等组合。保留 defaultFilterImpressions=false 的零点击实体。按 ID 回查，核实 productAds 的实际商品和组，自动投放在 targets 检查对应组和表达式。筛选条件可能未生效，复核返回行状态。混投或匹配不明单列。搜索词没有点击不能证明没有旧实体，历史记录未见不能证明首次投放。
4. 买家原词承接和投放实体全量分别列，不混合加总。活动及组 ID 作为文字保存。按实体填最后可查配置竞价与状态，不按名称猜价，不等同于历史每次点击时竞价。保留 clicks、cost、cpcOrderSameSku、cpcOrderOtherSku、cpcOrder、cpcSales。单列实际 CPC=花费÷点击，本款直接 CVR=本款归因单÷点击，归因 CVR=全部归因单÷点击，ACOS=花费÷归因销售额。合计用总量相除，分母为零或字段缺失留待核，归因单与本款单不得互换。少量点击的订单按实展示，不外推。
5. 已启用精准单列，暂停、旧精准含零点击、近似重复、跨款保护单列。查明归档原因和历史投入产出，原因未知时写明。未核齐的转待核，双方均未查到也仅可写“本窗口未见，投前核对”。不自动复开或更新广告。对照候选、增长或其他词和说明页，保持状态一致且不改变同比分类。
6. scripts/monthly.mjs 的 coverage 原字段保留。每个短名单行附 annual 对象，包含 from、to（YYYY-MM-DD）、queryChecked、entityChecked、statusChecked、nearChecked、attributionChecked（仅完整时为 true），以及 archivedExact、pausedExact、enabledExact、near 和 incomplete。仅有 checked 或 adComplete 不得跳过年度检查。将同词历史、近似和缺报事实分别写入这些字段，留存明细。

## 转化率对比

- 四类初筛复用同窗批量 SQP。仅为最终精准短名单逐词补查，不对整个词库逐词请求。使用同一站点、周、买家原词和市场总体范围，核 Sif market_assess_keyword_promotion 是否有明确点击口径的全市场 CVR。或查优麦云 query_business 的 searchQueryPerformance，在本品 SQP 记录中取同周全市场 purchaseTotal÷clickTotal。核字段含义，不能使用 ASIN 自身点击、购买份额或按搜索次数的转化率替代。记录来源、时间窗、缺报或 not_found。
- 绝对 CVR 缺失时，用 Sif market_get_keyword_history 的同一完整周 ABA Top3 点击份额及成交份额。逐 ASIN 相对市场 CVR 倍数=成交份额÷点击份额。合计倍数=三者成交份额之和÷点击份额之和，先用未舍入原数合计，再显示。三者必须为相同 ASIN 集合和同一市场分母，缺行或分母为零不算。0.78 倍表示相对市场水平，无法据此推算绝对市场 CVR。禁止把倍数或成交份额写成绝对转化率。
- 绝对市场 CVR、相对倍数、本款直接 CVR 与广告总归因 CVR 各列标口径及窗口。周市场数据与年度广告数据不能直接做同窗差异结论。