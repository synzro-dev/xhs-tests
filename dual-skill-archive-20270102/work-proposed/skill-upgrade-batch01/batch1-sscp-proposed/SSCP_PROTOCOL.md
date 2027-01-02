# SSCP 协同协议（Skill-to-Skill Collaboration Protocol）

> **状态：PROPOSED（提案，未生效）**
> 版本：SSCP v0.2.0-proposed（批1实施版，源自审计草案 v0.1）
> 日期：2027-01-02（Asia/Shanghai）
> 建设方式：隔离建设于 `~/workspace/skill-upgrade/batch1-sscp-proposed/`，**不覆盖、不修改 V1.0.0 正式 Skill**（`~/workspace/custom-skills/` 零改动），不生成视频。
> 生效条件（全部满足前不得宣称协议已成立/量产合格）：①制作人批准；②独立复核（生产者≠复核者）通过；③真实生产集（如 002B 类）实测通过；④并入正式 Skill 时走版本升版 + 负向回归。
> 关键帧门 G1-C：**PENDING_VERIFICATION**（本协议不改变该状态）。

## 0. 与 V1.0.0 的关系

| 事项 | V1.0.0 现行 | 本协议（PROPOSED） |
|---|---|---|
| Gate 唯一定义 | 剧组 Skill §45.1：G0 剧本 / G1 导演分镜（D01–D07，含 G1-C = D07 关键帧）/ G2 生成素材 / G3 成片 / G4 发布 | **不重定义**，只引用；导演旧 G 编号废弃口径不变 |
| 导演链 | cinematic-director D01–D15 | 不重定义，只规定调用/返回契约 |
| 台词硬规则 | D08 必须带台词原文 + VOICE_LOCK，空/纯标点 `<d>` 为 P0 BLOCK | 前移到调用入口（信封机检），末端规则保留 |
| 审批签名 | Ed25519 审批/执行凭证、D07 五图 SHA 绑定 | 复用，不另造签名体系 |
| 协同层 | 无触发/信封/台账机检，靠同一 Agent 自觉 | 本协议新增：注册表+触发+信封+台账+复核+失效+机检，全部 fail-closed |

设计原则：信封先行、无信封产出不验收；机器可检优先于散文；单写者；独立眼睛；异常有默认路径（默认 = HOLD/BLOCK，不默认放行）。

## 1. 机制一：岗位注册表与 REQUIRED / OPTIONAL

每项目一份注册表（示例见 `role_registry.json`）。每岗位必填字段：

`role_id`（岗位ID）/ `responsibility_boundary`（责任边界）/ `requirement`（`REQUIRED`|`OPTIONAL`）/ `trigger_condition`（触发条件）/ `executor_identity`（模型或 Agent 标识）/ `executed_version`（实际执行版本）/ `call_evidence_ref`（调用证据）/ `output_evidence_ref`（输出证据）/ `acceptance_owner`（验收责任人）。

铁律：
- **NOT_CALLED 的 BLOCK 仅对注册为 REQUIRED 且已被触发的岗位生效。**
- OPTIONAL 岗位未调用：如实登记 `NOT_CALLED_OPTIONAL`（含原因）即合规，**不阻塞**任何 Gate；但 OPTIONAL 岗位若已调用，其产出同样受输出契约与复核约束。
- OPTIONAL 岗位连登记都没有（台账无行）= 台账不完整，机检 BLOCK（原因码 `OPTIONAL_UNREGISTERED`）——防的是"没登记"不是"没调用"。
- 换模型/换 Agent 只改注册表并升版登记批准人，不改 Skill 文本；未登记版本生产 = BLOCK。

## 2. 机制二：调用证据四级

| 级别 | 含义 | 证据要求 |
|---|---|---|
| `SKILL_READ` | 读过规则文档 | 阅读记录（文件+SHA+时间）。**读文档 ≠ 调用** |
| `SKILL_INVOKED` | 按 Skill 流程发起了一次调用（信封已落盘并派发） | 信封文件 + call_id + 派发记录 |
| `MODEL_EXECUTED` | 模型/Agent 真实执行并返回 | 执行者身份、模型标识、请求/响应证据（或等价可核验记录）、时间戳 |
| `RESULT_ACCEPTED` | 产出经独立复核/验收通过 | 复核记录（机制六）+ 验收结论 |

