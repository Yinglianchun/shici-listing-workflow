# 关键词与问句分级、语义去重

## 从比较候选到分级

02 可以按文字重合或实际计算的 embedding 排序。02可按文本重合度排序，把高度重合的换序、单复数候选排在一起。相似组只供比较，文本重合度不决定合并。不得沿A像B、B像C间接删掉A或C。

06以原始关键词和完整原问判重，先核对它们的完整核心、限定和修饰关系，再生成投放表达。用Type分流，用ID关联来源，旧Level、Modifiers、Intent或Evidence仅供回查。去他牌时同时保存原文、移除的品牌和处理后的文本。

01仅按大小写、全半角、空格及末尾无实质标点进行基础规范化，合并**规范化后完全相同**的原句，保留词序。单复数、women/womens/所有格、for women等词汇或语法变体在01**不提前合并**，即使写在带限定的长尾词中也是如此；整词、同序、连续包含只记候选。women和men是不同人群。脚本用法见[机械清洗](mechanical-cleaning.md)。

女性人群语形及指定等价核心按[完整核心匹配](core-terms.md#完整核心匹配)核对，投放判重统一按06执行。

03筛选本品适用性。04按词序、单复数、语法变体和包含关系组织比较候选，**只记录差异，不执行合并**；06再按本页去重规则核验。原问和原关键词不受比较分组影响。

例如 `red frame blue lenses sunglasses` 与 `blue frame red lenses sunglasses` 的颜色修饰对象不同，必须分别保留。

除AI拓词CSV外，也纳入用户从优麦云等后台导出的有销售额词，作为真实业务数据来源。按导出表原字段识别搜索词/关键词、销售额、订单、币种、统计时间和适用ASIN/子体，列名不明先集中确认；保留销售额大于0的行，不把空白或不明数值猜成0。区分本品实际销售与店铺/竞品统计，不把其他商品销量当本品事实；没有该表时跳过这项可选输入，不中断流程。有销售额不代表该词自动适用于当前子体，也不代表它是0级核心；仍先确认完整核心概念，再按核心之外的独立语义限定分级。与AI拓词跨来源合并时保留销售证据，不因AI词重复把销售证据丢掉；不同时间窗或不同ASIN的数据不直接累加。出单证据写入现有素材四表；在现有Evidence/依据或备注中用可读文字注明来源、销售额及时间范围，只有原表实际提供的数据才填写。本品出单词与其他词沿用相同分级和投放规则。订单仅记作原搜索词的业务依据，不自动改等级或触发正向例外。

05先汇总各CSV、用户此前和当前提供的清单、参考表及本品归纳候选，参见[核心词来源](core-terms.md)。先补齐适用于本品的通用词并固定核心口径，06再分类分级，不能先分级再补词，也不能只收录CSV恰好出现的裸词。先从本品类目、用户确认核心词和已有词池归纳常用类目称呼、同义类目表达、已确认的核心短语，再补充本品有依据的常见单一限定组合。补词阶段保留来源并核对本品；进入06后按固定核心口径计算等级：裸核心0级，增加一个独立限定为1级；不是所有新增词都算0级，也不能临时扩核心来压低等级。比如核心为sunglasses时，gold frame sunglasses是1级；若women sunglasses已确认为独立核心，它本身为0级。眼镜示例不写死成其他商品的通用清单。

05新增词先逐项补做03的事实、子体、广告及文案判断，再按01规则处理完全重复，按04规则记录候选和来源后进入06；只回查新增和受影响项，不重跑全池。不能因出单或本品归纳就跳过核对。05不提前按级别写表，06重新分级后写入对应等级页；来源/Evidence注明“本品资料归纳补充”及本品依据，旧Level留空，原CSV出现次数不能虚构。保留原问的实际来源。按[非主推子体的买家意图拓展](variant-word-sea.md)拟写的买家意图另标来源，不能冒充买家原问、订单或搜索量，不按属性全排列凑数。05补词时不为凑数量主动生成women/womens/所有格等无新增意义的变体；**但原素材中已经存在的不同写法不得在05提前去重**，必须留至06按属性内部严格语义等价、核心前后位置及修饰关系逐项核验，词序不同不能机械认定相同或不同。宽泛类目表达只表示需求宽，不等于本品不具备；0/1级默认列精准否定候选，出单词照此执行；自家品牌词按[正向归页](targeting-workbook.md)保留。精准否定候选不得直接扩为宽泛或词组否定。0/1级很少时先查是否漏补核心/通用词、是否错分或导出遗漏，再看具体删除映射，不因数量少就判断去重过度，也不设最低数量强行补满。

**投放表Keyword（A列）标点规则**：普通关键词及已提炼的长问投放表达删除无实质意义的标点符号，标点作为分隔时用空格代替，不能把单词粘在一起；**连接词的连字符`-`必须保留**，如`non-polarized`、`cat-eye`、`anti-glare`。破折号类连字符可规范为`-`但不得删除连接关系；数字小数点、合法千位分隔、单位/范围的必要符号须先按原意识别，不得清理后改变参数或否定意义。否定缩写先展开再删除撇号，不能把can't变成can。问句的分流、执行顺序及短问例外统一见「06去重与问句输出顺序（唯一规则入口）」。

## 选择核心与计算属性

**06逐条重判核心。** 用原始关键词或完整原问匹配05确认且适用于当前子体的全部核心，逐词识别含义一致的单复数、所有格及其他词形变体。选一个实际匹配、覆盖语义限定最多的完整核心，再重写核心词、Modifiers和等级。原CSV的CoreTerm及旧表核心、等级和Modifiers仅作追溯。具体规则见[完整核心匹配](core-terms.md#完整核心匹配)。

核心泛词为0级，核心之外每个独立语义限定加1。核心已覆盖的人群或其他属性只计在核心内。

**复合属性通用判定**：属性计数以独立语义限定为单位，不以单词数量、词性或修饰词数量为依据。按描述对象区分分级层次：镜框、镜片主体的材质、颜色、框型结构等独立属性分别计数；鼻托、铰链等附属部件的完整规格整体计1项，即使同时包含该附属部件的调节、材质、加固等修饰，也不按内部修饰词拆项。颜色仍作为独立属性计数，不并入部件规格。例如gold full frame中gold与full frame分别计1项，合计2项。不同部件规格或部件规格之外的独立限定仍分别计数。其他复合表达按完整语义判断，多个词共同构成一个完整属性时整体计1项。必须结合完整表达、修饰对象及上下文判断，不能仅看词汇表面形式。例：`gradient grey lens`的渐变灰色整体为1项、`14cm arm length`为1项、`beach vacation`为1项；`adjustable silicone nose pad`、`silicone nose pad`、`adjustable nose pad`各为一种附属部件规格，均计1项，复数写法同样处理；`reinforced metal hinges`作为完整加固金属铰链规格也计1项；`gold frame grey lenses`分别描述框色和片色，计2项。同一护理动作及其操作方式/所用介质也按一个完整属性计数：`hand wash with mild soap`（原词句也可能写作`hand wash mild soap care`）表达的是使用温和肥皂手洗的同一清洁护理方式，整体计1项，不把`hand wash`与`mild soap`拆成两项；若同时出现`provided pouch`或`storage pouch`，该配件属于另一对象，另计1项。例子仅用于说明判断方法，不作固定词库或一律套用的分类。`functional nose pads`为1项；女性身份与脸型适配是不同限定，均在核心外时分别计数，不合并成一个具体人群。例如以`sunglasses`为核心时，`small face women`、`narrow face women`、`for women with wide faces`均计2项；`lightweight sunglasses for women`若核心为`sunglasses`则`lightweight`与`for women`独立计2项，若本项目确认并选用女性后置完整核心则仅`lightweight`计1项。保留每项原文短语在Modifiers中，不凭形容词或单词数量机械加级。其他未被选中核心所含、而所选核心尚未覆盖的独立限定仍计入属性等级，不将两个核心拼成零级；所选核心已包含的同一属性在句中重复出现时不再加级；同字修饰不同对象时仍分别判断。方向只用于归类和选题。同一方向可有多个独立限定，必须在Modifiers分别列出再计数；附属部件的完整规格按上述规则整体计数；其余限定只合并明确同义或父子重复的表述。风格词按原文中不同的限定分别计数，即使风格相近也不合并。90s retro写成90s + retro，y2k trendy写成y2k + trendy，各计2项。例如选用已确认的女性后置完整核心时，Y2K fashionable metal sunglasses for women 的限定是 Y2K + fashionable + metal，算3级；若核心只有sunglasses，for women也计入，算4级。不能把Y2K与fashionable仅因都属风格方向就算一项。核心已含driving时不再重复计算；14cm arm length、fit over prescription glasses、beach vacation各是一项；beach vacation是一个完整场景，不能按beach和vacation拆成两项；fishing和golf分别计数。UV400和UV protection分别在不同表达中出现时，各自计1项并保留原文；只有在同一表达中描述同一防护限定时才合计1项，Modifiers优先写原文中更具体的UV400。人群信息是否计级按本行实际选中的已确认核心判断：女性与脸型适配在核心外时分列Modifiers并分别计数；核心已含women时不重复计算女性，只计剩余脸型。例如选用女性后置完整核心时，`sunglasses for women with small faces`只计脸型1项；以`slim sunglasses`为核心时，`slim sunglasses for narrow face`只计核心外的脸型1项。

**主体与附属部件对照例**：以`sunglasses`为核心，`metal full frame sunglasses`的Modifiers为`metal + full frame`，计2项；`sunglasses with adjustable silicone nose pads`的Modifiers为`with adjustable silicone nose pads`，计1项。判断依据是主体属性与附属部件规格的分级层次，不是英文词组的长短。

同一属性类别里的不同限定可以分别计数。以 `sunglasses` 为核心，`oval cat eye sunglasses` 中 `oval`（椭圆）和 `cat eye`（猫眼）各计1，结果为2级。`cat eye` 是一个完整限定，和 `cat-eye` 属于同一写法。如果项目已将 `cat eye sunglasses` 确认为核心，就只计核心之外的 `oval`。适用性仍按本品事实另行判断。

先确认本次核心词口径，不能为降低等级临时把修饰词并入核心。以已确认的women’s sunglasses为核心时：women’s sunglasses为0级；full frame women’s sunglasses为1级（全框结构）；gold frame women’s sunglasses为1级（金色镜框）；gold full frame women’s sunglasses为2级（金色镜框＋全框结构）。women已在核心中，不重复计数，frame作为部件名也不额外计数。这不等于所有核心之外的性别词一律不计数。直引号/弯引号写法不应改变同一核心的等级。

核心匹配保留原词顺序和各短语边界，等价词形按同一核心计级。每条只采用一个已确认核心。原词和投放去重沿用各自规则。

How do I clean these sunglasses?没有额外商品限定，为0级；清洁是提问方向，不额外加级。属性数不是搜索量或竞价等级，不照搬旧Level或Modifiers分块。先给长短问各自分级，短问不得继承长问的等级。属于不同等级时仍分别保留，例如核心为sunglasses时，oval sunglasses 在「0～1级-关键词」Sheet（属性数1），lightweight oval sunglasses 在「2级-关键词」Sheet（属性数2）。后者完整包含前者的词序，两条仍各自保留。

non-polarized/non polarized、anti-glare/anti glare、non-slip/non slip分别识别为同一完整属性，保留否定；titanium metal frame的同一材质父子项只计一次，描述整副眼镜重量的轻量与金属镜框规格分别计数；鼻托、铰链等附属部件的完整规格仍按前述规则整体计1项。区分镜框形状与适配脸型、框色与镜片色、自带度数与套戴兼容性；heart-shaped face不是心形镜框，prescription不能触词即删。

**按完整语义划分属性。** 从完整原词或原问选定核心后，判断每个修饰语的作用范围。形容词、程度词或评价语与其对象共同表达一个用途或购买意图时，Modifiers 保留完整短语，整体计 1 项。修饰语本身表达可独立判断的适配感受、性能或程度要求时，该限定与其适用对象、场景或结果分别计数。以同一核心 `sunglasses` 为例，`good for hiking` 表达徒步这一用途，Modifiers 写 `good for hiking`，计 1 项；`suitable for hiking` 还询问是否适合，写 `suitable + for hiking`，计 2 项。`a good Mother’s Day gift` 表达一个母亲节送礼意图，完整计 1 项。并列的独立用途分别计数，如 `good for hiking and fishing` 计 2 项。`suitable`本身按1项适用性评价计数，与`small enough`、`durable enough`类似；其完整适配对象、使用场景或结果条件另计。例如`suitable + for a narrow face`、`small enough + for a narrow face`、`durable enough + to not break easily`均为2项。`outdoor activities like hiking`整体是1个完整场景，不能拆成outdoor activities和hiking重复计数；另加shopping等独立活动才增加1项。因此`suitable + for outdoor activities like hiking`为2项，再加shopping为3项。for、to、like等连接形式本身不计数；本行核心已覆盖的对象信息不重复计。计级的suitable须保留在Modifiers和投放A列，长问提炼也不能把它当作提问外壳删掉；Are、Do等助动词仍不计级。鼻托、铰链完整规格继续按已确认附属部件口径处理。

## 06去重标准：属性内部等价与核心前后位置

**06去重与问句输出顺序（唯一规则入口）**：先用输入的原始Keyword/完整原问完成本节规定的去重，再生成最终A列；不能先缩句或自然改写后再据此合并。去重在同素材类型、同本品/子体及范围内进行，比较完整词句，核对属性、条件、数值、否定及修饰对象；F列始终只是自然表达备选，不参与去重。仅差目标人群前可省的`for`且其余完全同序同限定时，选择不带`for`的原始表达为代表，例如`cat eye sunglasses for adult women`与`cat eye sunglasses adult women`保留后者，全部变体与来源仍留档。此处有无for只用于判断两条是否重复，不是对单条文本统一删除for的指令。去重完成后按代表原问的原始长度分流：不超过80个英文字符且不超过10个英文单词时，A列只删除`?`、`？`，其他词、标点与顺序保持不变，包括原问中的`for`；超过任一上限时，按原有规则原地缩句、清理普通标点并保留词内连字符，保留所有实质属性、条件、否定、数字、单位及剩余词的原始相对顺序。字符数含空格标点，词数按空白分隔，词内连字符不拆分，两个门槛均在清洗前计算。E列完整保留代表原问，F列在A列完成后另写自然表达备选。生成A/F后不再去重；发现疑似重复时回查原始词句并按本节规则复核，不能仅因生成结果相同就删行。

**06关键词/问句去重总原则：属性内部看严格语义等价，完整属性短语与核心词之间看前后位置。** 先按上文逐条重判完整核心，再识别属性短语及其修饰对象；属性计数和去重是两种判断：`adjustable silicone nose pad`、`silicone nose pad`、`adjustable nose pad`分别都计1项，但各自包含的调节性、材质信息不同，不能仅因同为1项或共享nose pad就相互合并；去重时须保留完整属性短语及其语义关系。只在**同素材类型、同本品/子体及适用范围、同一核心、同一组实际属性/数值/单位/修饰对象/否定与条件**的前提下比较：

- **必须分别保留**：一条将完整属性短语放在核心词前，另一条放在核心词后，即使意思一样（`14cm arm length sunglasses` 与 `sunglasses with 14cm arm length`）。多属性时也不得通过交换完整属性块与核心词的相对位置来合并；不能因为同级、同题、同答案或普通同义改写就删除。

- **允许合并**：属性与核心词的前后位置**相同**，只存在属性短语**内部的无损词序变换**（`adjustable silicone nose pads sunglasses` 与 `silicone adjustable nose pads sunglasses`），或确定等价的单复数、所有格、词内连字符/空格、词形变体，或仅增减不改变修饰关系的**非必要介词**（`sunglasses with 14cm arm length` 与 `sunglasses 14cm arm length`）。合并前逐项确认没有丢失、增加或改变任何属性、条件、对象、否定、数字、范围、修饰关系；不能因字形接近就把`lightweight`与`light`自动视为同义。例如`sunglasses women`与`sunglasses for women`仅增加`for`，人群含义、修饰关系及其相对核心的位置不变，06可合并，01仍分别保留。介词是否影响语义由完整表达判断，`with`与`without`不能混同。

- **省略部位名的等价表达**在06逐条核对。完整原词句的语境能唯一确定省略的部位，且两条表达的核心、属性、修饰对象、相对核心的位置和其余限定一致时，合并为一条，优先保留写清部位的原表达。例如 `womens sunglasses UV protection gradient` 与 `womens sunglasses UV protection gradient lenses` 都指镜片渐变，可保留后者，仍按 `UV protection + gradient lenses` 计2级。若 `gradient` 可能指镜框或镜片，或出现 `smoke gradient lenses` 等新增色彩限定，分别保留。合并时记录全部原文和来源，历史搜索词的业绩仍按原词记录。

- **保留边界**：`red frame blue lenses`与`blue frame red lenses`虽单词集合相同，但颜色修饰对象变了，必须分别保留。`retro`与`vintage`等普通同义替换不能自动合并。不能把多个已确认核心自由拼接后冒充同一核心。已确认的男士核心`sunglasses men`与`mens sunglasses`是两个独立条目，按各自词序匹配并保留。无法确定属性内部顺序交换是否无损时，默认保留两条。

- 指定的女性后置核心按[完整核心匹配](core-terms.md#完整核心匹配)识别`sunglasses for women`、`sunglasses womens`、`sunglasses women`的等价核心块（含同序所有格语形）。裸核心可归并；带长尾时，只有其余词句、限定及相对核心的位置符合本节条件才归并。例如`vintage sunglasses for women`与`vintage sunglasses womens`同为1级且可归并，保留一条原始表达及全部变体；`vintage sunglasses women`与`sunglasses women vintage`同为1级但分别保留。一般词序及`sunglasses`与`sun glasses`分别核对、分别保留。用户另有词序合并裁定时，记录并执行其明确指定的词句、商品及范围。

- 代表行只用于整理展示。不同原搜索词各自保留点击、订单、周搜索量及实际竞价，分级等价和素材合并均不跨词加总、转移或继承这些数据；广告复盘仍按同一原词的既有基础格式口径累计。

- **执行**：01仍只处理机械规范化后完全相同的原句；04只标候选；新增规则只在06生成A列前按完整原文逐对核验。去重时直接选择一条**原始完整表达**为代表，禁止LLM用` | `拼接两问或擅自改写；被合并变体与来源留在步骤备份的原文追溯和合并映射中，不作为最终展示Sheet。完整原问仍供QA使用。已确认裸核心的等价写法仍可在同类型同范围内归并，但不能借此把**有独立属性**的前后位置变化抹掉。

**评价短语的去重沿用上述分级结果。** 对照完整原文，逐项核对修饰对象、独立限定及其相对核心的位置；等级和语义均一致的变体才可合并。`good for hiking` 与 `suitable for hiking` 虽然场景相同，后者多一项适用性评价，应各自保留。`small enough`、`durable enough` 等具体限定也随原句保留。

**问句A列终检**：依唯一规则入口核对代表原问与A列，短问检查是否只去问号，超限原问检查缩句是否保留实质信息、原词相对顺序，并核对最终长度。无法在既有上限内保全信息时记入待确认。终检不另做去重，所有变体、来源及原问关联保持可追溯。

“用途”包含功能活动，也包含穿搭、派对、购物、社交、拍照等使用目的。party/outfit/shopping/social不能仅因不是driving/hiking这类功能场景，或句式较泛，就被丢成无属性框架句；仍须看具体含义、本品适用性和新增信息，再清洗、分级与去重。

**06最终事实回归检查**：在写入2级以上正向投放和文案可用素材前，逐条检查每个实际宣称的具体属性是否已通过03的本品/子体核验；对05补词及问句提炼后新出现的属性重新执行03同样的核对。不允许从已剔除或待确认的旧词句中无依据恢复；发现事实冲突退回03修订并同步受影响的投放/否定/描述，不用改Modifiers或改等级掩盖事实错误。核对通过后，再对照完整本品资料回写总表等级页。广告词保持完整独立。共同前缀只作整理参考。09使用已核验的词句和本品事实组织自然正文，文案中出现的原问、QA问句和改写均走08描述适用性复核。
