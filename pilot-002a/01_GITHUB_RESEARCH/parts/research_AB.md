# PILOT-002A GitHub Skill 研究 A/B（只研究，不安装、不复制整份 Skill）

- 研究日期：2027-01-02
- 方法：GitHub 连接器 `get_file_contents` / `list_commits` / `search_repositories` 读取仓库文件；对照基线为本地两套 Skill 实际文件。未安装、未复制任何整份 Skill 到工作区（临时阅读副本在 /tmp，研究结束即弃）。
- 对照基线（实读）：`~/workspace/custom-skills/cinematic-director/SKILL.md`（281 行）+ `references/` 21 个文件清单及标题（decision-engine / camera-movement / continuity / h3-adapter / lens-composition / blocking / performance-director / editing-director / editing-sound / lighting-color / qc-repair / action-director / coverage-director / shot-language / comfyui-workflow / d11–d15 / source-integration）+ `templates/` D01–D15 等；`~/workspace/custom-skills/xiaoye-juzu-skill/SKILL.md`（698 行，`grep '^#'` 全章节）。另对关键词（锚图/身份串/ASL/运动预算/幂等/lineage/第三人/成本梯等）在两套 Skill 内做了 grep 核查，避免把已有当增量。
- 已知我方状态（任务给定）：四层架构 CORE/PROFILE/EPISODE-SHOT/ADAPTER、G0–G4 门禁、H3 六段式、镜头卡全字段、资产卡/连续性、失败归因、外部模型岗位表（调度协议弱，PILOT-001 原轮次 NOT_CALLED）、锚图无验收门、第三人身份区分弱。

## 总判断（一句话版）

- **A（film-production-skills）**：导演/制作**内容**比我们浅得多（每 Skill 约 2KB 骨架），但**七技能交接协议**（统一信封 + 状态机 + lineage + 诊断 + 可续跑）正是我们调度协议弱、NOT_CALLED 的对症药——值得吸收的是协议层，不是七个 Skill 本身。
- **B（DirectorSKILL）**：摄影指导/剪辑指导/视觉预演**主体我们已覆盖**（blocking/lens/lighting/editing/qc 都有对应文件），但有四块真增量：①关键帧硬门+验收清单（补我方"锚图无验收门"）②身份串契约（补"第三人身份区分弱"）③难度评分+运动预算双评分与重试经济学 ④剪辑节奏数学（ASL/ handles /硬切协议）。44 导演风格库与 19 类型 playbook 不建议整包吸收。

---

## A. zhangzhangco/film-production-skills

https://github.com/zhangzhangco/film-production-skills

### A1 结构与文件清单证据（实际读了哪些）

根目录：`.claude-plugin/` `.codex-plugin/` `.github/` `AGENTS.md`(549B) `CHANGELOG.md`(1732B) `CONTRIBUTING.md` `LICENSE`(1069B) `README.md`(16780B) `README.zh-CN.md`(16084B) `SECURITY.md` `docs/` `schemas/` `scripts/` `skills/` `tests/` `workflow.yaml`(965B)。

实际全文读取：
- `README.zh-CN.md`、`CHANGELOG.md`、`LICENSE`、`workflow.yaml`、`docs/contract.md`、`AGENTS.md`
- 七个 Skill 全部 `SKILL.md`：`skills/structure-screenplay/`(2344B) `shape-story-blueprint/`(2053B) `design-production-assets/`(2010B) `plan-camera-shots/`(1983B) `compile-generation-prompts/`(2789B) `execute-media-generation/`(2541B) `review-and-assemble/`(2347B)
- 七个 `skills/*/references/field-guide.md`（579–1305B）
- 七组 `skills/*/schemas/input.schema.json` + `output.schema.json`（字段结构解析）
- `schemas/common/` 五件：`diagnostic.schema.json` `handoff.schema.json` `lineage.schema.json` `request-envelope.schema.json` `result-envelope.schema.json`
- `scripts/validate_artifact.py`(5397B，前段+结构)、`scripts/validate_repo.py`(8129B，函数结构)、`tests/test_repository.py`(4785B，测试清单)
- 目录清单：`skills/*/{references,schemas,agents}`（每 Skill 仅 1 个 field-guide + 2 个 schema + `agents/openai.yaml`）

