# 06 关键词与问句分级、语义去重

先读[01—02 清洗与排序](mechanical-cleaning.md)结果和[03 适用性](applicability-and-advertising.md)去向。04 只标记换序、词形、语法及包含差异，保留全部候选。缺核心或新增词先按 [05 核心确认与补词](core-terms.md)处理。**先按原文分级、判重，再为代表行生成投放表达。**

## 选择核心与计算属性

按 Type 分流，用 ID 追溯原始关键词和完整原问。去他牌时同步保存原文、移除品牌和处理文本。逐条按[完整核心匹配](core-terms.md#完整核心匹配)选取一个已确认、适用且覆盖限定最多的核心，重写核心、Modifiers 和等级。旧 CoreTerm、Level、Modifiers、Intent、Evidence 仅供追溯。
裸核心为 0 级。核心外每个独立语义限定加 1，Modifiers 逐项保留原文短语。核心已含的限定不重复计，未选核心的独立限定仍计。同字修饰不同对象分别判断，如 oval sunglasses for oval faces 选 oval sunglasses 后仍计脸型 1 项。按对象、语义和作用范围判断，长短问分别算。出单、热度、竞价、话题方向和单词数不决定等级。

| 判断对象 | 计数与边界 |
|---|---|
| 镜框、镜片主体 | 材质、颜色、结构和重量各自计数。`metal full frame`、`gold full frame`、`gold frame grey lenses` 各 2 项。部件名不单算。`gradient grey lens`、`14cm arm length`、`titanium metal frame` 各 1 项。 |
| 附属部件 | 鼻托或铰链的调节、材质、加固合为完整规格。`adjustable silicone nose pads`、`functional nose pads`、`reinforced metal hinges` 各 1 项。不同部件、独立颜色另计。 |
| 人群与适配 | `for women with wide faces` 在核心外计 2 项，女性已在核心内只计脸型。区分心形脸和心形框、套戴与自带度数。`fit over prescription glasses` 整体 1 项。 |
| 框型与风格 | `oval cat eye`、`90s retro`、`y2k trendy` 各 2 项。cat-eye 与 cat eye 等价。`Y2K fashionable metal sunglasses for women` 用女性后置核心计 3 级。 |
| 功能与否定 | 同句同一防护的 UV400 与 UV protection 合计 1 项，优先写 UV400。在不同表达中分别出现时各计 1 项并保留原文。non-polarized、anti-glare、non-slip 与各自空格写法等价，保留否定。 |
| 护理与配件 | `How do I clean these sunglasses?` 仅问清洁方向，0 级。`hand wash with mild soap` 是同一护理动作和介质，计 1 项，另有 storage pouch 再加 1。 |
| 场景与用途 | beach vacation、outdoor activities like hiking、a good Mother’s Day gift 各 1 项。fishing 与 golf 分计。穿搭、派对、社交、拍照和购物同样按实际用途判断。 |
| 评价与条件 | `good for hiking` 是一个用途，`good for hiking and fishing` 为两个。独立适用性或程度要求另计，`suitable + for hiking`、`small enough + for a narrow face`、`durable enough + to not break easily` 各 2 项。`suitable + for outdoor activities like hiking` 再加 shopping 为 3 项。连接词、助动词本身不计。 |

## 06去重标准：属性内部等价与核心前后位置

仅在同类型、同商品或子体、同适用范围、同核心和实际等级内逐对比较原文。核对每项属性、对象、数值、单位、范围、否定、条件和修饰关系。相似链、共同前缀、同主题、同答案和相同等级都不足以合并。无法确认等价时分别保留。用户另有词序裁定时按指定词句、商品和范围执行并留档。

- **分别保留**完整属性相对核心前后换位的表达，如 `14cm arm length sunglasses` 与 `sunglasses with 14cm arm length`。多属性同理。框片颜色对调、长词新增限定、鼻托规格少了材质或调节信息、good 换成独立评价 suitable 也分别保留。light 与 lightweight、retro 与 vintage 等普通替换不自动合并。
- **可以合并**相对核心位置不变，差异仅为属性内部无损换序（adjustable silicone 与 silicone adjustable）、等价词形、单复数、所有格、词内连字符与空格，或不影响语义的介词增减。`with` 与 `without` 有别。仅人群前可省的 for 不同且其余同序时选无 for 的原表达，单条原文照留。
- **省略部位**仅在上下文唯一确定且其他条件相同时合并，优先保留明确部位的原文。gradient 唯一指镜片时可与 gradient lenses 合并，部位有歧义或增加 smoke 等颜色则分留。
- **已确认等价核心**的裸词可并，长尾仍逐项比较。`vintage sunglasses for women` 与 `vintage sunglasses womens` 可并，`sunglasses women vintage` 另留。`sunglasses men` 与 `mens sunglasses`、`sunglasses` 与 `sun glasses` 各自独立。
- 原文判重只选一条完整原文作代表，不拼接或改写。变体、来源和合并映射存步骤备份，全部适用原问供 07 使用。点击、订单、周搜量及实际竞价各归原词，按[原词报表口径](applicability-and-advertising.md#广告搜索词报表的三种用途)统计。

## 超量等级的投放词合并

1. 原文定级并完成全局去重后，按站点、子体及 B 列实际等级统计可投关键词代表。合页按实际等级拆算，1级+ 的可投词只计一次。问句、否定词和派生页不计。**单级 > 350 条**时复核该级全部关键词，恰好 350 条不自动触发。用户点名重整时直接做指定等级。复用已合并表时从原词映射核对，避免重复拼接。
2. **每组最多两条原词，每条只用一次，合成词不再参与配对。** 同级、同核心、同投放范围内逐对核对，优先选意图最接近、场景重叠最多的两条。长串 `for …` 只用于找候选，可形成多组独立配对，落单或不合适的照留。保持属性相对核心的位置和修饰对象，不捆绑不同人群、部件、规格、肯否条件或需独立测试的用途。精准承接、否定和问句沿用原文规则。
   共用部分写一次，按自然搜索表达选词，可直接保留已涵盖双方含义的原词，或把紧密相关的词写成一个短语。只有确实并列时才用 `and`，不用删掉连词的方式堆场景。例如 `aviator sunglasses for summer with metal frame` 与 `aviator sunglasses for vacation with metal frame` 可写成 `aviator sunglasses with metal frame for summer vacations`，金属框和暑假出行共 2 项。
3. **合并后按完整新表达重新选核心、拆属性、定级和归页。** 例如两条 2 级词 `aviator sunglasses for casual outings everyday wear` 和 `aviator sunglasses for casual wear and travel` 合成 `aviator sunglasses for casual outings everyday wear and travel`，核心为 `aviator sunglasses`，属性为 `casual outings + everyday wear + travel`，移入 3 级。仅消除重复、未增加独立属性时不升档。按实际项数判断，不能固定加一级。
4. A 写最终投放词，B、C、D 分别写重算的属性数、核心和属性拆分，E 分行保留完整来源原文。移除被替代的投放行。目标页已有同一投放词时合入来源，只计一次。保存来源 ID、原词、原等级与最终词及等级的映射，不转移业绩。复核 80 字符及 10 词上限、跨页重复、否定冲突和来源覆盖，无法保全意图则分留。
5. 按最终等级更新汇总、派生页和广告交接。全表整理时，归页后新超过 350 条的等级也检查一轮，已合成的词只计数、不再合并。单独点名某级时只处理该级及其去向。核对每组最多两个代表 ID，组间无重复。记录各级合并前后数量，超过 350 条也不凑数删词。

## 生成与终检

写表前查所有等级的关键词、完整问句和合成词。女性与太阳镜隔词出现时，也按[女款核心规则](core-terms.md#完整核心匹配)复核。若 C 列仍为裸品类或 D 列仍单列女性，回查是否漏匹配。重选核心后逐项核对剩余属性，更新 B、C、D、归页和汇总，不能直接统一减一级。

1. **问句先看原长。** 清洗前按代表原问计字符（含空格和标点）及空白分隔词数，词内连字符不拆。**不超过 80 字符且不超过 10 词**时 A 列只删 `?` 和 `？`，其余词、for、标点和顺序原样保留。超过任一上限才原地缩句，保留全部属性、条件、否定、数字、单位及原词相对顺序，计级的 suitable 必须留下。
2. **普通关键词和长问 A 列**去无实质标点，分隔符换空格。保留词内连字符（破折号可规范为 `-`）、小数和必要的单位、范围符号，先辨明千位分隔及数字含义。否定缩写先展开，不能把 can't 变成 can。
3. **E 列**存完整代表原问，A 完成后另写 **F 列**自然表达投放候选。按下方[问句投放长度复核](#问句投放长度复核)处理每个等级，包括 0～1 级及 4 级以上的实际等级。
4. **写表前复核**正向投放及文案中的具体宣称，含 05 补词和提炼后新增属性。冲突退回 03 修订，同步受影响的投放、否定及描述。按[投放表规则](targeting-workbook.md)归页，保持广告词完整独立。进入描述的原问、QA 及改写再过 [08 选材](description.md)。

### 问句投放长度复核

1. **逐列实算。** 按表头定位 A「Keyword」、E「原问句」、F「自然表达投放候选」。E 保留原文和标点。F 去掉句末问号，将普通分隔逗号换成空格并合并多余空白，保留小数、数值范围和词内连字符。分别检查 A、F 写入值，按空白分词，字符数含空格与标点。任一列为空、超过 10 词或超过 80 字符都要处理，恰好达到上限可用。
2. **超限先回查同一行。** F 超限时优先用已复核、自然且信息完整的 A 回填 F，允许两列相同。A 也超限或不适合直接使用时，从 E 重新提炼，先去冗余问法和虚词，保留核心、全部计级属性、修饰对象、条件、否定、数字和单位。按上文规则分别复核 A、F，禁止按字数硬截或删属性降级。仍无法兼顾时记录原问、来源行和冲突点，[集中确认](intake-and-materials.md#集中提问规则)，暂不交接该条投放。
   例如 `Do aviator sunglasses fit a round face shape with a metal frame?` 可提炼为 `aviator sunglasses fit round face shape with metal frame`，保留圆脸和金属框两个条件。
3. **预查实际投放重复。** 同一子体内对照各级关键词和问句，忽略大小写和多余空格。F 与已有投放词相同时，若同源 A 保留了原问含义且可独立投放，可改用 A。仍相同则记录关联行，保留分级表中的来源和等级，广告交接时按[实际提交词与匹配方式](../../amazon-ads-word-sea/SKILL.md#1-从已复核的分级表取词)只建一次。精准否定仍使用完整原词，超限单列，不能拿缩写后的正向表达替代。
