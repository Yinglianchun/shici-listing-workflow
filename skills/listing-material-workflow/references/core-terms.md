# 固定核心与补词

## 跨产品已确认核心

所有眼镜产品及子体在 00 和 05 的核心清单中直接列入 `shades`、`sunnies`、`glasses`、`women glasses`、`glasses for women`，来源记「用户长期确认」。即使 CSV 未列出或换款、换配色，也不逐款重问。下文的候选筛选和补充确认只针对其他核心。

03 仍按完整原意核对商品、子体和人群。裸词 `glasses` 表示宽泛眼镜类目，不推定处方、阅读、偏光等需求。06 按[完整核心匹配](#完整核心匹配)计算等级。适用的裸核心为 0 级，核心内的女性限定不重复计数。保留前后词序，按完整单词匹配，不能从 `sunglasses` 中截取 `glasses`。

## 00 收集与确认

1. 有 CSV 时先从本轮[选定的全部版本](intake-and-materials.md)逐份提取 CoreTerm/Category，保留原文、文件或消息和适用子体。无显式字段时说明情况，不把全部 Keyword 当核心。只有 ASIN 可先做 00，第二块开始前补确认。
2. 对照本品标题、类目、用户本轮及此前清单、内置库、历史确认表和参考表。用户提到过的清单先查可访问记录，找不到再问。出单或销售额大于 0 的原词仅作线索，核对店铺、商品和周期，业绩归原词。
3. 按本款类型、功能、定位和子体筛选。带限定的候选须满足全部条件，未知集中问。列出 CSV 已有项与建议新增项，逐条写明来源、适用依据和采用前后等级示例。如 `oval cat eye sunglasses` 仅用 sunglasses 时 2 级，采用 oval sunglasses 后 1 级。
4. 集中问是否纳入建议、是否自行补充。已有概念不重复提议，无新增项仍问是否补充，已明确答复直接沿用。不设数量下限，只有用户确认的核心可用于分级。

## 内置核心词候选库

| 内置候选词（原样保存） | 适用性提示 |
|---|---|
| `sunglasses` | 普通太阳镜通用类目候选 |
| `sun glasses` / `Sun glasses` | 太阳镜分词写法候选，保留来源原文 |
| `women sunglasses` | 女性太阳镜相关商品候选 |
| `womens sunglasses` | 与女性前置的`women sunglasses`同序等价 |
| `sunglasses for women` / `sunglasses womens` / `sunglasses women` | 用户指定的女性后置完整核心候选 |
| `sun glassesfor women` | **按用户要求特意保留的错误拼写原文**，不要自动更正成`sun glasses for women`，只作候选，须用户明确确认是否采用 |
| `sunglasses men` | 男士或成人男女款适用的独立核心候选，核对本品/子体范围 |
| `mens sunglasses` | 男士或成人男女款适用的独立核心候选，核对本品/子体范围 |
| `polarized sunglasses` | 仅已确认偏光型号可提议 |
| `black sunglasses` | 本次商品/子体有已确认黑色外观时提议，注明黑色对应镜框、镜片或整体的采用范围 |
| `oversized sunglasses` / `oversize sunglasses` | 本品已确认采用大框/oversized定位时提议，保留两种原始写法 |
| `Aviators` | 本品已确认属于aviator飞行员款式时提议 |
| `oversized aviators` | 本品同时符合oversized大框定位及aviator款式时提议 |
| `night driving sunglasses` | 依商品用途、页面证据和投放策略确认 |
| `night driving glasses` | 依产品类型和适用性确认 |
| `night vision glasses` | 需核对品类、功能表述与投放策略 |

## 05 固定口径与补词

汇总 00 以来的新增来源并确认变化。先补适用的常用类目称呼、同义表达和已确认核心短语，再补有本品依据的常见单一限定组合。标记「本品资料归纳补充」及依据或具体历史来源，缺旧 Level、CSV 次数时留空。保留来源已有变体，不主动排列词形凑数。[子体拟写](variant-word-sea.md)另标意图与来源，不混入买家原问或赋予业绩。
新增词逐项补做 [03 事实与用途](applicability-and-advertising.md)、[01 格式去重](mechanical-cleaning.md)和 04 候选比较，只查新增和受影响项。固定核心后再进 06 定级写表，不临时扩核心降级。0～1 级很少时先查来源、补词、分级与导出，再看删除映射。

## 完整核心匹配

- 对每个已确认核心逐词识别等价写法，包括名词单复数、所有格及含义相同的词形、拼写或标点变体。核对品类、人群、功能和修饰对象，确认实际含义一致后按同一核心计级。保留项目已经区分的核心顺序和边界。原词明确表达的数量、套装、否定或其他独立限定照常计级。原词和各自数据照存，是否合并投放词另按06去重规则判断。
- 女性人群的`women`、`womens`、`women's`、`women’s`为同序等价语形，`men`按另一人群判断。用户指定的女性后置完整核心为`sunglasses for women` = `sunglasses womens` = `sunglasses women`。当`sunglasses woman`表达女款太阳镜时，也匹配这个后置核心。项目确认采用这个核心时，按原词中连续出现的完整短语匹配同一个核心块。`for`和等价语形均不增加属性。女性前置的`women sunglasses`等写法按自身词序和项目确认的核心匹配。`sun glasses`和`sunglasses`各自独立。
- `sunglasses men`和`mens sunglasses`是用户确认的两个独立核心泛词。男士款或成人男女款项目确认适用并采用时，按原词中的完整短语分别匹配，每条裸核心各计0级。仅女款及其他不适用的商品或子体从候选中排除这两条。两种词序分别留档，各自保留点击、订单、周搜索量和竞价。
- `polarized sunglasses`只在本品或目标子体有已核实的偏光事实，且本项目确认其为完整核心时使用。按原词中连续出现的完整短语匹配，核心内的`polarized`计入0级核心。仅确认了`sunglasses`时，偏光作为有依据的核心外属性计1项；非偏光或偏光状态未证实时，按03处理事实冲突或待确认的偏光表达。
- 新分级和复核旧表都从原始关键词或完整原问重新匹配05确认且适用于当前子体的核心，保留原词顺序及核心边界。原CSV的CoreTerm及旧表核心、等级和Modifiers仅作追溯。匹配多个核心时选覆盖原文限定最多的一条，并列时按原文主要限定和项目统一口径选择并留依据。其余独立限定按原文计级。所选核心已包含的同一属性重复出现时只计一次，同字修饰不同对象时分别判断。投放素材是否重复统一回到[06唯一规则入口](grading.md#06去重标准属性内部等价与核心前后位置)。

| 原始表达 | 本项目确认的适用核心 | 属性数及Modifiers |
|---|---|---|
| `sunnies` | `sunnies` | 0，留空 |
| `women glasses` | `women glasses` | 0，留空 |
| `vintage glasses for women` | `glasses for women` | 1，`vintage` |
| `sunglasses for women` / `sunglasses womens` / `sunglasses women` | 女性后置完整核心 | 0，留空 |
| `black sunglasses woman` | 女性后置完整核心 `sunglasses women` | 1，`black` |
| `vintage sunglasses for women` | 女性后置完整核心 | 1，`vintage` |
| `vintage sunglasses for women` | 仅`sunglasses` | 2，`vintage + for women` |
| `sunglasses men` | 男士或成人男女款项目采用`sunglasses men` | 0，留空 |
| `mens sunglasses` | 男士或成人男女款项目采用`mens sunglasses` | 0，留空 |
| `vintage mens sunglasses` | 男士或成人男女款项目采用`mens sunglasses` | 1，`vintage` |
| `vintage polarized sunglasses` | 已确认偏光且采用`polarized sunglasses` | 1，`vintage` |
| `vintage polarized sunglasses` | 已确认偏光但仅采用`sunglasses` | 2，`vintage + polarized` |
| `sunglasses polarized` | 已确认偏光，项目仅确认`polarized sunglasses`和`sunglasses` | 1，`polarized`，实际命中`sunglasses` |

例如项目确认了`oval sunglasses`和女性后置完整核心，`oval sunglasses for women`只选一个核心，剩下的`for women`或`oval`计1项。以`sunglasses`为核心时，`for women with wide faces`包含女性身份与脸型适配两项；女性已由所选核心覆盖时只计其余脸型限定。以`slim sunglasses`为核心，`slim sunglasses for narrow face`仅计脸型1项。

## 结项保留与下次复用

05 实际采用的完整核心逐条写入本品过程资料“确认表单”，记第二块、核心泛词、本品类型、ASIN／子体、事实来源及确认结果。交付前核对可读性。下次 00 直接沿用跨产品已确认核心。其他项目专用核心标明历史来源与新款依据，经确认后复用。
历史参考 `B0BW8JZ279_关键词分组_核心泛词与属性.xlsx` 的 `L0_核心泛词` 含 night driving sunglasses、night driving glasses、night vision glasses、polarized sunglasses、sun glasses、sunglasses、glasses。后续确认的 women sunglasses 及变体也按项目范围采用。