未读（不影响判断）：`README.md` 英文版（与中文版对应）、`CONTRIBUTING.md`/`SECURITY.md`、`.claude-plugin/plugin.json`、`.codex-plugin/plugin.json`、各 `agents/openai.yaml` 内容。无 NOT_ACCESSIBLE 项，全部文件经连接器可读。

结构要点：七阶段流水线 剧本拆解→故事蓝图→资产设计→镜头规划→提示词编译→生成执行→审查组装；每 Skill 独立可装、靠统一数据契约串联；模型无关，共享中间数据不含厂商私有参数；`workflow.yaml` 声明每阶段 requires/produces 产物名（如 `screenplay-structure`→`generation-package`→`generated-media`→`timeline/export-manifest`）。

### A2 LICENSE 与兼容性

- **MIT**（Copyright (c) 2026 zhangzhangco），标准文本。
- 兼容性：借鉴协议思想/字段设计无障碍；若将来逐字摘录其 schema/文本进我方 Skill，须保留版权与许可声明。仓库自述只含指令/Schema/本地校验脚本，不含凭证、不自动调用外部生成服务——与我方安全边界不冲突。

### A3 版本/更新活跃度

- 创建 2026-07-30，**全部 3 个 commit 都在 2026-07-30 同一天**（list_commits 实查：`47b2a6a` / `aa92815` / `eed6875`），此后无新 commit（search_repositories 的 updated_at 2026-12-18 为仓库元数据更新，非代码推送）。
- 版本 v0.1.0→v0.2.0→v0.3.0 同日连发（CHANGELOG），contract_version 1.0.0；11 stars / 0 forks / 0 open issues。
- 判断：**一次性发布的契约骨架，未经长期实战迭代**；协议设计完整但内容深度与实证都薄。吸收时按"借协议、不依赖其维护"处理。

### A4 逐能力对照表

