# SSCP 负向测试报告（PROPOSED v0.2.0）

> 自测 ≠ 独立审计；独立复核状态 PENDING。本报告由 `tests/run_negative_tests.py` 实跑生成，可复跑。
> 机检：`checker/sscp_check.py`（纯标准库，fail-closed，BLOCK 退出码非 0）。

| # | 测试 | 预期 | 实际 | 原因码 | 退出码 | 结果 | 输入 | 日志 |
|---|---|---|---|---|---|---|---|---|
| 1 | 必需导演未真实调用（仅SKILL_READ）→ G1 BLOCK | BLOCK / REQUIRED_ROLE_NOT_EXECUTED | BLOCK | REQUIRED_ROLE_NOT_EXECUTED | 2 | PASS | `tests/cases/01_required_director_not_called/input.json` | `tests/cases/01_required_director_not_called/run.log` |
| 2 | 可选岗位未调用如实登记 → 不BLOCK | PASS | PASS | — | 0 | PASS | `tests/cases/02_optional_not_called/input.json` | `tests/cases/02_optional_not_called/run.log` |
| 3 | 输入缺锁定台词原文 → 禁发送 BLOCK | BLOCK / DIALOGUE_MISSING | BLOCK | DIALOGUE_MISSING | 2 | PASS | `tests/cases/03_missing_locked_dialogue/input.json` | `tests/cases/03_missing_locked_dialogue/run.log` |
| 4 | 台词SHA与冻结凭证不一致 → BLOCK | BLOCK / DIALOGUE_SHA_MISMATCH | BLOCK | DIALOGUE_SHA_MISMATCH | 2 | PASS | `tests/cases/04_dialogue_sha_mismatch/input.json` | `tests/cases/04_dialogue_sha_mismatch/run.log` |
| 5 | 道具同镜持有冲突 → BLOCK | BLOCK / PROP_HOLDER_CONFLICT | BLOCK | PROP_HOLDER_CONFLICT | 2 | PASS | `tests/cases/05_prop_holder_conflict/input.json` | `tests/cases/05_prop_holder_conflict/run.log` |
| 6 | 未登记换手 → BLOCK | BLOCK / UNREGISTERED_HAND_CHANGE | BLOCK | UNREGISTERED_HAND_CHANGE | 2 | PASS | `tests/cases/06_unregistered_hand_change/input.json` | `tests/cases/06_unregistered_hand_change/run.log` |
| 7 | 时间触发秒数与动作条件混写 → BLOCK | BLOCK / TIME_TRIGGER_MIXED | BLOCK | TIME_TRIGGER_MIXED, TIME_TRIGGER_MIXED | 2 | PASS | `tests/cases/07_time_trigger_mixed/input.json` | `tests/cases/07_time_trigger_mixed/run.log` |
| 8 | 导演自标APPROVED → 拒绝 BLOCK | BLOCK / DIRECTOR_SELF_APPROVED | BLOCK | DIRECTOR_SELF_APPROVED | 2 | PASS | `tests/cases/08_director_self_approved/input.json` | `tests/cases/08_director_self_approved/run.log` |
| 9 | 上游台词变化仅受影响下游失效（精确到镜/台词ID） | PASS | PASS | — | 0 | PASS | `tests/cases/09_dialogue_change_scope/input.json` | `tests/cases/09_dialogue_change_scope/run.log` |
| 10 | 双Agent同写一文件 → 拒绝 BLOCK | BLOCK / SINGLE_WRITER_CONFLICT | BLOCK | SINGLE_WRITER_CONFLICT | 2 | PASS | `tests/cases/10_single_writer_conflict/input.json` | `tests/cases/10_single_writer_conflict/run.log` |
| 11 | 复核者=生产者 → 不算独立复核 BLOCK | BLOCK / REVIEW_NOT_INDEPENDENT | BLOCK | REVIEW_NOT_INDEPENDENT | 2 | PASS | `tests/cases/11_reviewer_equals_producer/input.json` | `tests/cases/11_reviewer_equals_producer/run.log` |
| 12 | 未审批推进Gate → BLOCK | BLOCK / GATE_ADVANCE_WITHOUT_APPROVAL | BLOCK | GATE_ADVANCE_WITHOUT_APPROVAL | 2 | PASS | `tests/cases/12_gate_advance_without_approval/input.json` | `tests/cases/12_gate_advance_without_approval/run.log` |

## 证据摘录