铁律：
- REQUIRED 岗位过门证据下限 = `MODEL_EXECUTED`；`SKILL_READ`/`SKILL_INVOKED` 不得冒充。
- 无真实证据不得记 `MODEL_EXECUTED`；**禁止伪造独立调用**（同一 Agent 分饰多角必须如实登记同一身份，门禁最高 PARTIAL，不得记为独立复核）。
- 证据级别只升不降、逐级留痕；跳级登记（如无执行证据直接 `RESULT_ACCEPTED`）机检 BLOCK。

## 3. 机制三：触发矩阵

见 `trigger_matrix.md`。要点：G0 批准 → 强制导演 SCENE_PACKAGE；G1-A/B/C 逐级强制对应 mode；单镜 REVISION、素材完成、整集连剪、改词批准、资产升版各有强制调用。未调用在对应 Gate 机检拦截，不许事后补记。跳过触发直接产出 D 文件 = 无信封产出，不验收。

## 4. 机制四：输入信封、冻结与 SHA 对账

Schema：`schemas/input_envelope.schema.json`。信封调用前落盘，含 call_id（幂等键）、caller/callee（含 Skill 版本+SHA）、mode、gate_context、input_freeze（每项 path+version+sha256）、dialogue_block（台词原文逐字，禁脱敏/标签化）、voice_lock_block、constraints、expected_outputs。

发送前机检（任一失败 BLOCK 不发出）：
1. 信封必填字段完整；input_freeze 每项 SHA 格式合法且与冻结凭证一致。
2. dialogue_block 非空（无台词镜须显式 `no_dialogue: true`）；SYNC 台词原文非空、非纯标点；**缺锁定台词原文禁止发送**。
3. 台词原文 SHA 与冻结凭证 `frozen_dialogue_sha256` 对账一致（SHA = 对 dialogue_block 规范化 JSON 的 SHA-256，见 checker/README）。
4. voice_lock_block 覆盖全部说话人且 descriptor 非空。
5. callee 版本/SHA 与注册表一致。

返回时 `input_freeze_echo` 必须与信封逐项相等，防旧输入产出冒充新结果。

## 5. 机制五：统一输出契约

Schema：`schemas/output_contract.schema.json`。返回 = result 文件 + D 文件清单（含 D11–D15）+ 镜头卡索引 + 冲突/例外/未决清单 + 自检报告。
- `status` ∈ {`DRAFT`,`REVIEW`,`REVISION`,`REJECTED`}。**导演（及任何生产岗位）自标 `APPROVED` 一律拒绝**（机检 BLOCK，原因码 `DIRECTOR_SELF_APPROVED`）；APPROVED 只能由制作人审批岗位在 Gate 审批记录中给出。
- outputs 集合须覆盖信封 expected_outputs；每 output 登记 path+version+sha256。
- 失败返回 `status=REJECTED` 必须带 `failure{code,stage,evidence,return_to}`，无 return_to 拒绝。

## 6. 机制六：独立复核门

Schema：`schemas/review_record.schema.json`。
- **生产者 ≠ 复核者**（身份标识比对，机检）；同一身份自查只能记自检，不能记独立复核，不得据此过门。
- 复核记录必填：被复核对象及 SHA / 复核者身份 / 规则版本 / 检查结果（逐项 PASS/FAIL）/ 缺陷退回依据（FAIL 时必填）/ 复核时间 / 最终验收状态（`ACCEPTED`|`REVISION`|`REJECTED`|`PENDING`）。
- 复核对象 SHA 与当前文件 SHA 不符 = 复核已过期（STALE），须重审，不得沿用旧结论。

## 7. 机制七：连续性结构化（道具 / 双手 / 时间触发）

Schema：`schemas/continuity.schema.json`。

### 7.1 道具
每道具登记：`prop_id` / `initial_holder`（初始持有者）/ `initial_hand`（左手 `LEFT` / 右手 `RIGHT` / 双手 `BOTH` / 无 `NONE`）/ `initial_position`（初始空间位置）/ 逐镜 `shots[]`（shot_id / holder / hand / position）/ `transfers[]` 转交事件（from_holder / to_holder / from_hand / to_hand / at_shot_id / 时机）/ `final_disposition`（最终去向）。
- **G0 只建初始基线**（初始持有者/手别/位置/最终去向意图），**不要求 G0 臆造逐镜调度**；逐镜持有者与手别在 **G1** 补齐。
- 同一道具同一镜出现两个不同持有者 = 持有冲突，BLOCK（`PROP_HOLDER_CONFLICT`）。
- 逐镜持有者或手别变化而无对应转交事件 = 未登记换手，BLOCK（`UNREGISTERED_HAND_CHANGE`）。