| 候选能力 | 来源文件 | 我们已有/部分/没有 | 实际差距 | 不吸收/借鉴/提案 |
|---|---|---|---|---|
| 统一请求/结果信封（contract_version/request_id/project/payload/options/resume；结果含 skill/skill_version/status/data/diagnostics/lineage/handoff） | `docs/contract.md`、`schemas/common/request-envelope.schema.json`、`result-envelope.schema.json` | **没有**（grep lineage/handoff/diagnostic 均无；我方靠文档约定+岗位表，无机器可校验信封） | 这是 PILOT-001 NOT_CALLED 的直接对症项：外部模型/子任务调用没有统一入参出参、状态与证据链 | **提案（核心吸收）**：给剧组外部模型调度加一层薄信封，不必照搬字段名，但 status/diagnostics/lineage/handoff 四件套要齐 |
| 四态状态机 completed/partial/failed/blocked + 语义定义（partial=可用但缺非致命项；blocked=缺必需输入未开工） | `docs/contract.md`、README 状态表 | **部分**（我方有 G0–G4 门禁与 PARTIAL 结论用语，但无跨阶段统一状态语义，partial 产物能否续跑无规则） | 我方"部分完成"靠人工判断，缺"保留已完成阶段、指定 ID 重试"的续跑语义 | **提案**：状态四态+partial 续跑规则并入调度协议 |
| lineage 证据链（inputs: artifact_type/id/producer/version/checksum；source_refs: source_id/range） | `schemas/common/lineage.schema.json` | **没有**（我方有 SHA 登记与资料包，但无统一 lineage 结构贯穿阶段） | 出问题时回查上游证据靠翻文档 | **借鉴**：在信封层加 lineage，复用我方已有 SHA |
| 结构化诊断 diagnostics（code 小写连字符/severity info-warning-error/message/path/related_ids） | `schemas/common/diagnostic.schema.json` | **部分**（我方有失败码 §44.5/DIR/CAM 等，但诊断不随产物结构化传递） | 警告/阻塞项散在评审文本里，下游无法机检 | **借鉴**：诊断随信封走，code 复用我方失败码 |
| handoff 声明（artifacts[{type,id,schema}] / ready_for[] / blocked_by[]） | `schemas/common/handoff.schema.json`、`workflow.yaml` | **没有** | 下游"能接什么、被什么卡住"无显式声明，靠人读 | **提案**：ready_for/blocked_by 是调度器决定下一步调谁的最小信息 |
| resume/checkpoint/retry_ids（保留 request_id 与稳定业务 ID，不重编号） | request-envelope schema、各 SKILL.md | **部分**（我方编号规范 §43.8 有"只增不改旧号"，但无 checkpoint/retry_ids 机制） | 指定镜重试靠人工点名，无协议字段 | **借鉴**：retry_ids 与我方镜号体系天然兼容 |
| 剧本拆解：场景/叙事单元/节拍+稳定 ID+来源范围（行/段/字符偏移）、制作事实分 explicit/inferred/unknown+置信度、节奏曲线 | `skills/structure-screenplay/SKILL.md`+field-guide | **部分**（我方剧本/节拍/台词锁定更深，但"每节拍挂来源范围、事实分三级"未成强制字段） | 我方拆解结果与原文的逐条溯源弱 | **借鉴**：事实三级标注+来源范围，进剧组剧本环节，不必新设 Skill |
| 故事蓝图：约束来源四分 provided/derived/proposed/unknown、叙事节点映射回上游 ID、不强套公式 | `skills/shape-story-blueprint/` | **部分**（我方有导演书/情绪节拍 D01–D03，但约束来源标注无） | "哪些是定的、哪些是猜的"在交接时丢失 | **借鉴**：四分标注法，成本极低 |
| 资产设计：身份锚点 vs 允许变化项分离（同一属性不许两边都放）、变体须挂父资产+理由、覆盖报告（referenced/covered/missing/ambiguous/unused）、别名合并须强证据 | `skills/design-production-assets/`+field-guide | **部分**（我方资产卡/三视图/连续性更实，但 coverage 五分类报告与"锚点/变化项互斥"未明文） | 资产缺失/歧义/未用无系统盘点；第三人身份弱与此相关 | **借鉴**：coverage 报告+互斥规则；与 B 的身份串合并考虑 |
| 镜头规划：空间基线、连续性规则、段首态/动作路径/尾态、时长三策略 exact/bounded/editorial、预检 blocking 清单 | `skills/plan-camera-shots/`+field-guide | **已有且更深**（director blocking/continuity/coverage/d12 + 镜头卡全字段） | 仅"时长策略三分类"是我方未显式命名的 | **不吸收**（时长三策略可作术语借鉴，一行带过） |
| 提示词编译：语义 IR 冻结事实、静态分镜帧与动态视频指令分离、provider capability profile 匹配（模式/参考图角色/首尾帧/多参考/时长/画幅逐项核对，不支持项返回结构化 incompatibility+safe alternatives，禁止静默丢弃或把尾帧降格为普通参考图） | `skills/compile-generation-prompts/`+field-guide（v0.3.0 新增） | **部分**（我方 H3 六段式+ADAPTER 层更深，但"能力画像作为契约、逐项不匹配报告+替代方案"未成协议；GEN-01 只有一句"能力未验证"） | 换模型/云端工具时能力核对靠经验，静默降格风险真实存在 | **提案**：capability profile + mismatch 报告进 ADAPTER 层，是 A 第二有价值项 |
| 生成执行：幂等键、任务状态机 queued/running/succeeded/failed/canceled/blocked（合法迁移表）、重试分类（传输/过载可重试；参数/不支持/鉴权/超支/内容策略不自动重试）、并发与硬成本上限、dry-run 不伪报、媒体落盘+checksum 后才算成功、成本记录（预估/实际/币种/计费单位） | `skills/execute-media-generation/`+field-guide | **没有/部分**（我方有 reroll 预算与云额度纪律，但无幂等/任务状态机/重试分类/成本硬上限的协议化表达；grep 幂等/idempot 无结果） | 云生成与工作站任务的去重、续跑、成本封顶靠人工 | **提案**：执行层协议值得吸收（尤其幂等键+重试分类+硬上限），与信封同批 |
| 审查组装：take 四态 selected/rejected/revision-needed/unreviewed（不从文件存在推断批准）、主/备 take、非破坏性时间线（source in/out、gap 显式保留不静默闭合）、blocking QC 不过不许宣称导出就绪 | `skills/review-and-assemble/`+field-guide | **部分**（我方 QC/失败归因更深，但 take 决策四态与"gap 显式"未协议化） | 选片决定与时间线缺口靠剪辑者记忆 | **借鉴**：take 四态+gap 显式，进 G4/剪辑交接 |
| 校验脚本：validate_artifact（信封+必填字段机检）、validate_repo（frontmatter/schema $ref/占位文本）、tests | `scripts/`、`tests/test_repository.py` | **部分**（我方有开机门/机检概念与部分脚本，但交接产物无统一 validator） | 协议若无校验器会退化成文档约定 | **借鉴**：吸收协议时同步配一个我方版 validator（自写，不复制其代码亦可） |
| 七 Skill 拆分本身（每阶段独立 Skill、独立安装） | 全仓结构 | — | 我方双 Skill（导演+剧组）已定型且经 R06 审计，拆成七个会打碎四层架构与门禁 | **不吸收**：只取协议层，阶段映射到我方现有环节 |

