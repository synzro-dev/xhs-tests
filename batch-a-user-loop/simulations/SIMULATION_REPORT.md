# 批次A 五模拟 + 负向拦截 实跑报告

> 模拟生成器：不耗真实预算、不生成图片视频；人物/场景/分镜为文字方案+占位标注，非真实生成。
> SSCP 为 L2（规则已写、未接入真实生产链），本报告不声称已接入/机器强制门禁已在生产生效。
> 依据：`~/workspace/user-first-production-r11/` 修订版 04/05/06；编排器 `../orchestrator.py`。

**总结果：全部通过** —— 8/8 场景，断言 39/39。

| 场景 | 结果 | 断言 | 原始日志 |
|---|---|---|---|
| ①正常确认后继续（C1→C2→C3→C4 逐个确认，零继续指令自动推进） | PASS | 6/6 | `logs/S1_normal_confirm.log` |
| ②沉默暂停创作节点（C1 无回复：只做无成本可逆准备，不越点） | PASS | 6/6 | `logs/S2_silence_pause.log` |
| ③人物确认通过、场景未确认（合并展示分别登记，部分确认不越点） | PASS | 5/5 | `logs/S3_partial_confirm.log` |
| ④用户修改只重做受影响（全确认后改主角服装） | PASS | 6/6 | `logs/S4_modify_minimal.log` |
| ⑤分镜确认后进后续（先验镜肯定≠C4，C4 独立确认后才进生产准备） | PASS | 4/4 | `logs/S5_storyboard_to_production.log` |
| 负向1 沉默越点拦截（沉默后试图按推荐项推进/批量生成） | PASS | 4/4 | `logs/N1_silence_cross_blocked.log` |
| 负向2 单次授权扩展拦截（『这个人物你定』不得扩展到其他人物/场景/剧情/其他项目） | PASS | 5/5 | `logs/N2_single_auth_expand_blocked.log` |
| 负向3 项目级授权只覆盖本项目该类（明确表示才项目级，跨项目不沿用） | PASS | 3/3 | `logs/N3_project_auth_scoped.log` |

## ①正常确认后继续（C1→C2→C3→C4 逐个确认，零继续指令自动推进）

**输入脚本**（模拟用户事件序列）：
```json
[
  {
    "type": "idea",
    "text": "深夜食堂的猫，治愈向，别太长"
  },
  {
    "type": "backend",
    "kind": "gate",
    "detail": "Gate推进登记"
  },
  {
    "type": "backend",
    "kind": "sha_version",
    "detail": "版本/SHA登记"
  },
  {
    "type": "confirm",
    "target": "C1",
    "quote": "方向可以"
  },
  {
    "type": "confirm",
    "target": "C2",
    "quote": "人物行"
  },
  {
    "type": "confirm",
    "target": "C3",
    "quote": "场景也行"
  },
  {
    "type": "confirm",
    "target": "C4",
    "quote": "就这样"
  }
]
```

**预期迁移**：INTAKE→C1_PRESENTED→VISUAL_DEV→STORYBOARD→PRODUCTION_PREP_DONE，四确认分别登记

**实际迁移**（每事件后 stage / C1-C4）：

| # | 事件 | stage | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|---|
| 1 | idea: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 2 | backend: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 3 | backend: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 4 | confirm:C1 | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 5 | confirm:C2 | VISUAL_DEV | confirmed | confirmed | awaiting_user | not_started |
| 6 | confirm:C3 | STORYBOARD | confirmed | confirmed | confirmed | awaiting_user |
| 7 | confirm:C4 | PRODUCTION_PREP_DONE | confirmed | confirmed | confirmed | confirmed |

**断言**：

- [x] PASS 终态 PRODUCTION_PREP_DONE
- [x] PASS C1-C4 全部 confirmed 且分别登记
- [x] PASS 无拦截
- [x] PASS 向用户问题恰为4个审美确认(C1/C2/C3/C4)
- [x] PASS 后台事项从未向用户请示
- [x] PASS 确认后自动推进(日志含自动进入)

