# 触发矩阵（SSCP v0.2.0-proposed，PROPOSED）

> Gate 定义唯一来源：剧组 Skill §45.1（G0 剧本 / G1 导演分镜 D01–D07 含 G1-C D07 关键帧 / G2 生成素材 / G3 成片 / G4 发布）。G1-C 状态：**PENDING_VERIFICATION**。
> 规则：REQUIRED 岗位被触发而无 `MODEL_EXECUTED` 级证据 → 对应 Gate 机检 BLOCK（`REQUIRED_ROLE_NOT_EXECUTED`）。OPTIONAL 岗位未调用如实登记 `NOT_CALLED_OPTIONAL`，不阻塞。

| 触发事件（机检可判定） | 强制岗位（REQUIRED） | mode | 前置条件 | 未调用后果 |
|---|---|---|---|---|
| G0 剧本起草/锁定 | writer、coordinator（连续性初始基线） | SCRIPT_DRAFT / CONTINUITY_BASELINE | 立项登记 | G0 不得批准 |
| G0 批准（锁定稿 SHA 登记） | director | SCENE_PACKAGE（或 DIRECTOR_ANALYSIS→SHOT_PLAN 分步） | 输入信封齐全、台词原文+VOICE_LOCK 对账通过 | G1 不得开启 |
| G1-A 批准 | director | SHOT_PLAN（含 D11–D13 依据） | D01–D03 已批 SHA | G1-B 不得开启 |
| G1-B 批准 | director、coordinator（逐镜连续性补齐） | KEYFRAME_PACK / CONTINUITY_PER_SHOT | D04–D06 已批 SHA | G1-C 不得开启 |
| G1-C 批准（D07 五图 SHA 签） | director/Adapter | PROMPT_PACK | D07 有效批准版（当前 PENDING_VERIFICATION） | G2 不得开启 |
| 单镜 REVISION（分类后） | director | 对应模块 mode | 退回单 | 该镜不得重进 G2 |
| 素材生成完成（逐镜） | director + visual_qc | QC_REVIEW + SHOT_QC | 素材 SHA 登记 | G2 不得通过 |
| 整集连剪完成 | director + visual_qc | QC_REVIEW + EPISODE_QC | 连剪 SHA | G3 不得通过 |
| 剧本改词批准 | director（受影响镜）、coordinator（失效登记） | REPAIR_PLAN | 改词单+影响清单（场/镜/台词 ID） | 受影响镜 STALE 不解除 |
| 上游资产升版 | director（受影响镜）、coordinator | REPAIR_PLAN 或 SHOT_CARD | 14×14 矩阵判定失效范围 | 同上 |
| 任一 Gate 推进申请 | independent_reviewer、producer_approval | REVIEW / APPROVE | 复核记录（生产者≠复核者） | Gate 不得推进 |

可选（OPTIONAL，不设门禁，仍走信封+台账）：external_review、music_advisor 及导演专项 mode 由总制片按需发起；未调用登记原因即可。

禁止：跳过触发直接产出 D 文件（无信封产出不验收）；以 `SKILL_READ` 冒充 REQUIRED 岗位真实调用。