### A5 交接协议增量判断（重点问题）

**值得吸收，且是 A 唯一值得整层吸收的东西。** 理由：我方已知短板"外部模型岗位表有、调度协议弱、PILOT-001 原轮次 NOT_CALLED"本质是缺机器可判的交接契约——调谁、给什么、回来什么状态、被什么卡住、证据在哪。A 的信封（status/diagnostics/lineage/handoff）+ workflow.yaml 的 requires/produces + resume/retry_ids 正好补这一层，且与我方四层架构不冲突（它管"阶段之间怎么交"，我方 CORE/PROFILE/ADAPTER 管"内容怎么定"）。但须薄吸收：字段按我方镜号/SHA/失败码体系改名复用，不引入七个新 Skill、不引入其浅层导演内容；同时配 validator，否则重蹈"文档约定无人执行"。

### A6 明确不吸收项及理由

- 七 Skill 拆分与各 SKILL.md 内容：深度远低于我方（每件约 2KB 骨架 vs 我方 references 单件 1–5.5KB 且有 EP06 实证），装了只会多一层路由冲突。
- `agents/openai.yaml`、Codex/Claude 插件清单、skills.sh 安装方式：平台分发件，与我方 Muse 环境无关。
- 其 ID 前缀体系（scn/unt/bea/chr/loc/prp/seg）：我方已有编号规范 §43.8，另起一套制造映射成本。
- 模型无关到"不写任何模型参数"的极端：我方 PROFILE 默认 H3 且六段式已定版，ADAPTER 层正是放模型参数的地方，不退回纯语义层。

---

## B. wuwangzhang1216/DirectorSKILL

https://github.com/wuwangzhang1216/DirectorSKILL （此前已调研为免费 MIT 首选、用户未批准摘装；本轮只研究，未安装）

### B1 结构与文件清单证据（实际读了哪些）

根目录：`.github/` `CHANGELOG.md`(24500B) `CONTRIBUTING.md`(23589B) `LICENSE`(1069B) `README.md`(43065B) `SKILL.md`(32308B) `assets/`(8 模板) `evals/` `references/`(13 md + director-registry.yaml + director_styles/ 44 导演模块+2) `scripts/`(2)。

实际读取：
- `SKILL.md` 全文（420 行：路由表 A–J 模式、13 步流水线、11 条硬规则、S1–S4 提示词形状、成本梯、self-check）
- `LICENSE` 全文、`CHANGELOG.md`（v3.0.0/v2.1.0 全文，v2.0.0 起标题级）
- `references/` 13 个 md 全部标题结构 + 深读：`production-workflow.md` 全文（238 行）、`continuity-bible.md` 前 160 行（15 轴+身份串契约+角色 schema）、`editing-and-assembly.md` 前 165 行（ASL 数学/handles/切点分类/转场工程）、`sound-and-dialogue.md` 说话人标注段（167–245 行）、`image-model-adapters.md` §9 关键帧 QC 门
- `assets/qc-checklist.md` 全文（Gate1/2/3 加权评分+blockers）、`assets/keyframe-prompt-template.md` 尾部 pre-video 验收清单；其余 6 个 assets 标题结构
- `evals/run.md` 前 60 行（行为契约跑法）、`scripts/validate_skill.py`/`build_registry.py` 函数结构
- `references/director_styles/` 仅目录清单（44 模块+README+example_comparisons，未逐个深读）；`evals/evals.json`(105488B) 未读内容，仅知 81 cases（CHANGELOG）；`README.md` 已取回未逐段读（内容与 SKILL/CHANGELOG 重叠）。无 NOT_ACCESSIBLE 项。

