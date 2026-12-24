# 取数与续跑

## 名单和查询前预估

1. 先走[竞品名单与手动取数](../../amazon-competitor-targeting/SKILL.md#选满十个竞品后交接)。`handoff.candidates` 是待核图名单。将核图入选的子 ASIN 按优先顺序传入 `selectedAsins`，默认 `targetCount=10`，另有明确数量时再改。只使用指定名单时可不传种子。复制 `handoff.asinText` 给用户。未选时不生成反查池。把已排除竞品的来源和原因保存在原始记录。
2. 默认请用户手动提供同站同期的缺失词、反查原词和其他必要材料。收到后逐款校验。反查缺页看 `incomplete`，需等待缺失词表时传 `gapReportPending=true`。没有报表时不以空数组认定无词。可从完整的本品和竞品报告本地计算覆盖，保留用户缺失词表的原始判定并对账。
3. 先在本地将子体事实与品牌、框片部件、功能、人群、购买意图核对，写入 `coverage`。高、中相关词可补查。低相关或 `excluded=true` 的词保留 `basis` 排除理由。待核词仅在填写 `researchReason`（实际疑点与查证价值）后进入查询计划。未判定的词先留档。用户明确指定全量调查时才对指定范围传 `fullResearch=true`，仍复用已有数据，仍按实际相关性判定精准候选。
4. 付费前展示[成本预览](../../amazon-competitor-targeting/SKILL.md#查询前成本预览)。`estimate.history` 的 `unique / excluded / deferred / eligible` 是去重、排除、暂缓和可查词数。`reused` 为可查词中完整复用八周的词数，`partial` 为需补查词中可复用部分周值的词数，`sourceMissing` 为已查缺报数，`need` 为需补查数。各批次按当前 `batchSize`（默认 10）向上取整。`pendingWords` 只是待查清单。
5. `estimate.total` 列预计 MCP 次数、预计 Sif 点数、比同范围全量无缓存少的次数和点数。默认只估四周同比。其他阶段按当前费率和已知页数传 `otherQueries`，每项含 `name, baselineCalls, plannedCalls, pointsPerCall, reused`，分别表示名称、未筛未复用次数、实际计划次数、每次点数及复用数量。手动导出阶段计划次数写 0，未知原页数或费率留空，分项和合计的未知值写待估。禁止将手动导出的节省与同一批原词的复用重复相加。暂缓项只报本轮预计减少，不当作永久节省。尚未加入估算的阶段单列，不能把局部小计当作整轮成本。
6. 仅明确要求 MCP 补查时传 `allowMcp=true`。缺必要报告、余额未核实、总费用未知或超过可用额度时，`batches` 为空。该数组只列可交接的同比批次，`points` 只统计这些批次。脚本不发请求。执行者须先展示预估并在授权范围内核验余额，取回后按真实响应核销。

## 只读取数

先复用已核实的同周期资料，接口参数、枚举、分页上限和费用以当次工具契约及响应为准。文中参数作示例。

- 优麦云 get_stores 核对 sellerId 和 marketplace，discover_capabilities、discover_fields 读取当前契约。query_ads 分 productAds、keywords、searchQuery 核对推广商品、实际投放及买家原词。SP 按子 ASIN 和 sellerSku 跨组合查，关闭默认曝光过滤，pageSize 100，逐 matchType 查 exact、phrase、broad。按关键词 ID 去重。精准启用核对活动、组、词三层及对应推广商品。分别查 campaignStatus、adGroupStatus 或 status 为 archived 的历史。总数波动时重查启用子集，对拟增投逐词 searchType 2、searchKeywordContentList 复核。记录暂停、归档、近似变体、其他匹配、跨子体保护和自动承接。searchQuery 默认取最近90个完整站点日（dateType CU），保留 query、keywordsText、点击、归因单、花费和活动/组 ID。有单筛选不能证明零单，待推词另查全部点击。混投不得将组内单量直接归到单个 SKU。
- Sif query_quota 取余额。market_get_asin_keyword_signals 按 country、asin、listingSearch false、time_type lately、time_value "30"、pageSize 300、pageNum 从1开始，returnFields 取 summary 和 top_keywords[].keyword、traffic_share、natural_ratio、organic_rank、search_volume（每列加同一前缀）。逐页核 summary.total_keywords_in_period、pagination.totalAvailable、hasMore、poolComplete、实际行数及重复键。自然占比大于零算覆盖，贡献显示为零也保留。缺少自然占比不得按零处理。
- market_get_keyword_competition 每个种子查 country、keyword、time_type week、time_value 周日起始日、sort_by organic_share、pageSize 3。核对 top_competitors 中 ASIN、自然份额、周，名次按返回次序。缺位和并列保留来源，不解释为搜索页坑位。
- market_get_keyword_history 按 country、granularity week、keywords 每批最多10个、start_date 去年首周周日、end_date 当期末周周六。returnFields 传 keywords[].keyword、keywords[].dates、keywords[].volumes。校对原词及日期数组和数值数组等长，按日期取两端八周，不能按数组下标猜日期。完整周不足时明确待核。市场月搜索量取反查 search_volume，单独展示。
- 依据最新单次费用预算。脚本默认历史每批 1 点，费用变化时传入实际 pointsPerBatch，取数后以 _quota.remainingTotal 为准。先留出分页和补查额度。遇限流按返回频率降速，超时先核对落盘，再有限重试失败批次。遇权限问题或预算不足保留未查清单并报告。按站点、店铺、子体、抓取日期、周、页码、批次落盘，存原始页、计数及失败状态。续跑只补缺项，跨月仅复用已核实的完整周值。不要把私有业务数据存进技能。

## 脚本输入输出

在工作目录准备 JSON，运行 node <技能路径>/scripts/monthly.mjs input.json，读取标准输出 JSON。脚本仅离线计算，不访问账户。各阶段未取得的列表先传空数组，逐轮补齐重跑。传入以下字段。

- market、seller、sku、asin、asOf（已公布数据截止日期）、weekStart（完整周的周日），日期用 YYYY-MM-DD。可选 limit、top 默认100、3。remaining、reserve 为余额及预留。
- own 为 {word,share,natural} 数组，份额为0到1。ownTotal 是接口总行数，ownComplete 只在分页核完后设 true。ranked 给出待查种子。
- seeds 为 {seed,asin,rank,share} 数组。excluded 为已核实的同家族排除列表。pool 仅含 selectedAsins 核图入选名单。signals 为 {word,asin,share,monthly} 数组，totals 按 ASIN 映射总行数。incomplete 列出有缺口的子体。
- history 为 {market,word,granularity:"week",asOf,values} 数组，values 用周日起始日期映射搜索量。仅限同市场同词同周，当前四周复用同一截止日或已核实同口径完整周（verified=true）的数据。attempted 仅含本轮已核实成功但源数据缺周的规范化词，不含失败或超时。estimate.history 按 pointsPerBatch 预估。核验额度后再发请求。
- coverage 为按原词汇总的 {word,relevance,orders,exact,pausedExact,archive,near,other,protect,designated,checked} 数组，relevance 用高、中、低、待核，orders 是同一目标子体按买家原词核实的历史直接订单数，缺报不填零。advantage 仅在同窗 SQP 样本和购买份额空间复核通过后设 true，其他状态为布尔。adComplete 为全局广告覆盖是否已核齐，否则逐词用 checked。指定承接同时有保护时单列说明，不作为缺失储备。
- items 为逐词结果，weeks 顺序与 dates 一致。保留缺报、零分母、来源月量冲突和 checks。输出两期公式时先要求四周 COUNT 为4，再 SUM，未齐显示待核。同比先核两期为数值，再 IFERROR(本期/去年-1,"n.a.")。精确分组用本期×2>去年×3 且去年大于零。
- high 只标同比严格超过 50%，growthCandidate 还要求当期量严格超过 1,500 和高相关。订单与 SQP 优势单独判断。shortlist 是待复核清单。脚本只处理竞品反查集合，其他来源单列。missing 为 null 时不能判缺失。checks 与 incomplete 必须随结果检查。
