# 先汇总核心与通用词，再分级

## 内置核心词候选库

此库只提供**候选项**，并不代表所有商品都适用、更不代表已经确认成0级。开始新任务时，先从用户本轮**全部已上传CSV**的CoreTerm/Category显式字段抽取核心，保留每条出处，再与本库逐项筛选适合当前本品/子体的词，集中向用户提出“CSV已有A、B；按本品条件，建议补充C、D，是否加入本轮核心泛词？你还想自行补充哪些核心词？”；同时给出候选来源、适用依据及采用后的等级影响。已在CSV或本轮确认清单中的同一核心概念不重复列作新增建议；没有新增适用项时仍询问是否自行补充，已有明确答复则沿用。未经确认不得擅自加入正式核心词表。CSV无此字段时说明无显式字段，不把全部Keyword猜成核心。只有ASIN而暂无CSV时可先完成本品资料，收到CSV后再做核心确认。

| 内置候选词（原样保存） | 适用性提示 |
|---|---|
| `sunglasses` | 普通太阳镜通用类目候选 |
| `sun glasses` / `Sun glasses` | 太阳镜分词写法候选，保留来源原文 |
| `glasses` | 宽泛眼镜类目，核对当前商品类型及投放目的后提议 |
| `women sunglasses` | 女性太阳镜相关商品候选 |
| `womens sunglasses` | 与女性前置的`women sunglasses`同序等价 |
| `women glasses` | 女性眼镜宽泛类目候选，核对本品女性定位及投放目的 |
| `glasses for women` | 女性眼镜宽泛类目的另一种写法候选，核对本品女性定位及投放目的 |
| `sunglasses for women` / `sunglasses womens` / `sunglasses women` | 用户指定的女性后置完整核心候选 |
| `sun glassesfor women` | **按用户要求特意保留的错误拼写原文**，不要自动更正成`sun glasses for women`，只作候选，须用户明确确认是否采用 |
| `sunglasses men` | 男士或成人男女款适用的独立核心候选，核对本品/子体范围 |
| `mens sunglasses` | 男士或成人男女款适用的独立核心候选，核对本品/子体范围 |
| `polarized sunglasses` | 仅已确认偏光型号可提议 |
| `black sunglasses` | 本次商品/子体有已确认黑色外观时提议，注明黑色对应镜框、镜片或整体的采用范围 |
| `oversized sunglasses` / `oversize sunglasses` | 本品已确认采用大框/oversized定位时提议，保留两种原始写法 |
| `Aviators` | 本品已确认属于aviator飞行员款式时提议 |
| `shades` | 在太阳镜语境中作为通用类目称呼候选 |
| `oversized aviators` | 本品同时符合oversized大框定位及aviator款式时提议 |
| `night driving sunglasses` | 依商品用途、页面证据和投放策略确认 |
| `night driving glasses` | 依产品类型和适用性确认 |
| `night vision glasses` | 需核对品类、功能表述与投放策略 |

本库来源包含历史项目及用户新增词，已纳入用户提供的黑色偏光大框飞行员太阳镜案例中的核心泛词候选。后续逐项按当前本品/子体条件筛选：通用称呼按类目和定位提议，带限定的候选须符合自身全部条件。未知条件先归入集中提问，已知不符的候选不提议加入。尤其不要把`sun glassesfor women`的错误拼写偷偷改正或将其自动设为0级。

来源也包括用户从优麦云等后台导出的有销售额词。先确认商品、店铺及时间范围，再纳入候选；完整长尾出单词仅为候选线索。销售表现保留在原搜索词记录中。

## 完整核心匹配