结构要点：单 Skill 名 `cinematic-director`（**与我方导演 Skill 同名**，整装必冲突）；SKILL.md 只做路由+流水线，深度在 references 按需加载（明确要求"读索引+一节就停"，防上下文膨胀）；assets 为可填模板；scripts 做 registry 生成与一致性校验；evals 为行为断言集。

### B2 LICENSE 与兼容性

- **MIT**（Copyright (c) 2026 wangzhang-wu），SKILL.md frontmatter 亦声明 license: MIT（v2.1.0 修复了 LICENSE 曾附加非 MIT 限制的问题，CHANGELOG 有记录，现为纯 MIT）。
- 兼容性：摘句/借方法无障碍；逐字摘录段落进我方 Skill 须保留版权声明。内容含 44 位真实导演风格模块——其自述"只教方法、不复制具体镜头/台词/角色"，我方若借鉴须守同一边界。

### B3 版本/更新活跃度

- 创建 2026-05-25；v1.0.0(2026-05-25)→v2.0.0(2026-07-27 深度版)→v2.1.0(2026-08-27 对抗审计修复版)→**v3.0.0(2026-12-23，44 导演+开放标准打包)**；最近 commit 2026-12-24（`dbe209a`），距今约一周，仍在维护。
- 606 stars / 98 forks / 2 open issues。CHANGELOG 显示其经历过完整的自审计-修复循环（frontmatter 失效、SKILL 与 owner 文件四处矛盾、身份串自违配方等都被抓出修复）——工程纪律与我方 R03–R06 审计文化同类，可信度高于 A。

### B4 逐能力对照表