### 7.2 双手动作对账
双手动作登记动作前/中/后三态（hand_before / hand_during / hand_after，及各态持有道具）。三态间手别或持有变化必须有转交/放下/拿起事件对应，否则 BLOCK。

### 7.3 时间触发
触发类型枚举：`ABSOLUTE_TIME`（绝对时间）/ `EVENT_COUNT`（事件计数）/ `ACTION_STATE`（动作状态）/ `EXTERNAL_SIGNAL`（外部信号）。
- **同一事件的主触发只能有一种类型**；禁止秒数与动作条件混写为主触发（如同时填 `trigger_seconds` 与 `trigger_action_condition`），机检 BLOCK（`TIME_TRIGGER_MIXED`）。
- 次要约束（如"动作完成后且不早于第 3 秒"）须登记为 `secondary_constraint` 并注明从属关系，不得与主触发并列矛盾。

## 8. 机制八：依赖失效（14×14 矩阵，精确命中）

矩阵文件：`dependency_matrix_14x14.csv`；Schema：`schemas/dependency_invalidation.schema.json`。
- 14 类对象：剧本 / 台词 / 人物资产 / 服装 / 道具 / 场景 / 色彩 / D01–D03 导演设计 / D04–D06 分镜 / D07 关键帧 / D08 提示词 / 生成素材 / 剪辑成片 / 发布包。
- 三级影响：`MUST_REPRODUCE`（必须重产）/ `REVIEW_ONLY`（复核即可）/ `UNAFFECTED`（不受影响）。
- 失效按**场次 ID / 镜头 ID / 台词 ID** 精确命中：变更单必须携带命中键，失效范围 = 矩阵行 × 命中键；**禁止整集无理由全失效**（无命中键的全集失效机检拒绝），**禁止漏下游**（矩阵判定的下游未登记失效 = BLOCK）。
- 恢复：MUST_REPRODUCE 重产后走复核；REVIEW_ONLY 复核登记（复核人/时间/结论）后解除；旧审批不继承新版本。

## 9. 机制九：三级冲突裁决

见 `conflict_resolution.md`。L1 参数/格式冲突按优先级序自动裁并登记先例；L2 设计冲突停受影响镜（不停全集）报总制片；L3 规则/锁稿/审美终审仅制作人裁决，超时默认维持现状 HOLD，不默认放行。

## 10. 机制十：单写者、调用日志证据链与机检 fail-closed

- 单写者矩阵见 `single_writer_matrix.md`：每对象唯一写入方，其余只读；**双 Agent 同写一文件拒绝**（机检 BLOCK `SINGLE_WRITER_CONFLICT`）；锁定/已批文件只许新版本路径。
- 调用日志 Schema：`schemas/call_log.schema.json`。append-only + **哈希链**（每行 `prev_hash` + `entry_hash = SHA256(prev_hash + 规范化行内容)`）；改历史行机检拒绝。每调用至少 CALL_CREATED → CALL_DISPATCHED → CALL_RETURNED → CALL_VERIFIED 四行；OPTIONAL 未调用登记 `NOT_CALLED_OPTIONAL` 行。
- Gate 推进：无上一 Gate 制作人审批记录（绑定 SHA）不得推进，机检 BLOCK（`GATE_ADVANCE_WITHOUT_APPROVAL`）。G1-C 关键帧保持 **PENDING_VERIFICATION**，本协议不预批。
- 机检 `checker/sscp_check.py`（纯标准库）：任一 P0 输出 `BLOCK` + 原因码，退出码非 0（fail-closed）；全过输出 `PASS` 退出码 0。机检通过 ≠ 协议生效 ≠ 成片合格。

## 附：文件清单

`role_registry.json` / `trigger_matrix.md` / `single_writer_matrix.md` / `conflict_resolution.md` / `schemas/*.schema.json`（6 份）/ `dependency_matrix_14x14.csv` / `checker/sscp_check.py` + `checker/README.md` / `tests/run_negative_tests.py` + `tests/NEGATIVE_TEST_REPORT.md` / `EVIDENCE_LOG.md`。
