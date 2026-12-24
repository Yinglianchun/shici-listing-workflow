# 取数与续跑

## 只读取数

- 优麦云 get_stores 核对 sellerId 和 marketplace，discover_capabilities、discover_fields 读取当前契约。query_ads 分 productAds、keywords、searchQuery 核对推广商品、实际投放及买家原词。SP 按子 ASIN 和 sellerSku 跨组合查，关闭默认曝光过滤，pageSize 100，逐 matchType 查 exact、phrase、broad。按关键词 ID 去重。精准启用核对活动、组、词三层及对应推广商品。分别查 campaignStatus、adGroupStatus 或 status 为 archived 的历史。总数波动时重查启用子集，对拟增投逐词 searchType 2、searchKeywordContentList 复核。记录暂停、归档、近似变体、其他匹配、跨子体保护和自动承接。searchQuery 默认取最近90个完整站点日（dateType CU），保留 query、keywordsText、点击、归因单、花费和活动/组 ID。有单筛选不能证明零单，待推词另查全部点击。混投不得将组内单量直接归到单个 SKU。
- Sif query_quota 取余额。market_get_asin_keyword_signals 按 country、asin、listingSearch false、time_type lately、time_value "30"、pageSize 300、pageNum 从1开始，returnFields 取 summary 和 top_keywords[].keyword、traffic_share、natural_ratio、organic_rank、search_volume（每列加同一前缀）。逐页核 summary.total_keywords_in_period、pagination.totalAvailable、hasMore、poolComplete、实际行数及重复键。自然占比大于零算覆盖，贡献显示为零也保留。缺少自然占比不得按零处理。
- market_get_keyword_competition 每个种子查 country、keyword、time_type week、time_value 周日起始日、sort_by organic_share、pageSize 3。核对 top_competitors 中 ASIN、自然份额、周，名次按返回次序。缺位和并列保留来源，不解释为搜索页坑位。
- market_get_keyword_history 按 country、granularity week、keywords 每批最多10个、start_date 去年首周周日、end_date 当期末周周六。returnFields 传 keywords[].keyword、keywords[].dates、keywords[].volumes。校对原词及日期数组和数值数组等长，按日期取两端八周，不能按数组下标猜日期。完整周不足时明确待核。市场月搜索量取反查 search_volume，单独展示。
- 依据最新单次费用预算。本次历史每批1点，反查每页3点，取数后以 _quota.remainingTotal 为准。先留出分页和补查额度。遇限流按返回频率降速，超时先核对落盘，再有限重试失败批次。遇权限问题或预算不足保留未查清单并报告。按站点、店铺、子体、抓取日期、周、页码、批次落盘，存原始页、计数及失败状态。续跑只补缺项，跨月仅复用已核实的历史周值。不要把私有业务数据存进技能。

## 脚本输入输出

在工作目录准备 JSON，运行 node <技能路径>/scripts/monthly.mjs input.json，读取标准输出 JSON。脚本仅离线计算，不访问账户。各阶段未取得的集合先传空数组，逐轮补齐重跑。传入以下字段。

- market、seller、sku、asin、asOf（已公布数据截止日期）、weekStart（完整周的周日），日期用 YYYY-MM-DD。可选 limit、top 默认100、3。remaining、reserve 为余额及预留。
- own 为 {word,share,natural} 数组，份额为0到1。ownTotal 是接口总行数，ownComplete 只在分页核完后设 true。ranked 给出待查种子。
- seeds 为 {seed,asin,rank,share} 数组。excluded 为已核实的同家族排除列表。pool 给出去重反查清单。signals 为 {word,asin,share,monthly,natural,related} 数组，totals 按 ASIN 映射总行数。incomplete 列出有缺口的子体。
- history 为 {market,word,granularity:"week",asOf,values} 数组，values 用周日起始日期映射搜索量。仅限同市场同词同周，当前四周强制本期刷新。attempted 仅含本轮已核实成功但源数据缺周的规范化词，不含失败或超时。batches 列待查词，points 按每批1点估算。核验额度后再发请求。
- coverage 为按原词汇总的 {word,relevance,orders,exact,pausedExact,archive,near,other,protect,designated,checked} 数组，relevance 用高、中、低、待核，orders 是本品历史买家原词已核实的实际成交数，其他状态为布尔。adComplete 为全局广告覆盖是否已核齐，否则逐词用 checked。指定承接同时有保护时单列说明，不作为缺失储备。
- items 为逐词结果，weeks 顺序与 dates 一致。保留缺报、零分母、来源月量冲突和 checks。输出两期公式时先要求四周 COUNT 为4，再 SUM，未齐显示待核。同比先核两期为数值，再 IFERROR(本期/去年-1,"n.a.")。精确分组用本期×2>去年×3 且去年大于零。

## 四类证据

先按店铺、站点、子体限定范围。coverage 每个规范化原词一行，包含历史原词和 SQP 中仅本品出现的词。词序、单复数不合并。缺周或无竞品不阻断其他证据。items.tags 允许多选；空数组表示未证实，逐项记录缺口。分类计算以 scripts/core.mjs 的 opportunities 为准。

- 增长型要求四周合计严格超过 1,500 且同比严格超过 50%。去年零量、缺报不算。high 仅供旧同比统计使用。
- 出单型要求 orders 为正整数且 querySource 记录本品原词来源、日期和成交证据。投放实体、近似词、其他子体与仅间接订单不可代填。
- 优势型先批量读取同窗 SQP。sqp 记录 source、window、clicks、purchases、marketClicks、marketPurchases，均为同站同原词点击与购买数。核实口径后设 comparable=true。本品购买数/点击数严格高于市场，且 headroom=true 并在 basis 写明可提升的份额、对照和理由。缺分母、跨期、仅有 Top3 倍数都不能认定。逐词深查另按短名单规则执行。
- 缺失型要求相关竞品原词有正自然流量证据（signals 中 related=true，share、natural 均为正，保留 organicAsins）。本品全量核齐后未见该词或仅付费，或有独立弱覆盖证据（weak=true 且 weakBasis 记录同窗排名或份额对照）。分页不全不能用未见推断缺失。无自然占比的竞品行待核，不能只看广告或总份额。

旧输入未提供新增证据字段时保留原始数据，补证前不推定命中。四类筛选不受广告状态影响，动作另看 action 和年度核验。
