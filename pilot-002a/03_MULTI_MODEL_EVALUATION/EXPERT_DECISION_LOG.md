# 专家意见裁决日志（PILOT-002A）
协议：ISSUE_ID结构化→合并重复→识别冲突→核剧本事实/导演意图/H3可执行性→ACCEPT/PARTIAL_ACCEPT/REJECT/DEFER，拒绝必给理由，禁多数票，最终决策归导演流程。

## 测试A（编剧盲评，DeepSeek+GLM vs Claude基线6项）
| ISSUE | 来源 | 问题 | 严重 | 裁决 | 理由 |
|---|---|---|---|---|---|
| A-01 | DS+GLM | 规则"永不恢复"与结尾瓶碎记忆回流矛盾 | P1 | ACCEPT | Claude漏检；设定自洽硬伤，改绝对化表述留出口 |
| A-02 | DS+GLM | 老周"全当"阿珍记忆却记得名字/信物 | P1 | ACCEPT | Claude只抓铺垫不足，未抓设定悖论本体 |
| A-03 | DS+GLM | 小满认亲后抛弃救母目标逃跑 | P1 | ACCEPT | Claude动机项只谈含混，未抓目标断裂 |
| A-04 | GLM | 估价逻辑：普通记忆讨价到六万五不成立 | P1 | ACCEPT | Claude漏检；交易规则需锚点 |
| A-05 | DS+GLM+Claude | 说明书台词/讨价重复/玉佩红绳矛盾/怀表功能不明 | P0-P2 | ACCEPT | 三方一致，合并 |
| A-06 | DS | 被撞碎瓶子无埋线巧合 | P2 | ACCEPT | 伏笔缺失属实 |
| A-07 | DS | 撞玻璃无受伤反应 | P2 | DEFER | 表演层可补，非剧本硬伤，002B表演清单验证 |
| A-08 | GLM | 认亲台词直白如小传朗读 | P2 | PARTIAL_ACCEPT | 方向对，但45秒内直白有信息效率，改动作承载而非全删 |
## 测试B（导演方案，GLM+Gemini）
| B-01 | 双模型 | S4 8秒超单镜4-6秒上限+规则长台词枯燥 | P0 | ACCEPT | 方案真缺陷，拆S4a/S4b正反打 |
| B-02 | Gemini vs GLM冲突 | 瓶墙在两人之间：Gemini指物理阻挡破坏对话呼吸(P1)，GLM赞为纵深隐喻亮点 | P1 | ACCEPT Gemini/REJECT GLM | 核空间事实：瓶墙是实体墙面，置于两人之间即遮挡视线轴，隐喻不能 override 几何；冲突裁决不看票数看证据 |
| B-03 | Gemini | S6手停半空跨S2-S6时间断层 | P1 | ACCEPT | 调度连续性真问题，Claude方案自漏 |
| B-04 | GLM | S2过肩时老周未建立、景别S4倒退泄气、S6中景看不清手 | P1 | PARTIAL_ACCEPT | S6景别成立改中近景；过肩/景别倒退属风格选择，保留但登记 |
| B-05 | 双模型 | 支持保留S3推镜怀表 | — | ACCEPT | 保留 |
## 测试C（审片，Gemini关键帧）
| C-01 | Gemini | A1-S5丙与甲撞脸P0、反转受损 | P0 | ACCEPT | 与PILOT-001已知CRITICAL一致，独立复现 |
| C-02 | Gemini | A2-S2镜面重复人影=人数溢出 | P0/P1 | ACCEPT | 对应已知重复人物CRITICAL，帧1证据明确 |
| C-03 | Gemini | A2-S2男女角色与镜头卡颠倒 | P0 | REJECT | 核资产卡：甲=芥末黄毛衣男、乙=青绿开衫女，画面正确；是本轮审片提示词把性别写反诱发的误报。教训：审片输入须与资产卡机检对账后再发 |
| C-04 | Gemini | 乙错愕表现不足 | P2 | DEFER | 主观表演判断，关键帧不足以定论，需看完整视频 |