- **01_required_director_not_called**：预期 BLOCK（REQUIRED_ROLE_NOT_EXECUTED），实际 BLOCK，原因码 ['REQUIRED_ROLE_NOT_EXECUTED']，退出码 2，输入 `tests/cases/01_required_director_not_called/input.json`，日志 `tests/cases/01_required_director_not_called/run.log`。
- **02_optional_not_called**：预期 PASS，实际 PASS，原因码 无，退出码 0，输入 `tests/cases/02_optional_not_called/input.json`，日志 `tests/cases/02_optional_not_called/run.log`。
- **03_missing_locked_dialogue**：预期 BLOCK（DIALOGUE_MISSING），实际 BLOCK，原因码 ['DIALOGUE_MISSING']，退出码 2，输入 `tests/cases/03_missing_locked_dialogue/input.json`，日志 `tests/cases/03_missing_locked_dialogue/run.log`。
- **04_dialogue_sha_mismatch**：预期 BLOCK（DIALOGUE_SHA_MISMATCH），实际 BLOCK，原因码 ['DIALOGUE_SHA_MISMATCH']，退出码 2，输入 `tests/cases/04_dialogue_sha_mismatch/input.json`，日志 `tests/cases/04_dialogue_sha_mismatch/run.log`。
- **05_prop_holder_conflict**：预期 BLOCK（PROP_HOLDER_CONFLICT），实际 BLOCK，原因码 ['PROP_HOLDER_CONFLICT']，退出码 2，输入 `tests/cases/05_prop_holder_conflict/input.json`，日志 `tests/cases/05_prop_holder_conflict/run.log`。
- **06_unregistered_hand_change**：预期 BLOCK（UNREGISTERED_HAND_CHANGE），实际 BLOCK，原因码 ['UNREGISTERED_HAND_CHANGE']，退出码 2，输入 `tests/cases/06_unregistered_hand_change/input.json`，日志 `tests/cases/06_unregistered_hand_change/run.log`。
- **07_time_trigger_mixed**：预期 BLOCK（TIME_TRIGGER_MIXED），实际 BLOCK，原因码 ['TIME_TRIGGER_MIXED', 'TIME_TRIGGER_MIXED']，退出码 2，输入 `tests/cases/07_time_trigger_mixed/input.json`，日志 `tests/cases/07_time_trigger_mixed/run.log`。
- **08_director_self_approved**：预期 BLOCK（DIRECTOR_SELF_APPROVED），实际 BLOCK，原因码 ['DIRECTOR_SELF_APPROVED']，退出码 2，输入 `tests/cases/08_director_self_approved/input.json`，日志 `tests/cases/08_director_self_approved/run.log`。
- **09_dialogue_change_scope**：预期 PASS，实际 PASS，原因码 无，退出码 0，输入 `tests/cases/09_dialogue_change_scope/input.json`，日志 `tests/cases/09_dialogue_change_scope/run.log`。 失效范围=[{"object_type": "DIALOGUE", "impact": "MUST_REPRODUCE", "scene_ids": ["S01"], "shot_ids": ["S01"], "dialogue_ids": ["D-S01-01"]}, {"object_type": "DIRECTOR_DESIGN_D01_D03", "impact": "REVIEW_ONLY", "scene_ids": ["S01"], "shot_ids": ["S01"], "dialogue_ids": ["D-S01-01"]}, {"object_type": "STORYBOARD_D04_D06", "impact": "REVIEW_ONLY", "scene_ids": ["S01"], "shot_ids": ["S01"], "dialogue_ids": ["D-S01-01"]}, {"object_type": "KEYFRAME_D07", "impact": "REVIEW_ONLY", "scene_ids": ["S01"], "shot_ids": ["S01"], "dialogue_ids": ["D-S01-01"]}, {"object_type": "PROMPT_D08", "impact": "MUST_REPRODUCE", "scene_ids": ["S01"], "shot_ids": ["S01"], "dialogue_ids": ["D-S01-01"]}, {"object_type": "GENERATED_MEDIA", "impact": "MUST_REPRODUCE", "scene_ids": ["S01"], "shot_ids": ["S01"], "dialogue_ids": ["D-S01-01"]}, {"object_type": "EDIT_FILM", "impact": "MUST_REPRODUCE", "scene_ids": ["S01"], "shot_ids": ["S01"], "dialogue_ids": ["D-S01-01"]}, {"object_type": "RELEASE_PACKAGE", "impact": "REVIEW_ONLY", "scene_ids": ["S01"], "shot_ids": ["S01"], "dialogue_ids": ["D-S01-01"]}]
- **10_single_writer_conflict**：预期 BLOCK（SINGLE_WRITER_CONFLICT），实际 BLOCK，原因码 ['SINGLE_WRITER_CONFLICT']，退出码 2，输入 `tests/cases/10_single_writer_conflict/input.json`，日志 `tests/cases/10_single_writer_conflict/run.log`。
- **11_reviewer_equals_producer**：预期 BLOCK（REVIEW_NOT_INDEPENDENT），实际 BLOCK，原因码 ['REVIEW_NOT_INDEPENDENT']，退出码 2，输入 `tests/cases/11_reviewer_equals_producer/input.json`，日志 `tests/cases/11_reviewer_equals_producer/run.log`。
- **12_gate_advance_without_approval**：预期 BLOCK（GATE_ADVANCE_WITHOUT_APPROVAL），实际 BLOCK，原因码 ['GATE_ADVANCE_WITHOUT_APPROVAL']，退出码 2，输入 `tests/cases/12_gate_advance_without_approval/input.json`，日志 `tests/cases/12_gate_advance_without_approval/run.log`。

汇总：12/12 PASS。
