# 批次B B3/B4/B5 隔离真实链验证报告

实跑结果: **17/17 断言通过**（脚本 run_b3b4b5.py 真实运行生成，非人工PASS）
约束遵守: 未改正式V1.0.0、未真实生成；《老机长》为占位数据；SSCP checker 为 PROPOSED 包隔离实跑。

| ID | 测试 | 预期 | 实际 | 结果 | 证据 |
|---|---|---|---|---|---|
| B3-00 | 正常包《老机长》(岗位注册/信封/单写者/版本身份绑定/失效矩阵引用) | exit=0 PASS | exit=0 out尾行=PASS | PASS | logs/B3-00_normal_laojizhang.log |
| B3-F1 | 必需岗位director NOT_CALLED | exit=2 BLOCK REQUIRED_ROLE_NOT_EXECUTED | exit=2 命中=True | PASS | logs/B3-F1_fault.log |
| B3-F2 | 台词原文被改、冻结SHA未更新 | exit=2 BLOCK DIALOGUE_SHA_MISMATCH | exit=2 命中=True | PASS | logs/B3-F2_fault.log |
| B3-F3 | 点火钥匙同镜S02双持有者 | exit=2 BLOCK PROP_HOLDER_CONFLICT | exit=2 命中=True | PASS | logs/B3-F3_fault.log |
| B3-F4 | 时间触发秒数+动作条件混写 | exit=2 BLOCK TIME_TRIGGER_MIXED | exit=2 命中=True | PASS | logs/B3-F4_fault.log |
| B3-F5 | 导演自标APPROVED | exit=2 BLOCK DIRECTOR_SELF_APPROVED | exit=2 命中=True | PASS | logs/B3-F5_fault.log |
| B3-F6 | 单写者冲突(加测) | exit=2 BLOCK SINGLE_WRITER_CONFLICT | exit=2 命中=True | PASS | logs/B3-F6_fault.log |
| B4-1 | 项目A单次授权不被项目B继承 | A内ok=True; B拦截blocked=True | A ok=True; B blocked=True reason=已有授权不覆盖 char:lead（单次授权不扩展）；声称理由: 声称沿用A的单次授权 | PASS | logs/B4-1_projectB.log |
| B4-2 | A项目级人物(C2)授权不扩展场景(C3) | char:support ok=True; scene:main blocked=True | char ok=True; scene blocked=True | PASS | logs/B4-2_project_auth_scope.log |
| B4-3 | 无长期授权: A项目级授权不跨项目沿用 | B人物=presented(待确认)且扩展拦截 | B人物状态={'char:lead': 'presented', 'char:support': 'presented'}; expand blocked=True | PASS | logs/B4-3_no_longterm_no_reuse.log |
| B4-4 | 正向对照: 明确长期授权(C2)跨项目沿用、场景仍待确认 | B人物=authorized_skip(longterm_auth); B场景=presented | B人物={'char:lead': ('authorized_skip', 'longterm_auth'), 'char:support': ('authorized_skip', 'longterm_auth')}; B场景={'scene:main': 'presented', 'scene:second': 'presented'} | PASS | logs/B4-4_longterm_positive.log |
| B5-1 | 沉默暂停(不批准/提醒至多1次/推进拦截) | C1未确认, reminders=1, advance blocked | C1=awaiting_user, reminders=1, blocked=True, stage=C1_PRESENTED | PASS | logs/B5-1_silence_pause.log |
| B5-2 | 人物确认/场景未确认拦截进C4分镜 | STORYBOARD blocked且缺C3, C4未呈现 | blocked=True, reason=前置确认未齐全，缺 ['C3']（沉默/部分确认不构成通行）；场景未确认尝试排分镜(C4), C4=not_started | PASS | logs/B5-2_scene_unconfirmed_block_c4.log |
| B5-3 | 改人物只失效受影响(下游镜1/2/4+生产准备) | affected含lead/shot:1,2,4/production_prep; story/配角/场景/镜3保持confirmed | affected=['char:lead', 'shot:1', 'shot:2', 'shot:4', 'production_prep']; unaffected_confirmed=['story', 'char:support', 'scene:main', 'scene:second', 'shot:3']; 保持确认=True | PASS | logs/B5-3_modify_char_minimal.log |
| B5-4 | 台词版本变化下游精确失效(矩阵范围+命中键绑定; 漏登记拦截) | scope={'DIALOGUE': 'MUST_REPRODUCE', 'DIRECTOR_DESIGN_D01_D03': 'REVIEW_ONLY', 'STORYBOARD_D04_D06': 'REVIEW_ONLY', 'KEYFRAME_D07': 'REVIEW_ONLY', 'PROMPT_D08': 'MUST_REPRODUCE', 'GENERATED_MEDIA': 'MUST_REPRODUCE', 'EDIT_FILM': 'MUST_REPRODUCE', 'RELEASE_PACKAGE': 'REVIEW_ONLY'}; 漏登记exit=2 INVALIDATION_DOWNSTREAM_MISSING | exit=0 scope={'DIALOGUE': 'MUST_REPRODUCE', 'DIRECTOR_DESIGN_D01_D03': 'REVIEW_ONLY', 'STORYBOARD_D04_D06': 'REVIEW_ONLY', 'KEYFRAME_D07': 'REVIEW_ONLY', 'PROMPT_D08': 'MUST_REPRODUCE', 'GENERATED_MEDIA': 'MUST_REPRODUCE', 'EDIT_FILM': 'MUST_REPRODUCE', 'RELEASE_PACKAGE': 'REVIEW_ONLY'} 命中键绑定=True; 漏登记exit=2 命中=True | PASS | logs/B5-4_dialogue_change_scope.log; logs/B5-4b_dialogue_change_missing_downstream.log |
| B5-5a | 自主修复成功(登记修复复检PASS; 受影响项重确认回生产准备) | 修复前exit=2, 修复后exit=0 PASS, stage=PRODUCTION_PREP_DONE | 前exit=2 codes=['PROP_HOLDER_CONFLICT']; 后exit=0; stage=PRODUCTION_PREP_DONE | PASS | logs/B5-5a_before_repair.log; logs/B5-5a_after_repair.log; logs/B5-5a_state_repair.log |
| B5-5b | 无法安全修复上报(锁定台词SHA不符不自动改、上报裁决、包不变) | exit=2, escalate=True, 包哈希不变 | exit=2 codes=['DIALOGUE_SHA_MISMATCH'] escalate=True 包不变=True | PASS | logs/B5-5b_unsafe_repair.log; logs/B5-5b_escalation.log |

## 复跑
```bash
python3 ~/workspace/batch-b-isolated-chain/b3b4b5_tests/run_b3b4b5.py
```
原始日志见 logs/（含命令/退出码/原始输出），输入包见 packages/，机读结果 results.json。
