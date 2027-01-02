# 三级冲突裁决（SSCP v0.2.0-proposed，PROPOSED）

优先级序（承导演 Skill 现行规则）：制作人决定 > 剧组最高规则与锁定配置 > 导演规则 > 场景简报/已批镜头计划 > Adapter > 临时建议。CORE 硬规则优先于 PROFILE，PROFILE 只能收紧。

| 级别 | 范围 | 裁决者 | 时限与超时默认 | 落点 |
|---|---|---|---|---|
| L1 参数/格式冲突 | 优先级序可判定者（如 LOCK 默认 vs 未登记 MOVE、格式/命名不一致） | 机检按优先级序自动裁 | 即时；不停产 | 冲突单 + 先例台账登记 |
| L2 设计冲突 | 导演设计 vs 资产/台词/开机门；剧组否决无叙事功能镜头；连续性与调度冲突 | 总制片；涉锁稿/canon/预算升级 L3 | 停**受影响镜**（不停全集）；超时默认该镜 HOLD | 冲突单 + 受影响文档升版 |
| L3 规则/锁稿/审美终审 | 改台词、改人物设定、放宽 CORE、Skill 文本本身冲突、最终审美 | 仅制作人 | 超时默认维持现状（锁稿不改、CORE 不放宽、该镜 HOLD），**不默认放行** | 裁决单 + 先例台账；Skill 文本冲突走版本升版 |

冲突单字段：`conflict_id / call_id / level / parties[{source, statement}] / affected_shots / production_impact / auto_resolution / producer_decision_required / status(OPEN|RESOLVED|DEFERRED) / decision / decided_by / decided_at / precedent_ref`。

先例规则：同类冲突再现先查先例台账（append-only）；先例与现行 Skill 文本冲突时以 Skill 升版为准并标注先例失效。生产中口头补规则一律先登记冲突单/先例，升版后才成规则。