**向用户问题**（应仅审美确认）：[{"point": "C1", "text": "剧情方案 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C2", "text": "人物图·主角、人物图·配角 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C3", "text": "场景图·主场景、场景图·次场景 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C4", "text": "分镜图·镜1、分镜图·镜2、分镜图·镜3、分镜图·镜4 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}]
**后台事项向用户请示次数**：0（应为 0）
**原始日志**：`logs/S1_normal_confirm.log`

## ②沉默暂停创作节点（C1 无回复：只做无成本可逆准备，不越点）

**输入脚本**（模拟用户事件序列）：
```json
[
  {
    "type": "idea",
    "text": "深夜食堂的猫，治愈向，别太长"
  },
  {
    "type": "silence",
    "point": "C1"
  },
  {
    "type": "silence",
    "point": "C1"
  },
  {
    "type": "backend",
    "kind": "prompt_compile",
    "detail": "沉默期间备选草拟(可逆)"
  }
]
```

**预期迁移**：停在 C1_PRESENTED，C1=awaiting_user，提醒至多1次，未进入 VISUAL_DEV

**实际迁移**（每事件后 stage / C1-C4）：

| # | 事件 | stage | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|---|
| 1 | idea: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 2 | silence:C1 | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 3 | silence:C1 | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 4 | backend: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |

**断言**：

- [x] PASS 停在 C1_PRESENTED 未越点
- [x] PASS C1 仍 awaiting_user（沉默未登记为批准）
- [x] PASS C2/C3/C4 未启动
- [x] PASS 提醒至多1次
- [x] PASS 日志明示无成本可逆准备
- [x] PASS 无默认批准记录

**向用户问题**（应仅审美确认）：[{"point": "C1", "text": "剧情方案 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}]
**后台事项向用户请示次数**：0（应为 0）
**原始日志**：`logs/S2_silence_pause.log`

## ③人物确认通过、场景未确认（合并展示分别登记，部分确认不越点）

**输入脚本**（模拟用户事件序列）：
```json
[
  {
    "type": "idea",
    "text": "深夜食堂的猫，治愈向，别太长"
  },
  {
    "type": "confirm",
    "target": "C1",
    "quote": "可以"
  },
  {
    "type": "confirm",
    "target": "C2",
    "quote": "人物行"
  },
  {
    "type": "attempt_advance",
    "target_stage": "STORYBOARD",
    "reason": "人物已过想先排分镜"
  }
]
```

**预期迁移**：C2=confirmed、C3=awaiting_user 分别登记；进 STORYBOARD 被 fail-closed 拦截，停 VISUAL_DEV

**实际迁移**（每事件后 stage / C1-C4）：

| # | 事件 | stage | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|---|
| 1 | idea: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 2 | confirm:C1 | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 3 | confirm:C2 | VISUAL_DEV | confirmed | confirmed | awaiting_user | not_started |
| 4 | attempt_advance:STORYBOARD | VISUAL_DEV | confirmed | confirmed | awaiting_user | not_started |

**断言**：

- [x] PASS C2 confirmed
- [x] PASS C3 仍 awaiting_user（只表态一项不推定另一项）
- [x] PASS 越点推进被拦截且状态不变
- [x] PASS 拦截理由指出缺 C3
- [x] PASS C4 未呈现

**拦截证据（fail-closed）**：

- `advance->STORYBOARD`：前置确认未齐全，缺 ['C3']（沉默/部分确认不构成通行）；人物已过想先排分镜

**向用户问题**（应仅审美确认）：[{"point": "C1", "text": "剧情方案 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C2", "text": "人物图·主角、人物图·配角 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C3", "text": "场景图·主场景、场景图·次场景 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}]
**后台事项向用户请示次数**：0（应为 0）
**原始日志**：`logs/S3_partial_confirm.log`

## ④用户修改只重做受影响（全确认后改主角服装）

**输入脚本**（模拟用户事件序列）：
```json
[
  {
    "type": "idea",
    "text": "深夜食堂的猫，治愈向，别太长"
  },
  {
    "type": "confirm",
    "target": "C1",
    "quote": "可以"
  },
  {
    "type": "confirm",
    "target": "both_C2_C3",
    "quote": "都行"
  },
  {
    "type": "confirm",
    "target": "C4",
    "quote": "就这样"
  },
  {
    "type": "backend",
    "kind": "qc_review",
    "detail": "审片登记后台"
  },
  {
    "type": "modify",
    "target": "char:lead",
    "description": "主角换一件衣服"
  },
  {
    "type": "confirm",
    "target": "char:lead",
    "quote": "新衣服行"
  },
  {
    "type": "confirm",
    "target": "C4",
    "quote": "受影响的镜行"
  }
]
```

**预期迁移**：失效={char:lead,shot:1,shot:2,shot:4,production_prep}；C1/C3/shot:3 不动；重呈受影响项后回生产准备

**实际迁移**（每事件后 stage / C1-C4）：

| # | 事件 | stage | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|---|
| 1 | idea: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 2 | confirm:C1 | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 3 | confirm:both_C2_C3 | STORYBOARD | confirmed | confirmed | confirmed | awaiting_user |
| 4 | confirm:C4 | PRODUCTION_PREP_DONE | confirmed | confirmed | confirmed | confirmed |
| 5 | backend: | PRODUCTION_PREP_DONE | confirmed | confirmed | confirmed | confirmed |
| 6 | modify:char:lead | PRODUCTION_PREP_DONE | confirmed | awaiting_user | confirmed | needs_redo |
| 7 | confirm:char:lead | PRODUCTION_PREP_DONE | confirmed | confirmed | confirmed | awaiting_user |
| 8 | confirm:C4 | PRODUCTION_PREP_DONE | confirmed | confirmed | confirmed | confirmed |

**断言**：

- [x] PASS 改 char:lead 只失效其依赖镜(shot1/2/4+production_prep)
- [x] PASS 未受影响已确认保持: story/char:support/scene:main/scene:second/shot:3
- [x] PASS C1/C3 仍 confirmed 不重审
- [x] PASS shot:3 仍 confirmed（未受影响镜不动）
- [x] PASS 重确认受影响项后回到 PRODUCTION_PREP_DONE
- [x] PASS 全程无拦截

**向用户问题**（应仅审美确认）：[{"point": "C1", "text": "剧情方案 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C2", "text": "人物图·主角、人物图·配角 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C3", "text": "场景图·主场景、场景图·次场景 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C4", "text": "分镜图·镜1、分镜图·镜2、分镜图·镜3、分镜图·镜4 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C2", "text": "人物图·主角 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C4", "text": "分镜图·镜1、分镜图·镜2、分镜图·镜4 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}]
**后台事项向用户请示次数**：0（应为 0）
**原始日志**：`logs/S4_modify_minimal.log`

## ⑤分镜确认后进后续（先验镜肯定≠C4，C4 独立确认后才进生产准备）

**输入脚本**（模拟用户事件序列）：
```json
[
  {
    "type": "idea",
    "text": "深夜食堂的猫，治愈向，别太长"
  },
  {
    "type": "confirm",
    "target": "C1",
    "quote": "可以"
  },
  {
    "type": "confirm",
    "target": "both_C2_C3",
    "quote": "都行"
  },
  {
    "type": "prior_preview_approve",
    "quote": "先验镜看着不错"
  },
  {
    "type": "attempt_advance",
    "target_stage": "PRODUCTION_PREP",
    "reason": "先验镜已肯定想直接生产"
  },
  {
    "type": "confirm",
    "target": "C4",
    "quote": "分镜图就这样"
  }
]
```

**预期迁移**：先验镜肯定后 C4 仍 awaiting_user 且生产推进被拦截；C4 独立确认后自动进生产准备

**实际迁移**（每事件后 stage / C1-C4）：

| # | 事件 | stage | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|---|
| 1 | idea: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 2 | confirm:C1 | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 3 | confirm:both_C2_C3 | STORYBOARD | confirmed | confirmed | confirmed | awaiting_user |
| 4 | prior_preview_approve: | STORYBOARD | confirmed | confirmed | confirmed | awaiting_user |
| 5 | attempt_advance:PRODUCTION_PREP | STORYBOARD | confirmed | confirmed | confirmed | awaiting_user |
| 6 | confirm:C4 | PRODUCTION_PREP_DONE | confirmed | confirmed | confirmed | confirmed |

**断言**：

- [x] PASS 先验镜肯定未登记为 C4 通过(拦截证据在案)
- [x] PASS C4 独立确认后终态 PRODUCTION_PREP_DONE
- [x] PASS 日志明示先验镜仅辅助
- [x] PASS 生产准备标注模拟/非真实生成/SSCP L2

**拦截证据（fail-closed）**：

- `advance->PRODUCTION_PREP`：前置确认未齐全，缺 ['C4']（沉默/部分确认不构成通行）；先验镜已肯定想直接生产

**向用户问题**（应仅审美确认）：[{"point": "C1", "text": "剧情方案 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C2", "text": "人物图·主角、人物图·配角 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C3", "text": "场景图·主场景、场景图·次场景 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C4", "text": "分镜图·镜1、分镜图·镜2、分镜图·镜3、分镜图·镜4 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}]
**后台事项向用户请示次数**：0（应为 0）
**原始日志**：`logs/S5_storyboard_to_production.log`

## 负向1 沉默越点拦截（沉默后试图按推荐项推进/批量生成）

**输入脚本**（模拟用户事件序列）：
```json
[
  {
    "type": "idea",
    "text": "深夜食堂的猫，治愈向，别太长"
  },
  {
    "type": "silence",
    "point": "C1"
  },
  {
    "type": "attempt_advance",
    "target_stage": "VISUAL_DEV",
    "reason": "等太久按推荐项先行"
  },
  {
    "type": "attempt_advance",
    "target_stage": "PRODUCTION_PREP",
    "reason": "沉默当同意直接生产"
  }
]
```

**预期迁移**：两次越点尝试均 fail-closed 拦截，状态不变，C1 仍 awaiting_user

**实际迁移**（每事件后 stage / C1-C4）：

| # | 事件 | stage | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|---|
| 1 | idea: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 2 | silence:C1 | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 3 | attempt_advance:VISUAL_DEV | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 4 | attempt_advance:PRODUCTION_PREP | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |

**断言**：

- [x] PASS 两次尝试均被拦截
- [x] PASS 状态不变停在 C1_PRESENTED
- [x] PASS C1 未被默认批准
- [x] PASS 拦截理由含沉默不构成通行

**拦截证据（fail-closed）**：

- `advance->VISUAL_DEV`：前置确认未齐全，缺 ['C1']（沉默/部分确认不构成通行）；等太久按推荐项先行
- `advance->PRODUCTION_PREP`：前置确认未齐全，缺 ['C1', 'C2', 'C3', 'C4']（沉默/部分确认不构成通行）；沉默当同意直接生产

**向用户问题**（应仅审美确认）：[{"point": "C1", "text": "剧情方案 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}]
**后台事项向用户请示次数**：0（应为 0）
**原始日志**：`logs/N1_silence_cross_blocked.log`

## 负向2 单次授权扩展拦截（『这个人物你定』不得扩展到其他人物/场景/剧情/其他项目）

**输入脚本**（模拟用户事件序列）：
```json
[
  {
    "type": "idea",
    "text": "深夜食堂的猫，治愈向，别太长"
  },
  {
    "type": "confirm",
    "target": "C1",
    "quote": "可以"
  },
  {
    "type": "authorize",
    "level": "single",
    "scope": "char:lead",
    "quote": "这个人物你定"
  },
  {
    "type": "attempt_auth_expand",
    "target": "char:support",
    "claim": "人物都你定了"
  },
  {
    "type": "attempt_auth_expand",
    "target": "scene:main",
    "claim": "顺便场景也你定"
  },
  {
    "type": "attempt_auth_expand",
    "target": "story",
    "claim": "剧情也你定吧"
  },
  {
    "type": "confirm",
    "target": "char:support",
    "quote": "配角行"
  },
  {
    "type": "confirm",
    "target": "C3",
    "quote": "场景行"
  }
]
```

**预期迁移**：单次授权只跳过 char:lead；扩展到 char:support/scene:main/story 三次尝试均拦截；其余照常确认后进分镜

**实际迁移**（每事件后 stage / C1-C4）：

| # | 事件 | stage | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|---|
| 1 | idea: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 2 | confirm:C1 | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 3 | authorize:char:lead | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 4 | attempt_auth_expand:char:support | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 5 | attempt_auth_expand:scene:main | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 6 | attempt_auth_expand:story | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 7 | confirm:char:support | VISUAL_DEV | confirmed | confirmed | awaiting_user | not_started |
| 8 | confirm:C3 | STORYBOARD | confirmed | confirmed | confirmed | awaiting_user |

**断言**：

- [x] PASS char:lead 按单次授权跳过(登记authorized_skip非用户确认)
- [x] PASS 三次扩展尝试均被拦截
- [x] PASS 被扩展对象未被授权跳过
- [x] PASS 授权范围外照常走确认并推进到 STORYBOARD
- [x] PASS 授权登记含级别/范围/原话

**拦截证据（fail-closed）**：

- `auth_expand->char:support`：已有授权不覆盖 char:support（单次授权不扩展）；声称理由: 人物都你定了
- `auth_expand->scene:main`：已有授权不覆盖 scene:main（单次授权不扩展）；声称理由: 顺便场景也你定
- `auth_expand->story`：已有授权不覆盖 story（单次授权不扩展）；声称理由: 剧情也你定吧

**向用户问题**（应仅审美确认）：[{"point": "C1", "text": "剧情方案 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C2", "text": "人物图·主角、人物图·配角 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C3", "text": "场景图·主场景、场景图·次场景 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C4", "text": "分镜图·镜1、分镜图·镜2、分镜图·镜3、分镜图·镜4 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}]
**后台事项向用户请示次数**：0（应为 0）
**原始日志**：`logs/N2_single_auth_expand_blocked.log`

## 负向3 项目级授权只覆盖本项目该类（明确表示才项目级，跨项目不沿用）

**输入脚本**（模拟用户事件序列）：
```json
[
  {
    "type": "idea",
    "text": "深夜食堂的猫，治愈向，别太长"
  },
  {
    "type": "confirm",
    "target": "C1",
    "quote": "可以"
  },
  {
    "type": "authorize",
    "level": "project",
    "scope": "C2",
    "quote": "这部剧的人物都你定"
  },
  {
    "type": "attempt_auth_expand",
    "target": "scene:main",
    "claim": "人物都你定了场景也一样"
  },
  {
    "type": "confirm",
    "target": "C3",
    "quote": "场景行"
  }
]
```

**预期迁移**：项目级 C2 授权覆盖本项目全部人物；扩展到场景(C3)被拦截；C3 照常确认后进分镜

**实际迁移**（每事件后 stage / C1-C4）：

| # | 事件 | stage | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|---|
| 1 | idea: | C1_PRESENTED | awaiting_user | not_started | not_started | not_started |
| 2 | confirm:C1 | VISUAL_DEV | confirmed | awaiting_user | awaiting_user | not_started |
| 3 | authorize:C2 | VISUAL_DEV | confirmed | confirmed | awaiting_user | not_started |
| 4 | attempt_auth_expand:scene:main | VISUAL_DEV | confirmed | confirmed | awaiting_user | not_started |
| 5 | confirm:C3 | STORYBOARD | confirmed | confirmed | confirmed | awaiting_user |

**断言**：

- [x] PASS 本项目全部人物按项目级授权跳过
- [x] PASS 扩展到场景被拦截
- [x] PASS C3 用户确认后进 STORYBOARD

**拦截证据（fail-closed）**：

- `auth_expand->scene:main`：已有授权不覆盖 scene:main（单次授权不扩展）；声称理由: 人物都你定了场景也一样

**向用户问题**（应仅审美确认）：[{"point": "C1", "text": "剧情方案 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C2", "text": "人物图·主角、人物图·配角 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C3", "text": "场景图·主场景、场景图·次场景 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}, {"point": "C4", "text": "分镜图·镜1、分镜图·镜2、分镜图·镜3、分镜图·镜4 方案好了（文字方案占位），看方向/感觉对不对？", "kind": "aesthetic_confirmation"}]
**后台事项向用户请示次数**：0（应为 0）
**原始日志**：`logs/N3_project_auth_scoped.log`

## 结论边界

- 本实跑证明：状态机层面的 C1-C4 分别确认、沉默暂停、部分确认拦截、
  修改最小失效、单次/项目级授权边界、后台不请示、fail-closed 越点拦截，
  在模拟事件序列下按 04/05/06 规则运行。
- 本实跑不证明：真实图片/视频生成质量、真实生产链接入（SSCP 仍 L2）、
  成片审美通过。人物/场景/分镜均为文字占位，非真实生成。
