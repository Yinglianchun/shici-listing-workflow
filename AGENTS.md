如果一句话只是为了防止另一句话受到怀疑/只是在做免责声明，直接去掉。省略不必要的解释。
做了什么必须说清楚。不要加没必要的防御性说明和防御性代码。

## 亚马逊业务 Skill 路由

按用户当前任务选择入口；一个请求涉及多项时按依赖衔接，只执行本轮要求的范围。

“广告复盘”“看看最近的广告”“看看某SKU的广告情况”等自然说法直接触发广告复盘入口，无需用户点名 Skill。

广告复盘中用户说“直接补”，按广告复盘 Skill 的执行约定补入本轮明确清单，并创建、启用对应广告，不再重复确认。

| 任务 | 入口 |
|---|---|
| 广告复盘、看看最近的广告、查看广告情况或搜索词、更新竞品流量词、判断补词或泛词分流 | [amazon-ads-review](skills/amazon-ads-review/SKILL.md) |
| 筛选商品定投竞品ASIN、按图核对竞品、反查竞品并整理投放候选词 | [amazon-competitor-targeting](skills/amazon-competitor-targeting/SKILL.md) |
| 整理素材、关键词分级与语义去重、商品事实、五点／QA／A+／描述及四表 | [listing-material-workflow](skills/listing-material-workflow/SKILL.md) |
| 按已复核分级表制定或创建词海广告，配置组合、竞价、预算和否定词 | [amazon-ads-word-sea](skills/amazon-ads-word-sea/SKILL.md) |
