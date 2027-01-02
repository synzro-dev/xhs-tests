## V1.5 — 2027-01-02 正式发布（甲方批准切换）
- 集成 director-method 通用导演方法（意图五问/行为链/视线/连续性/摄影机叙事/信息控制/节奏/九类诊断）、实验五件、交互协议 V1.5；SKILL.md 本体写入三分清单。
- V1.0 完整保留回滚（skill-backups/v1.0-stable-baseline，锚点 975a4107）。补丁轮同日：README/CHANGELOG/MANIFEST 口径对齐、references 05 注明。

## PROPOSED-R06.8.3（未批准冻结）
- SKILL.md入包；工作流第8步PROFILE-selected Adapter；门禁fail-closed；MANIFEST同步；审批编号对齐§45.1；版本声明统一。正式版仍2.0.3。

## 2.0.2 — 2027-01-01 最终校正
- P1-01统一主工作流调用顺序(节拍→Coverage→Performance→Action→Blocking/D11-D13→Editing→Shot Card→H3 Adapter→QC)同步When invoked/routing/调用规则A,无冲突顺序。
- P1-02动作阶段映射:剧情层§44.1蓄势逼近悬念触发反应后果=执行层预备爆发运动接触落点余韵,action-director与镜头卡同步,剧组§44.1未改。EP06三段完整镜头卡待审查未生成。

## 2.0.1 — 2027-01-01 二轮整改
- 四模块整合进Adaptive Directing Workflow+When invoked+routing;四模块决策补强+完整实例;镜头卡字段说明示例;四模块独立评测TC-14至TC-17。EP06三段待审未生成。

## 1.1.0 — 2027-01-01 导演意识升级（制作人指令）
- 新增 D11 情绪驱动运镜 / D12 人机协同调度 / D13 镜头组视觉叙事 /
  D14 运镜QC / D15 摄影风格一致性（references/d11–d15 + templates v1.1）。
- 每镜 A–D 运动/静止决策；无运镜数量指标；G1–G4 新增检查项；
  H3 交接十项接口。v1.0.0 原始版保留 versions/ tar.gz，未覆盖。
- 未修改原剧组 skill。

## 2027-01-01 协作体系实施（制作人批准）
- D01–D10 标准中间产物模板装入 templates/（索引 README-D01-D10.md），旧 7 模板保留为起草辅助并映射。
- 状态机同步：DRAFT/REVIEW/REVISION/APPROVED/REJECTED；WAITING_REVIEW=REVIEW、REWORK=REVISION 仅作旧别名只读。
- SKILL.md 新增 Collaboration system：P0–P10 流程、G1–G4 审批关卡、台词联动硬规（原文+VOICE_LOCK、空台词机检 BLOCK）。

## 2027-01-01 改名登记
- 中文名定为「导演skill」，技术ID/目录 cinematic-director 保留。

# Changelog

## 1.0.0 — 2027-01-01
- Initial full PRO release.
- Adaptive director / DP workflow.
- Integrated camera grammar, blocking, lens, lighting, continuity, editing, H3 adapter, ComfyUI workflow, QC and evals.
- Preserves the parent Skill's authority and LOCK/MOVE/COMPOUND policy.
