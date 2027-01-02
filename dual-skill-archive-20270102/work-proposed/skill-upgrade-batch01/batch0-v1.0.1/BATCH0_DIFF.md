# 批0 V1.0.1 逐行 diff（正式版 → 隔离副本）

生成: diff -u 正式版 副本；仅4个文件有差异，其余56个文件逐字节一致（见BATCH0_REPORT.md SHA表）。

## xiaoye-juzu-skill/SKILL.md

```diff
@@ -1,5 +1,5 @@
-> 【R06.8 PROPOSED 修订稿 · 未批准 · 不覆盖正式版】
-> 四层架构：CORE通用核心 / PROJECT PROFILE项目配置 / EPISODE-SHOT单集执行 / MODEL ADAPTER模型适配（当前默认H3）。CORE不含单项目人物镜号道具场景或实验数值；数值属PROFILE的EXPERIMENTAL参数。G0-G4唯一主定义§45.1。CORE版本：V1.0.0-RC（基线R06.8.3）（批准后定版并绑定SHA，见SHA核对报告）；PROFILE须登记版本/审批状态/继承的CORE版本，冲突裁决：CORE硬规则（门禁/P0/职责）优先，PROFILE只能收紧不能放宽，收紧须审批登记，放宽CORE须走CORE修订审批。
+> 【V1.0.1 PROPOSED 清理版 · 基于双Skill套装 V1.0.0 RELEASED / CONTROLLED PILOT（发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586）· 仅横幅/版本/元数据清理 · 非量产 · 未替换在用版 · NOT_INTEGRATED 保留】
+> 四层架构：CORE通用核心 / PROJECT PROFILE项目配置 / EPISODE-SHOT单集执行 / MODEL ADAPTER模型适配（当前默认H3）。CORE不含单项目人物镜号道具场景或实验数值；数值属PROFILE的EXPERIMENTAL参数。G0-G4唯一主定义§45.1。CORE版本：V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586，NOT_INTEGRATED 保留；本副本为 V1.0.1 PROPOSED 清理版，非量产、未替换在用版）；PROFILE须登记版本/审批状态/继承的CORE版本，冲突裁决：CORE硬规则（门禁/P0/职责）优先，PROFILE只能收紧不能放宽，收紧须审批登记，放宽CORE须走CORE修订审批。
 > 三个独立验收指标：结构通用性（规则跨题材可填）/Agent执行一致性（盲测流程可复现）/成片实现可靠性（动态成片实测），互不替代。
 ---
 name: xiaoye-juzu-skill
@@ -13,7 +13,7 @@
 - **PROJECT PROFILE**：题材、风格、时长、固定班底、角色设定、工具偏好、音乐策略、预算与EXPERIMENTAL数值。现有AI拟人短剧的角色/班底/结构/工具链/音乐规则全部保留在标注PROFILE的章节，作为该项目配置示例，不得作为所有短剧强制规则；新项目复制模板另行定义。
 - **EPISODE/SHOT**：单集剧本、分镜、镜头、提示词、测试数据，只留专项文件。
 - **MODEL ADAPTER**：H3（当前默认）及未来模型专属编译；新增Adapter不改CORE。
-- 版本：CORE V1.0.0-RC（基线R06.8.3），批准后定版绑定SHA；PROFILE登记版本/审批/继承CORE版本；冲突CORE硬规则优先，PROFILE只能收紧并审批。
+- 版本：CORE V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586，NOT_INTEGRATED 保留；本副本 V1.0.1 PROPOSED 清理版非量产）；PROFILE登记版本/审批/继承CORE版本；冲突CORE硬规则优先，PROFILE只能收紧并审批。
 
 > 来源：2026-12-22《今晚必须交片》从人设→人物图→三视图→15秒预告（Tela/H3对比→H3六段式v2）→EP1资料包v1→WorkBuddy评审→v2→v2.1+开机验收卡全程实测沉淀。配套技能：`h3-prompt-writing`（六段式原文规范）、`ai_short_drama_production`（短剧通用：锁稿/声音/保底版）、`workstation_video_generation`（工作站引擎/队列）、`video-reverse-breakdown`（参考片逐帧拆解学习：切镜/抽帧/运镜/反推提示词，2026-12-23 Zhenbin定单独成skill、剧组skill引用；学卜肉熊/月明星稀类参考片先跑它再融合进资料包）。
 
@@ -649,7 +649,7 @@
 字段映射：段落卡/知识表/资产基线→G0输入；镜头卡/覆盖方案→G1-B；D07五图SHA→G1-C；D08→G2-A机检；D09/D14→G2-B；D10/D15结论→G3。
 **P0一票否决**：字段缺失、未批准稿进G1、L1资产无卡、台词原文不一致、任一P0未闭环，禁止进入下一门，无例外通道；P1登记处置；P2可排期。
 职责边界：导演调度表演/机位/景别/反应时序，无权改锁稿台词与人物设定，台词问题走§43.7改词单；剧组否决违反资产/台词/开机门的设计，导演否决无叙事功能镜头，冲突报制作人裁决并登记。
-## §45 第三轮治理（AUDIT-ROUND-03，2027-01-01，未冻结待第四轮审计）
+## §45 第三轮治理（AUDIT-ROUND-03，2027-01-01）〔V1.0.0发布时状态注记：原标注「未冻结待第四轮审计」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 ### 45.1 G0-G4唯一定义（主定义，其他文件引用本节）
 G0剧本门（剧本人物台词知识状态锁定）｜G1导演与分镜门（D01-D07，内含G1-A D01-D03/G1-B D04-D06/G1-C D07图像确认）｜G2生成素材门（G2-A D08提示词开机检查/G2-B逐镜素材验收含D09/D14，D15持续记录）｜G3成片门（G3-A单镜运镜复核/G3-B D10整集验收，D15结论进入G3）｜G4发布门（G4-A发布归档）。旧G1-G4审批编号作废，仅作历史。导演提设计建议，剧组管生产规则机检，制作人签字，任何skill不冒充制作人。P0一票否决。
 ### 45.2 D07绑定
@@ -665,21 +665,21 @@
 
 
 ### §46 R04生产门禁（2027-01-01）
-唯一入口 production/generate_entry.py → universal_gate.py → PROFILE-selected Adapter Gate（旧gate_check.py/gate_check_r03.py仅兼容包装转发）；D07五图（首/关键/尾/分镜/机位）逐SHA+同内容冒充BLOCK+审批人（授权配置）/时间/版本/manifest_digest绑定；复杂度阈值Validator读取（未校准待验证）；【CASE_STUDIES/EP06】该项目五镜PENDING_APPROVAL未签SHA禁生成（项目状态，非CORE规则）；不冻结。
+唯一入口 production/generate_entry.py → universal_gate.py → PROFILE-selected Adapter Gate（旧gate_check.py/gate_check_r03.py仅兼容包装转发）；D07五图（首/关键/尾/分镜/机位）逐SHA+同内容冒充BLOCK+审批人（授权配置）/时间/版本/manifest_digest绑定；复杂度阈值Validator读取（未校准待验证）；【CASE_STUDIES/EP06】该项目五镜PENDING_APPROVAL未签SHA禁生成（项目状态，非CORE规则）。〔V1.0.0发布时状态注记：原标注「不冻结」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 
-### §47 R05生产门禁（2027-01-01，未冻结待第五轮独立复核）
+### §47 R05生产门禁（2027-01-01）〔V1.0.0发布时状态注记：原标注「未冻结待第五轮独立复核」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 P0-01执行授权：废除环境变量存在即授权；唯一入口production/generate_entry.py → universal_gate.py → PROFILE-selected Adapter Gate签发Ed25519一次性执行凭证（绑定manifest digest/版本/审批签名hash/任务ID/执行人/签发过期/nonce/生成器参数hash），generator_stub.py及真实生成入口独立验签+过期+nonce消费+参数，伪造token/签名/过期/重放/异manifest/改参数全BLOCK。私钥在项目外，项目内私钥BLOCK。工作站API/云端入口须服务端同验，未接入前为未解决P1、禁靠纪律宣称已阻断。
 P0-02审批签名：approval_signature独立Ed25519签名覆盖episode/shot/manifest digest/D07_version/五图SHA/尺寸/比例/人物位置/crowd_plan/审批人/时间/状态；执行器只认trusted_keys.json可信公钥（带版本+schema SHA钉扎），approver字符串不构成审批；制作人私钥不交生成Agent；改素材/范围/版本旧签失效，历史保留。
 P1：Schema R05-1.0.0进执行器校验链（jsonschema真校验+schema SHA钉扎，篡改BLOCK）；依赖注册表dependency_registry与depends_on/dependency_hashes三方一致，漏填/伪造hash BLOCK，上游（剧本/人物/道具/场景/分镜/机位/上游镜头）变更下游STALE阻断D08与生成，重新签名恢复；路径规范化+授权根目录包含校验，穿越/越界符号链接/提示词越界BLOCK（PATH_ESCAPE与NOT_FOUND分码）；不可变执行快照（复制+只读+hash绑定），执行时复检原件与快照，检查后改图/manifest/提示词或执行中替换BLOCK。
 治理：G0-G4唯一定义§45.1，导演Skill旧G编号废弃改节点名（G1-A/B/C等）；D链唯一D11→D05→D06→D07→D08→D14→D09→D15→D10，D12/D13为D05依据，一文档一审批责任。【CASE_STUDIES/EP06】该项目五镜PENDING_APPROVAL，未签禁生成（项目状态，非CORE），测试PASS≠开机批准。
-### §48 R05.1生产门禁安全加固（2027-01-01，未冻结待独立复核）
+### §48 R05.1生产门禁安全加固（2027-01-01）〔V1.0.0发布时状态注记：原标注「未冻结待独立复核」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 P0-01命令白名单：generator_whitelist.json登记生成器名称/规范化路径/SHA256/版本/允许参数/工作目录/项目；执行器与生成器双验实际argv与授权凭证argv_hash完全一致，禁shell拼接/PATH搜索/符号链接替换/未登记程序/参数注入，授权A执行B BLOCK。
 P0-02固定信任根：生产trusted_keys.json固定位置+pin SHA+owner/权限/版本/密钥状态校验，环境变量替换信任根BLOCK；测试配置scope=test与生产scope=production严格隔离，测试公钥进生产BLOCK；撤销/轮换旧签BLOCK，缺配置fail-closed。
 P0-03 nonce原子：SQLite UNIQUE+BEGIN IMMEDIATE原子消费，绑定task/manifest/执行人/凭证ID/有效期，真实并发仅一PASS；存储固定位置+installation_id钉扎，替换存储BLOCK。
 P0-04 API服务端验签：api_gate_server.py本地集成实现工作站/云端/批量/队列入口服务端验签（签名/过期/manifest/白名单/argv/撤销/原子nonce）后才建任务；真实工作站/云端服务未部署该模块前标UNPROTECTED/未验证，禁称已保护。安全边界见production/SECURITY_BOUNDARIES.md。
 P1：测试断言框架逐项比对exit/status/failure_code/generator_invoked；可复现测试包相对路径+requirements+一条命令；EP06五镜PENDING_APPROVAL未签未生成。
 
-## §49 R05架构条款【PROPOSED·CORE】
+## §49 R05架构条款【CORE】〔V1.0.0发布时状态注记：原标注「【PROPOSED·CORE】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 - CORE版本与SHA绑定：正式CORE每版登记版本号+全文SHA256+批准记录；PROFILE/EPISODE文件引用CORE版本+SHA，SHA不符即STALE须复核。
 - PROFILE版本/审批/继承：PROFILE登记版本、审批状态、继承的CORE版本；子项目可继承父PROFILE并只登记差异，差异须审批。
 - CORE与PROFILE冲突裁决：CORE硬规则优先；PROFILE只能收紧（更严数值/预算）且须审批登记；放宽或豁免CORE须走CORE修订审批，项目内不得自行豁免P0。
@@ -687,7 +687,7 @@
 - 三指标独立验收：结构通用性/Agent执行一致性/成片实现可靠性分别报告，任一通过不替代其他。
 - 资产分级：L1核心完整建卡+参考图，L2简化卡，L3群体规则；统一资产ID引用，升降级登记。具体清单属PROFILE，单集状态属EPISODE。
 
-## R06 生产环境约束【PROPOSED】
+## R06 生产环境约束〔V1.0.0发布时状态注记：原标注「【PROPOSED】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 - 当前全部视频生成采用本地工作站 MiniMax H3，H3 是当前正式生产环境默认模型；通用化不删除、不弱化 H3 工作流。
 - Universal CORE 保留模型无关导演设计原则；H3 六段式、专属提示词结构、参数、生成约束及 QC 规则全部保留，归入 H3 MODEL ADAPTER。
 - 当前所有项目 PROFILE 默认选择 H3 Adapter（默认值，项目可显式改选并审批登记）。
```

