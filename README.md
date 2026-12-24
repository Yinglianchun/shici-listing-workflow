# 拾词

商品素材整理分为两种用法：

- **预处理独立版**：自带Python运行环境，解压后双击“启动预处理.cmd”。只做CSV导入/基础去重，可选embedding相似排序，不调用生成式LLM。结果、原始CSV、完整JSON和可复制的Skill续做提示词保存在工作区。之后由能读写文件的AI直接执行Skill。
- **旧本地完整流程（历史项目）**：双击“启动工作台.cmd”，使用硅基流动模型逐阶段处理。此包需要Python3.10+；旧项目保持原格式。

按本轮需求交付。范围不明时，开工前一次选定仅分级投放表、常规整理或全套整理。已有明确范围直接连续执行。按[五步流程](skills/listing-material-workflow/references/stages.md)核实产品属性、确定广告投放词、按词库写 Listing、逐词核对文案覆盖，全套最后交付 SP 批量广告表。原始输入和预处理接手材料保留。资料、当前子体、本次投放与文案可用性分别判断。

[新品 Listing Skill](skills/amazon-new-product-listing/SKILL.md) 统筹新品项目，按真实属性、选词、写稿、逐词核对、广告交接的顺序[逐项验收](skills/amazon-new-product-listing/references/acceptance.md)。

[Listing 素材整理 Skill](skills/listing-material-workflow/SKILL.md)负责四表整理，[词海广告创建 Skill](skills/amazon-ads-word-sea/SKILL.md)接手已复核的投放分级表，也统一处理 [SP 批量更新、ASIN 定向制表与上传回执](skills/amazon-ads-word-sea/SKILL.md#原生批量表与回执)。操作见本地工作台使用说明.md。预处理程序只做机械整理，agent不运行本地语义工作流代跑。

[广告搜索词复盘 Skill](skills/amazon-ads-review/SKILL.md)对照本品搜索词、Sif竞品流量与已有词海，判断补词、精准承接或泛词分流；[竞品筛选 Skill](skills/amazon-competitor-targeting/SKILL.md)负责商品定投ASIN筛选及竞品反查选词。新选竞品做词研究时，默认先交 10 个子 ASIN，由用户手动从 Sif 导出缺失词和反查关键词。[月度关键词机会](skills/amazon-monthly-keyword-opportunities/SKILL.md)复用已有报告，按适用性筛词并估算补查次数与费用。[广告投后优化 Skill](skills/amazon-ads-optimization/SKILL.md)负责已开广告的调价、否定、归档与核验。「词海广告整理」按所选范围交付。各任务入口见 [AGENTS.md](AGENTS.md)。
