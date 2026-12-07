# 拾词

商品素材整理分为两种用法：

- **预处理独立版**：自带Python运行环境，解压后双击“启动预处理.cmd”。只做CSV导入/基础去重，可选embedding相似排序，不调用生成式LLM。结果、原始CSV、完整JSON和可复制的Skill续做提示词保存在工作区。之后由能读写文件的AI直接执行Skill。
- **旧本地完整流程（历史项目）**：双击“启动工作台.cmd”，使用硅基流动模型逐阶段处理。此包需要Python3.10+；旧项目保持原格式。

新项目最终四份Excel：本品资料与页面改动建议、QA与A+问答、投放分级关键词与问句、描述素材。空模板在templates。当前Skill按本品资料、投放词句、QA与A+、描述素材四块执行；每块先补材料表单，填完发“1”执行，块内连续完成。最终四表完成后清理agent生成的临时JSON，原始输入和预处理接手材料保留。资料、当前子体、本次投放与文案可用性分别判断，本次不投的词可留作有依据的文案或恢复到其他已确认子体。

[Listing 素材整理 Skill](skills/listing-material-workflow/SKILL.md)负责四表整理，[词海广告创建 Skill](skills/amazon-ads-word-sea/SKILL.md)接手已复核的投放分级表。操作见本地工作台使用说明.md。预处理程序只做机械整理，agent不运行本地语义工作流代跑。

[广告搜索词复盘 Skill](skills/amazon-ads-review/SKILL.md)对照本品搜索词、Sif竞品流量与已有词海，判断补词、精准承接或泛词分流；[竞品筛选 Skill](skills/amazon-competitor-targeting/SKILL.md)负责商品定投ASIN筛选及竞品反查选词。四类任务入口统一见 [AGENTS.md](AGENTS.md)。