- 对每个已确认核心逐词识别等价写法，包括名词单复数、所有格及含义相同的词形、拼写或标点变体。核对品类、人群、功能和修饰对象，确认实际含义一致后按同一核心计级。保留项目已经区分的核心顺序和边界。原词明确表达的数量、套装、否定或其他独立限定照常计级。原词和各自数据照存，是否合并投放词另按06去重规则判断。
- 女性人群的`women`、`womens`、`women's`、`women’s`为同序等价语形，`men`按另一人群判断。用户指定的女性后置完整核心为`sunglasses for women` = `sunglasses womens` = `sunglasses women`。当`sunglasses woman`表达女款太阳镜时，也匹配这个后置核心。项目确认采用这个核心时，按原词中连续出现的完整短语匹配同一个核心块。`for`和等价语形均不增加属性。女性前置的`women sunglasses`等写法按自身词序和项目确认的核心匹配。`sun glasses`和`sunglasses`各自独立。
- `sunglasses men`和`mens sunglasses`是用户确认的两个独立核心泛词。男士款或成人男女款项目确认适用并采用时，按原词中的完整短语分别匹配，每条裸核心各计0级。仅女款及其他不适用的商品或子体从候选中排除这两条。两种词序分别留档，各自保留点击、订单、周搜索量和竞价。
- `polarized sunglasses`只在本品或目标子体有已核实的偏光事实，且本项目确认其为完整核心时使用。按原词中连续出现的完整短语匹配，核心内的`polarized`计入0级核心。仅确认了`sunglasses`时，偏光作为有依据的核心外属性计1项；非偏光或偏光状态未证实时，按03处理事实冲突或待确认的偏光表达。
- 新分级和复核旧表都从原始关键词或完整原问重新匹配05确认且适用于当前子体的核心，保留原词顺序及核心边界。原CSV的CoreTerm及旧表核心、等级和Modifiers仅作追溯。匹配多个核心时选覆盖原文限定最多的一条，并列时按原文主要限定和项目统一口径选择并留依据。其余独立限定按原文计级。所选核心已包含的同一属性重复出现时只计一次，同字修饰不同对象时分别判断。投放素材是否重复统一回到[06唯一规则入口](grading.md#06去重标准属性内部等价与核心前后位置)。

| 原始表达 | 本项目确认的适用核心 | 属性数及Modifiers |
|---|---|---|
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

镜框、镜片主体的材质、颜色、框型结构等独立属性分别计数，例如`metal full frame`计2项；鼻托、铰链等附属部件的完整规格整体计1项，例如`functional nose pads`、`adjustable silicone nose pad`、`silicone nose pad`、`adjustable nose pad`各计1项，复数同样处理。信息不同的表达分别保留。已选`oval sunglasses`为核心时，`oval oval sunglasses`计0级；`oval sunglasses for oval faces`的脸型适配仍计1级。

00开始、01之前先从本轮各版本CSV核心字段抽取候选，用集中确认表单问是否补充核心泛词、历史清单和参考表。候选不自动确认为0级。05承接00已确认清单，再汇总本轮全部CSV的CoreTerm/Category、用户当前与先前明确提供的核心词清单、历史参考表核心词页，以及本品类目归纳的候选。逐项保留原文、来源文件/消息和适用商品/子体，核对本品后去重、补齐通用词、固定本次核心口径；这一步完成前不批量分级。用户说“之前发过”时先读可访问的历史文件和记录，找不到具体清单就追问，不能默默只用当前CSV。

**00主动提议核心。** 只要本任务已上传CSV，不论核心候选看起来是否足够，都先提取CSV全部版本的显式核心字段，再筛选本品适用的内置候选，并向用户说明CSV已有项与待补项、询问是否增加，不擅自采用内置词。没有上传CSV则不谎称已提取，先读本品事实，在第二块开始前补做确认。参考本品标题、类目、各版拓词的显式核心字段、历史核心清单和本品出单词。每条在聊天表单写出候选词、支持它作为共同分级基准的依据，以及一个采用前后的等级示例。比如原核心是 sunglasses 时，oval cat eye sunglasses 是2级；若用户确认 oval sunglasses 也是本项目核心，并在该词条采用它，等级为1级。出单记录提供线索，单条长尾出单不会自动变成核心。主要叫法已有覆盖时维持现状，不设最低数量。区分候选和已确认词，05只将用户确认的口径固定给06。

## 结项保留与下次复用

每次任务结束前，把05实际用于分级、经用户确认的完整核心泛词逐条写入本品过程资料工作簿的“确认表单”。确认项目可写“核心泛词”，已有依据保留本品类型、ASIN/子体及事实来源，确认结果写实际采用的核心词，所属大块记第二块。确认结果随现有四表留存，交付前检查可读，过程数据保留在“步骤备份/”。未确认候选不混入最终核心清单。

下次做眼镜时，00优先查可访问的历史本品资料表中这些已确认记录。按新商品的眼镜类型、功能、定位和子体重新核对，只把新本品符合且适合作为共同分级基准的词列为复用建议。聊天表单注明历史项目来源和新本品依据，用户确认后应用。有条件的词按条件复用，例如 polarized sunglasses 只为已确认偏光且定位相符的款式提议。无适用旧词时按新本品资料提议。

先前B0BW8JZ279_关键词分组_核心泛词与属性.xlsx的L0_核心泛词页包含：night driving sunglasses、night driving glasses、night vision glasses、polarized sunglasses、sun glasses、sunglasses、glasses。这是用户历史参考来源，不是所有商品通用的固定核心词表。另有用户后来确认的women sunglasses及拼写变体，应按当前项目的确认范围纳入。品牌、功能与子体范围有变化时重新核对，尤其不能把偏光款核心词直接当作非偏光款已有特性；搜索表达与文案功能声明分开判断。

按核心固定口径，先补常用类目表达，再补有本品依据的常见单一限定组合，最后在06统一重新分级。不要为把词塞进0级而临时增设核心。补充项注明“本品资料归纳补充”或具体历史来源，原CSV没有的出现次数、旧Level不得虚构。原问池不补造买家问句。泛词数量少可能是来源未汇总、补词遗漏、分级或导出问题，查实际删除映射后才判断是否误删。

05新增词先核对03的本品事实、子体、投放与文案范围，再与已有池按01做机械去重、按04记录比较候选，固定核心后进入06；只回查新增和受影响项，不重跑整池。补词不在05提前按等级写表。