| 候选能力 | 来源文件 | 我们已有/部分/没有 | 实际差距 | 不吸收/借鉴/提案 |
|---|---|---|---|---|
| 导演手册/13 步流水线/模式路由 A–J/响应规模上限（小问不给大包） | `SKILL.md` | **已有**（我方导演 Skill workflow+output contract+D01–D15；响应规模我方靠人设"一次说全"，方向相反） | 路由表"读一节就停"的上下文纪律我方较弱（剧组 SKILL 698 行单文件） | **借鉴**：按需加载纪律；响应规模上限与我方用户偏好冲突，不吸收 |
| 镜头计划/覆盖/景别阶梯/30°规则/轴线几何 | `references/cinematic-language.md`(595行)、`assets/shot-plan-template.md` | **已有**（coverage-director/continuity/lens-composition/shot-language/d13） | B 的景别阶梯"相邻切两档、或一档+30°"表述更可机检 | **借鉴**：切点景别规则的量化表述 |
| Blocking：14 种站位型（桌对峙/接近/退却/平行走/环绕/楔形/屏障/门槛/墙/缩紧双人/转身揭示/梯子/钉住/穿过）、proxemics、power geometry、blocking notation、三人以上轴线 | `references/blocking-and-staging.md`(424行) | **部分**（我方 blocking.md 仅 2062B 骨架+d12；三人轴线我方 grep 无） | 站位型库与三人轴线是真空白，直接相关"第三人"场景 | **提案**：站位型库精选+三人轴线进 blocking 补强 |
| 关键帧策略+**硬门**：未批准关键帧不许花视频生成（两条豁免：标注 probe、无可辨人脸镜头）；批准须具名/版本/登记 approval log；身份类失败回关键帧不改运动提示词 | `references/production-workflow.md` hard gate、`SKILL.md` Step 8 | **没有**（任务给定"锚图无验收门"；我方 G2 关键帧审批是流程门，无"锚图验收标准+豁免边界+approval log"） | 这是 B 对我方最对症的一件 | **提案（核心吸收）**：锚图/关键帧验收门，豁免条款照此设防 |
| 关键帧验收清单：12 项理由版（身份串逐字/landmark 可见/服装道具状态/光源方向与影/光比/透视与焦段匹配/视线与安全区/panel job/解剖扫/年代扫/原生画幅/首尾帧翻页比对）+ 18 项 tick-box 版 | `references/image-model-adapters.md` §9、`assets/keyframe-prompt-template.md` 尾部 | **没有** | 我方关键帧靠目判，无逐项清单 | **提案**：与硬门同批，清单按 H3/竖屏裁剪 |
| **身份串契约**：30–50 词名词短语、逐字粘贴永不改写、配方计数审计（1–2 人口锚+2–3 面部结构+恰好 1 个可查 landmark+1 发型+1 服装锚置尾）、禁词表（情绪词/机位光线词/明星类比/年龄区间/年代词/否定指令/剧情变化项/第二人）、中英各冻一版不临场翻译 | `references/continuity-bible.md` identity string contract | **部分**（我方有 face-lock 特征描述法则，但无词数预算/配方计数/landmark 强制/逐字冻结纪律；grep 身份串无） | "第三人身份区分弱"正缺 landmark+逐字冻结；我方 face-lock 是生成时锁，身份串是跨镜防改写漂移，互补 | **提案（核心吸收）**：每角色一条冻结身份串进资产卡，第三人尤其强制 landmark |
| 连续性 15 轴清单（脸/发/服装逐层/道具/湿脏血/伤妆/光向/时段/天气/地理/屏幕方向/视线/机高/色板/镜头感，每轴给审查问题+最高风险情形）+ 状态变化台账+seed/参考登记 | `references/continuity-bible.md` | **部分**（我方 continuity.md 2305B+§44.4 台账，轴数与审查问题不如 B 细） | 逐轴审查问题可直接当 QC 表 | **借鉴**：15 轴并入我方连续性/QC，不另起 bible |
| 摄影指导：光源命名而非情绪、光比阶梯、key 方向、双人同框打光、practicals 目录、色彩命名/调色语言、光线连续性 | `references/lighting-and-color.md`(349行) | **部分**（我方 lighting-color.md 1574B 骨架+剧组光线方法卡；双人打光 grep 无专门段） | 双人打光与光比量化是增量；其余我方方法卡已覆盖 | **借鉴**：双人打光+光比表述，其余不搬 |
| 镜头/焦段心理、景深算术、rack focus、竖屏导演 | `references/cinematic-language.md` | **已有/部分**（lens-composition+d11–d15；竖屏我方 PROFILE 已有画幅纪律） | 景深算术我方无，但对 H3 生成实用性有限 | **不吸收**（竖屏安全区一条可借） |
| 声音：五层声轨（room tone/ambience/foley/spot/score）、连续声床作连续性胶水、声音透视表、静默工程、BPM→切长、**一镜一说话人+四资产正反打**（A说/A听/B说/B听，听镜生成最长作 flex 素材）、说话人标注=名+三锚+屏幕位置+显式否定、弃用画内对白阶梯、重叠靠剪辑 J-cut 制造 | `references/sound-and-dialogue.md`(364行)、`assets/sound-plan-template.md` | **部分**（我方 editing-sound+配乐章+VOICE_LOCK 更贴 H3，但五层/声床/四资产法未成文） | 四资产正反打与说话人标注对多人对白（第三人）直接有用；H3 同框多说话能力与 B 假设不同，须按 ADAPTER 改 | **借鉴**：五层+声床+说话人标注；四资产法作 PROFILE 可选策略 |
| 剪辑指导：**ASL 节奏数学**（按 register 的平均镜长表、目标时长→镜数程序、锚镜 2–3×/最短镜 0.25–0.5×/中位数低于均值分布）、**handles 预算**（生成=成片+1.5s×保留 take 数，对白 2.5s；快切贵在固定 handle；harvest 一条长镜采多碎片）、切点动机七分类、**硬切协议**（五项对齐+景别一项故意打破）、match cut 单载体、溶解长度语义、cutaway/空镜桥补丁、头尾盲剪 8f/12f、动作切重叠 1/6 钳制 2–8f | `references/editing-and-assembly.md`(263行)、`assets/edit-timeline-template.md` | **部分**（我方 editing-director 节奏/反应/喜剧停顿更贴短剧，但 ASL 数学/handles 预算/硬切协议 grep 均无） | 这是 B 第二大增量：把"节奏感"变成可算的预算，直接服务 EP 节奏问题 | **提案**：ASL 程序+handles 预算+硬切协议进 editing-director 补强（数值按竖屏短剧重标） |
| QC 三门加权评分：Gate1 生成前（≥80 才生成）/Gate2 单镜（80 用/65–79 剪辑救/<65 重生）/Gate3 序列（≥85 交付），blockers 独立于分数（82 分照样因六指毙掉）、四遍看法（原速/0.25×/静音/纯听） | `assets/qc-checklist.md` | **部分**（我方 P0/P1/P2+0–5 rubric+失败码已有，blocker 概念等价 P0；但无加权总分阈值与"生成前门"） | 生成前评分门与我方 G2/G3 可合并；加权分对我方目判文化是双刃 | **借鉴**：Gate1 生成前门+四遍看法；加权阈值只作参考不作硬门（防分数掩盖 P0，其 blockers 设计已防此点） |
| 失败诊断 F1–F19（症状→码索引、60 秒 triage、每码根因排序+before/after、prevention map 回流水线步、irreducible failures）+ **成本梯**（改提示词→改参数→重生→重建关键帧→video-to-video L4.5→重排镜→剪辑救→删镜）+ 三振规则（同镜三败改镜不改词） | `references/failure-modes.md`(594行)、`SKILL.md` Step 13 | **部分**（我方 §44.5 失败分类+DIR/CAM 码+单变量迭代已有；症状索引/成本梯/三振未成文） | 成本梯排序与"多症状先收齐码再修"是我方缺的决策纪律 | **借鉴**：成本梯+三振+多码收齐，与我方失败码映射后并入 qc-repair |
| **难度评分+运动预算双评分**：六维 0–3 共 0–18 绿/黄/红（接触 3+任一 3 直接红）、红镜拆/重排；运动预算（主体+机位+环境×时长倍率+修正项 vs 工具上限）；两分管不同域、严者胜、拆镜后双重评 | `references/production-workflow.md` rubric+crosswalk、`references/ai-video-tool-adapters.md` motion budget | **部分**（我方有"能力分级降级"一句+人数红线，无量化评分；grep 运动预算无） | 生成前量化预判是我方空白，能在 G1 就拦红镜 | **提案**：难度六维进 G1 镜头卡（按 H3 重标阈值），运动预算进 ADAPTER |
| 重试经济学与排序：按绿黄红的尝试数/墙钟/停损、probe 最难镜先行、锁角色→锁场景 plate→进度状态镜按故事序、batch vs serial 决策表、失败件保留+轴命名、review note（WORKED/BROKE/NEXT 一改）、handoff package 八件、客户三检查点 | `references/production-workflow.md` | **部分**（我方 reroll 预算 2 次后拆/停已有，但无分档预算/probe 先行/batch-serial 表） | probe 最难镜与 batch/serial 是可直接用的生产纪律 | **借鉴**：probe 先行+batch/serial+review note 格式 |
| 工具适配：能力优先、四提示词形状 S1–S4、video-to-video 第五控制面、12 家工具 family 块、控制面矩阵、能力快照日期 | `references/ai-video-tool-adapters.md`(527行)、`image-model-adapters.md` | **部分**（我方 ADAPTER 层+H3 深挖，但跨工具矩阵无；B 无 H3 专门块，Hailuo/MiniMax 块与 H3 关系未核） | 与 A 的 capability profile 同题，B 给内容、A 给协议 | **借鉴**：控制面清单作 ADAPTER 新模型接入检查表；工具细节时效短，不整搬 |
| 提示词词库：动词银行、替换表（情绪词→可观察行为）、负面词库按失败类、EN↔中文 craft 术语表、token 经济 | `references/prompt-lexicon.md`(602行) | **部分**（我方 H3 英文纯化+方法卡，但无系统词库） | EN↔中文术语表对双语提示词有用 | **借鉴**：术语表与替换表精选，不整库搬入（上下文成本） |
| 类型 playbook 19 类 + tone dial | `references/genre-playbooks.md`(407行) | **部分**（我方按 PROFILE 题材模块，如喜剧停顿） | 我方短剧题材窄，19 类大半用不上 | **不吸收**（喜剧/竖屏两节已有对应经验） |
| 44 导演风格模块+registry 路由+风格参数 YAML 覆盖 Step5/7/8/10 | `references/director_styles/`、`director-registry.yaml` | **没有** | 风格透镜与我方"参考片逐帧学习+PROFILE"路线不同；整包 44×~17KB 上下文与维护成本高，且有名人风格模仿边界 | **不吸收**整包；registry"索引一行+按需载一文件"的路由法可借鉴到我方方法卡 |
| 产品/微距 | `references/product-and-macro.md` | **没有** | 与短剧主线无关 | **不吸收** |
| evals 行为契约：81 cases、断言可从回复文本机检、ship bar 92%、hard-fail 集、生成与评分分离 | `evals/run.md`、`evals/evals.json` | **部分**（我方 director evals/acceptance 已有，PILOT-001 盲测在做） | "断言只查文本、loads 不评分"的防自欺设计值得学 | **借鉴**：eval 设计原则进我方盲测 |
| 一致性校验脚本（frontmatter 限额/registry 新鲜度/模块结构/eval 引用/内链，CI 跑） | `scripts/validate_skill.py` | **部分** | 与 A 的 validator 同题 | **借鉴**：自写我方版 |