## xiaoye-juzu-skill/skill.yaml

```diff
@@ -1,5 +1,5 @@
 name: xiaoye-juzu-skill
 title: 小也剧组skill
-description: 大模型拟人化剧组短剧（《今晚必须交片》）全流程：Kimi编剧GLM统筹Gemini审片WorkBuddy评审、人物图与三视图角色卡、完整资料包、H3六段式提示词、开机验收卡与防崩规则。
+description: 通用短剧生产剧组Skill（CORE）：剧本锁定、资产管理、镜头生产、质量控制、审批与版本治理，跨题材跨项目；特定题材/班底/风格/工具在PROJECT PROFILE定义，模型专属编译在MODEL ADAPTER（当前默认H3）。
 category: Creation
 include_in_prompt: false
```

## cinematic-director/SKILL.md

```diff
@@ -1,5 +1,5 @@
-> 【R06.8 PROPOSED 修订稿 · 未批准 · 不覆盖正式版】
-> 四层架构CORE/PROJECT PROFILE/EPISODE-SHOT/MODEL ADAPTER；G0-G4唯一定义在剧组Skill §45.1，本Skill只同步接口。通用镜头动作描述为CORE，H3六段式为MODEL ADAPTER。CORE版本：V1.0.0-RC（基线R06.8.3），批准后绑定SHA。数值属PROFILE EXPERIMENTAL。三指标独立验收：结构通用性/Agent执行一致性/成片实现可靠性。
+> 【V1.0.1 PROPOSED 清理版 · 基于双Skill套装 V1.0.0 RELEASED / CONTROLLED PILOT（发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586）· 仅横幅/版本/元数据清理 · 非量产 · 未替换在用版 · NOT_INTEGRATED 保留】
+> 四层架构CORE/PROJECT PROFILE/EPISODE-SHOT/MODEL ADAPTER；G0-G4唯一定义在剧组Skill §45.1，本Skill只同步接口。通用镜头动作描述为CORE，H3六段式为MODEL ADAPTER。CORE版本：V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586，NOT_INTEGRATED 保留；本副本为 V1.0.1 PROPOSED 清理版，非量产、未替换在用版）。数值属PROFILE EXPERIMENTAL。三指标独立验收：结构通用性/Agent执行一致性/成片实现可靠性。
 ---
 name: cinematic-director
 description: >
@@ -13,7 +13,7 @@
 # 导演 Skill（CINEMATIC DIRECTOR PRO）
 
 **中文名:** 导演skill（2027-01-01 甲方爸爸定名；技术ID cinematic-director 不变，防加载失效）  
-**Version:** 2.0.3（GPT最终审查整改:工作流编号与canonical 1-9对齐连续）（1.1.0保留于CHANGELOG/versions）（历史版本见CHANGELOG）  
+**Version:** 2.0.3（导演内部技术版本，与双Skill套装版本 V1.0.0 为不同维度：套装 V1.0.0 RELEASED / CONTROLLED PILOT，本副本 V1.0.1 PROPOSED 清理版非量产）（GPT最终审查整改:工作流编号与canonical 1-9对齐连续）（1.1.0保留于CHANGELOG/versions）（历史版本见CHANGELOG）  
 **Mode:** Adaptive  
 **Host:** Muse Code / Agent Skills-compatible  
 **Role:** Director + Director of Photography (DP) + Previsualization Supervisor  
@@ -258,7 +258,7 @@
   name failure module and next single variable. Professional prompt wording
   never proves the video passes.
 
-## R05架构条款【PROPOSED·CORE】
+## R05架构条款【CORE】〔V1.0.0发布时状态注记：原标注「【PROPOSED·CORE】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 - 反应信息可读三选一（同框可读/Insert/独立反应镜）登记，不强制独立Reaction镜。
 - 表演可读性：面部信息镜触发可读检验，数值阈值属PROFILE EXPERIMENTAL；远景可承担身体与空间叙事，无绝对禁令。
 - 特殊运镜（移焦/MOVE/COMPOUND）独立登记+单镜先验，写进提示词不算通过。
@@ -266,7 +266,7 @@
 - 证据制QC：导演判设计实现，制作人判审美与最终批准，P0不豁免。
 - CORE/PROFILE冲突：CORE硬规则优先，PROFILE只能收紧并审批登记。
 
-## R06 生产环境约束【PROPOSED】
+## R06 生产环境约束〔V1.0.0发布时状态注记：原标注「【PROPOSED】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 - 当前全部视频生成采用本地工作站 MiniMax H3，H3 是当前正式生产环境默认模型；通用化不删除、不弱化 H3 工作流。
 - Universal CORE 保留模型无关导演设计原则；H3 六段式、专属提示词结构、参数、生成约束及 QC 规则全部保留，归入 H3 MODEL ADAPTER。
 - 当前所有项目 PROFILE 默认选择 H3 Adapter（默认值，项目可显式改选并审批登记）。
@@ -276,6 +276,6 @@
 - 喜剧 0.4–0.8 秒停顿从通用 CORE 清除，放入条件启用的喜剧模块：仅 PROFILE 启用喜剧模块时作为模块默认参考值逐段登记、可按节拍调整，非喜剧项目不适用。
 验收：当前 H3 项目可完整执行原有 H3 生成工作流；非喜剧项目不被强加喜剧机制；未来换模型不需修改通用 CORE。
 
-## D08适配接口（历史R06.1提出，现行）【PROPOSED】
+## D08适配接口（历史R06.1提出，现行）〔V1.0.0发布时状态注记：原标注「【PROPOSED】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 工作流第8步为 PROFILE-selected MODEL ADAPTER。D08先生成通用镜头卡，再由所选Adapter编译；当前H3 PROFILE默认输出完整六段式H3 Prompt Pack，六段式/350–500词/VOICE_LOCK/music N/A/专属QC完整保留。通用D08验收与模型专属检查分开；非H3项目不要求通过Parent H3 rules。未来模型新增独立Adapter，不修改Universal CORE。喜剧停顿只在PROFILE启用喜剧模块后生效，0.4–0.8s为模块参考值非硬阈值，悬疑/科幻/情感不自动继承。
-四层统一：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER；CORE版本：V1.0.0-RC（基线R06.8.3）批准后SHA绑定，PROFILE登记版本/审批/继承，冲突CORE优先PROFILE只能收紧。
+四层统一：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER；CORE版本：V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586，NOT_INTEGRATED 保留），PROFILE登记版本/审批/继承，冲突CORE优先PROFILE只能收紧。
```

## cinematic-director/CHANGELOG.md

```diff
@@ -1,4 +1,4 @@
-## PROPOSED-R06.8.3（未批准冻结）
+## R06.8.3〔V1.0.0发布时状态注记：原标注「PROPOSED-R06.8.3（未批准冻结）」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕
 - SKILL.md入包；工作流第8步PROFILE-selected Adapter；门禁fail-closed；MANIFEST同步；审批编号对齐§45.1；版本声明统一。正式版仍2.0.3。
 
 ## 2.0.2 — 2027-01-01 最终校正
```

