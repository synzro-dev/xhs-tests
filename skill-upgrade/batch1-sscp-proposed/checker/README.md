# SSCP 机检说明（PROPOSED v0.2.0）

纯 Python 标准库，无第三方依赖。fail-closed：任一 P0 输出 `BLOCK` + 原因码，退出码 2；全过输出 `PASS`，退出码 0。机检通过 ≠ 协议生效 ≠ 成片合格。

## 运行

```bash
cd ~/workspace/skill-upgrade/batch1-sscp-proposed
python3 checker/sscp_check.py --package tests/cases/02_optional_not_called/input.json
python3 checker/sscp_check.py --package tests/cases/09_dialogue_change_scope/input.json --json
python3 tests/run_negative_tests.py
```

## 输入 package 格式

一个 JSON 对象，顶层节均可选（缺节跳过该组检查，空 package 直接 BLOCK）：

| 节 | 内容 | 对应 Schema/文件 |
|---|---|---|
| `registry` | 岗位注册表（roles[]） | `role_registry.json` |
| `envelope` | 调用信封 | `schemas/input_envelope.schema.json` |
| `output` | 输出返回包 | `schemas/output_contract.schema.json` |
| `call_log` | 调用日志行数组（哈希链） | `schemas/call_log.schema.json` |
| `continuity` | 道具/双手/时间触发 | `schemas/continuity.schema.json` |
| `review_records` | 独立复核记录数组 | `schemas/review_record.schema.json` |
| `writes` | 写入登记 `[{path, writer_identity, writer_role_id}]` | `single_writer_matrix.md` |
| `gate` | `{from_gate, advance_to, approvals[{gate, approved, approver_role, subject_sha256}]}` | 协议 §10 |
| `change` | 变更单 `{changed_type, hit_keys{scene_ids,shot_ids,dialogue_ids}, declared_invalidated[]}` | `schemas/dependency_invalidation.schema.json` + 14×14 矩阵 |

## 校验项与原因码（P0）

- 注册表字段完整 / requirement 合法：`REGISTRY_FIELD_MISSING`、`REGISTRY_REQUIREMENT_INVALID`
- REQUIRED 已触发岗位无 MODEL_EXECUTED 证据：`REQUIRED_ROLE_NOT_EXECUTED`（SKILL_READ≠调用）
- OPTIONAL 未调用未登记/无原因：`OPTIONAL_UNREGISTERED`（登记了不阻塞）
- 证据级别非法 / MODEL_EXECUTED 无证据引用：`EVIDENCE_LEVEL_INVALID`、`EVIDENCE_REF_MISSING`
- 调用日志哈希链断裂/对账失败：`CALL_LOG_CHAIN_BROKEN`、`CALL_LOG_HASH_MISMATCH`
- 信封不完整：`ENVELOPE_INCOMPLETE`；冻结 SHA 非法：`FREEZE_SHA_INVALID`
- 缺锁定台词原文禁发送：`DIALOGUE_MISSING`；SYNC 台词空/纯标点：`DIALOGUE_EMPTY_OR_PUNCT`
- 台词 SHA 与冻结凭证不一致：`DIALOGUE_SHA_MISMATCH`（SHA = SHA-256(规范化 JSON(dialogue_block))，规范化 = sort_keys + 紧凑分隔符 + UTF-8）
- VOICE_LOCK 缺失/为空：`VOICE_LOCK_MISSING`
- 导演/生产岗位自标 APPROVED：`DIRECTOR_SELF_APPROVED`；输出不全：`OUTPUT_INCOMPLETE`；冻结 echo 不符：`FREEZE_ECHO_MISMATCH`
- 道具同镜持有冲突：`PROP_HOLDER_CONFLICT`；未登记换手：`UNREGISTERED_HAND_CHANGE`；双手前中后未对账：`HAND_ACTION_UNRECONCILED`；连续性基线缺失：`CONTINUITY_BASELINE_MISSING`
- 时间触发混写：`TIME_TRIGGER_MIXED`（同一事件主触发只能一种：ABSOLUTE_TIME/EVENT_COUNT/ACTION_STATE/EXTERNAL_SIGNAL）
- 复核者=生产者：`REVIEW_NOT_INDEPENDENT`；复核记录不全：`REVIEW_RECORD_INCOMPLETE`
- 双 Agent 同写一文件：`SINGLE_WRITER_CONFLICT`
- 未审批推进 Gate：`GATE_ADVANCE_WITHOUT_APPROVAL`
- 失效无命中键（整集全失效）：`INVALIDATION_SCOPE_UNBOUNDED`；漏下游：`INVALIDATION_DOWNSTREAM_MISSING`
- 失效范围计算：`change` 节存在时输出 `INVALIDATION_SCOPE [...]`（按 14×14 矩阵 × 场/镜/台词命中键，三级影响码）

## 哈希链口径

`entry_hash = SHA256(prev_hash + 规范化JSON(行内容去掉 entry_hash))`，首行 `prev_hash` 为全零 64 位。无哈希字段的行跳过链校验（兼容登记行），但证据级别与 REQUIRED/OPTIONAL 规则照常校验。