### B5 摄影/剪辑/视觉预演增量判断（重点问题）

- **摄影指导**：主体已覆盖（lens/lighting/camera-movement/d11/d14/d15），真增量只有双人同框打光、光比量化表述、景别阶梯切点规则——借鉴级，不需新模块。
- **剪辑指导**：我方 editing-director 强在短剧节奏经验（反应镜/喜剧停顿/L-J cut），B 强在**可计算的预算层**（ASL 程序、handles/harvest、硬切协议、盲剪帧数）——提案级增量，补上后剪辑从经验判断变预算+经验双轨。
- **视觉预演（previs）**：B 的预演=关键帧硬门+验收清单+难度评分+probe 先行，这正是我方"锚图无验收门"的缺口——**B 的最大价值在此**，提案级。另身份串契约补"第三人身份区分弱"，与预演同批吸收性价比最高。

### B6 明确不吸收项及理由

- 整装 Skill：与我方导演 Skill **同名 `cinematic-director`**，且用户此前未批准摘装；其 13 步与我方 G0–G4/四层架构重复建设。
- 44 导演风格库：上下文/维护成本高、与参考片学习路线重叠、名人风格边界风险；只借 registry 路由法。
- 19 类型 playbook、产品微距、12 家工具细节块：与当前短剧+H3 主线无关或时效短，整搬稀释上下文（B 自己也警告全读浪费）。
- 响应规模上限（小问只给小答）：与用户"一次把话说全"的明确偏好冲突。
- 加权 QC 分数作硬门：我方 P0 否决+目判已定版，分数只作参考，防"82 分放行六指"类误判（B 用 blockers 防，我方用 P0 防，等价）。

---

## 两仓合并建议（供 PILOT-002A 汇总拍板，本子任务不执行）

1. **协议层（A）**：薄信封 status/diagnostics/lineage/handoff + retry_ids + capability profile/mismatch + 执行幂等/重试分类/成本硬上限，配自写 validator——治 NOT_CALLED 与调度弱。
2. **预演门（B）**：关键帧硬门+验收清单+approval log、身份串契约（landmark 强制）、难度六维评分——治锚图无门与第三人身份弱。
3. **剪辑预算（B）**：ASL 程序+handles/harvest+硬切协议，数值按竖屏短剧/H3 重标后进 editing-director。
4. 其余皆为借鉴级术语/清单精选；两仓均 MIT，逐字摘录须保留版权声明，方法借鉴无此负担。均不整装、不复制整份 Skill。
