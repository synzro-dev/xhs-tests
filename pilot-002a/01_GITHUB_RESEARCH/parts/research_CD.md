# PILOT-002A GitHub Skill 研究 — C / D 两仓库（只研究，不安装、不复制整份 Skill）

研究日期：2027-01-02。方法：GitHub 连接器 `get_file_contents` 列目录 + `browser.open` 读 raw 文件与仓库页 + `list_commits`。连接器读单个文件只回 "successfully downloaded text file (SHA…)" 不给正文，故正文一律以 raw 链接（commit 锁定）为准，下表路径均为实际读过正文者；仅列过目录未读正文的单独标注。

对照基线（已实读）：`~/workspace/custom-skills/cinematic-director/SKILL.md`（281 行）+ references/ 21 份清单（重点实读 `lighting-color.md`、`editing-director.md`，grep 全 references/templates 的 color/导出/LUFS/EDL）+ templates D01–D15；`~/workspace/custom-skills/xiaoye-juzu-skill/SKILL.md`（698 行，grep 全部章节标题 + 实读 §1 岗位表、§44.7–44.9、§45.1 及响度/导出/调色相关行）。基线事实：四层架构 CORE/PROFILE/EPISODE-SHOT/ADAPTER、G0–G4 门禁（§45.1 唯一定义）、H3 六段式、镜头卡全字段、资产卡/连续性、失败归因（§44.5 失败码+§44.6 单变量记录）、外部模型岗位表（§1，调度协议弱；PILOT-001 原轮次核心岗位 NOT_CALLED、补测 9 次真调用有增值——此为任务给定事实，本研究未复核 PILOT-001 原始记录）、色彩仅 `lighting-color.md` + COLOR_LOCK/冷白锁无 Color Script 形态、剪辑有 `editing-director.md`（生成前剪辑设计）+ §44.7 声音剪辑验收 + §43.9 五表单含最终交付验收表，但无 Cut List / Export Checklist 形态。

---

## C. Benitoow/cinema-skills

仓库：https://github.com/Benitoow/cinema-skills ｜ 当前 commit `b3d96caaf90729f086ce8bfa96654f40fd98e4e5`

### 实际读了哪些文件

正文已读（raw，commit 锁定）：
- `README.md`
- `LICENSE`
- `skills/shot-list/SKILL.md`（2,703 B）
- `skills/scene-breakdown/SKILL.md`（2,249 B）
- `skills/color-script/SKILL.md`（2,839 B）
- `skills/cut-list/SKILL.md`（2,964 B）
- `skills/export-checklist/SKILL.md`（4,143 B）
- 仓库页（元数据：stars/forks/commits/releases/created）+ `list_commits`（2 条）

仅列目录未读正文：`docs/`（copy-paste-prompts.md 2,755 B、demo.gif、social-preview.png）、`.claude-plugin/`（marketplace.json、plugin.json）。无 references/、无脚本、无测试——每个 skill 就是单个 SKILL.md（约 90–114 行），README 明言 "No framework. No dependencies. Just SKILL.md files."

### LICENSE 与兼容性

MIT，Copyright (c) 2026 Benjamin Leleu；五个 SKILL.md frontmatter 均标 `license: MIT`、`version: "1.0.0"`。兼容性：MIT 允许借鉴/改写并入自有 Skill，保留版权声明即可；本研究只借鉴结构与字段、不复制整份文本，合规无障碍。格式为 Agent Skills（SKILL.md frontmatter name/description），与我们的 Skill 形态同族，无格式冲突；但它是面向真人实拍/剪辑的通用文档生成器，无门禁、无资产锁、无模型适配层，直接并入会与四层架构重复定义，只能摘字段进现有 D 链。

### 版本 / 更新

- 创建 2026-10-04；共 2 commits（同日：v1.0.0 首发 + README 可发现性改进），此后无更新（截至 2027-01-02 研究时点，约 3 个月未动）。
- 仓库页显示 Releases 1 / Tags 1、Stars 8、Forks 1；连接器 `list_releases` 未返回正文（空输出），release 细节记 NOT_ACCESSIBLE（不影响判断：版本即 v1.0.0）。
- 成熟度判断：单作者一次性发布、零迭代、零实测反馈沉淀。内容是行业常识的整齐封装，不是被生产验证过的方法论；价值在「字段清单的完整性」而非深度。

### 逐能力对照表

| 候选能力 | 来源文件 | 已有/部分/没有 | 实际差距 | 不吸收/借鉴/提案 |
|---|---|---|---|---|
| Shot List：beat→景别/角度/运动/镜头/时长表 + must-get 3 镜 + 时间不够先砍什么 | skills/shot-list/SKILL.md | 已有（更强） | 我们 D05 镜头设计表 + 镜头卡全字段 + D11 运镜决策 + D06 例外登记远超其 9 列；它独有的是「must-get 3 镜 / if time runs out 砍单」两个收尾字段，我们无对应显式字段（砍镜靠临场） | 借鉴（小）：D05 尾部加 must-get/可砍优先级两字段即可，不提案新文件 |
| Scene Breakdown：场次表（slug/演员/道具服装/声音/VFX/灯光/复杂度 L-M-H）+ 隐藏成本 + 按地点灯光分组拍摄顺序 + prep list | skills/scene-breakdown/SKILL.md | 部分 | 我们有资产卡/连续性/开机验收卡/§44.8 知识状态，但无「逐场复杂度评级 + 隐藏成本清单 + 拍摄（生成）顺序分组」这一制片向形态；AI 生成语境下「拍摄顺序」对应生成批次顺序（同场景/同光批量生成省抽卡），我们未显式登记 | 借鉴：复杂度评级+隐藏成本（夜景/群演/动物/特效=高失败率镜）可并入开机验收卡或 D04；不单独建 skill |
| Color Script：逐 beat 情绪→主色/点缀/对比/饱和/hex 色板 3–5/调色方向 + motif 色彩母题演进 + 连续性警告 + Resolve 节点序 | skills/color-script/SKILL.md | 部分（差距最实） | 我们 `lighting-color.md` 是逐 setup 的光色原则（光源动机/色温关系/主辅点缀/肤色保护/禁漂移/COLOR_LOCK），D03 有灯光色温连续性、D15 验色彩倾向、剧组 §方法卡有 HEX 3-5 色/场与参数化调色——但没有「整集逐 beat 的色彩弧线表」：情绪节拍与主色/对比/饱和的映射、motif 色如何开场埋点→高潮变形→结尾回收、逐段 grade direction（阴影偏色/高光偏色/黑位抬升等相对 moves）。现有 COLOR_LOCK 是「锁住不变」，Color Script 是「有计划地变」，两者互补不冲突 | **提案**（见下增量判断） |
| Cut List：结构（hook/build/payoff，竖屏 hook 1–2s）+ 时长数学（总长 vs 目标 delta）+ 逐剪 in/out/时长/目的/转场/音频表 + pacing notes + trim candidates 有序砍单（含每刀代价）+ 可选 CMX3600 EDL | skills/cut-list/SKILL.md | 部分 | 我们 `editing-director.md` 是生成前剪辑设计（切点原因/反应时长/L-J cut/喜剧停顿/景别节奏，深度远超它），§44.7 是成片验收；缺的是成片拼装阶段的执行形态：①时长数学显式对账（现靠镜长登记与整集复核，无「总长-目标-delta+砍单」一表）；②trim candidates 有序清单+每刀代价；③in/out 时间码表（我们以镜号+预计时长登记，无 HH:MM:SS:FF 级 in/out）；④EDL 导出（我们剪辑在本地工具链，无 EDL 需求证据） | **提案**（部分，见下）：借时长数学+trim 砍单形态；EDL 不吸收 |
| Export Checklist：通用 QC（画面/帧率分辨率/色彩空间/音频/响度 -14 LUFS·-1 dBTP/字幕安全区/版权）+ 分目的地设置表（YouTube/竖屏 1080×1920/影展 ProRes/客户/归档）+ top 3 risks + 核对平台现行规格 | skills/export-checklist/SKILL.md | 部分 | 我们有 §43.9 最终交付验收表（剧本锁定/画面/声音/字幕/连续性/版权/导出/归档/验收人）+ §44.7 响度口径 -15±1 LUFS、真峰 ≤-2 dBTP（比它更严且已定版，不可被其 -14/-1 覆盖）+ §10.5 响度验收；缺：①分目的地导出参数表（快手/抖音/B站/小红书各一份：分辨率/码率/字幕安全区/UI 遮挡区）；②「本次交付 top 3 risks」显式字段；③黑闪/杂帧/离线素材/单声道误出等渲染事故清单的逐项勾选形态；④「平台规格会变、导出前核对现行规格」的提醒条款 | **提案**（见下）：以 G4 发布门附件形态补分平台参数+top3 risks；响度数值不吸收（守自有口径） |
| 设计原则：Never invent（只用给定文本、缺了就问）/ 工作文档非散文（表/清单/时间码）/ 诚实标注 limits（镜头/响度/平台规格只是起点须核对） | README.md + 各 SKILL.md Rules | 已有（更强） | 我们有锁稿台词、不冒充调用、P0 否决、假设登记等更硬版本；其「taste vs technical necessity 区分」「estimate 显式标注」我们以 P0/P1/P2 与待验证标注覆盖 | 不吸收（已覆盖） |
| Copy-paste prompts 版（无 agent 时的短提示词） | docs/copy-paste-prompts.md（仅知存在，未读正文） | 没有 | 我们 Skill 只服务 agent 调用，无面向真人粘贴版；当前无此需求（制作人不手动跑外部聊天做分镜） | 不吸收 |

### 增量判断：色彩脚本 / 剪辑清单是否值得加

**色彩脚本：值得加，形态为 D03 附件一表，不新建 Skill。** 理由：这是 C 仓库唯一我们结构性缺失的能力——现有体系全是「锁」（COLOR_LOCK、冷白锁、禁漂移、D15 验一致），没有任何文件回答「这一集色彩如何随情绪走」。EP 级短剧 60–90 秒、5–8 个 beat，一张逐 beat 表（beat/情绪/主色/点缀/对比/饱和/hex 3–5/grade direction + motif 一行 + 连续性警告）成本极低，且能直接喂三处：①D07 关键帧 brief 的 Color 字段有上游依据；②H3 提示词 lighting/color 段（镜头卡第 9 项）从逐镜临场描述升级为查表；③后期统一调色有逐段方向而非整片一个 LUT 猜。注意适配改造：它的 grade direction 面向 DaVinci 调色师，我们须改成「生成端色温/偏色描述 + 后期相对 moves」双写；hex 只作参考板（它自己也声明不保证上屏一致）；motif 须与服装身份色锚（五姐妹一色一物）对账，避免母题色撞角色色。落点建议：D03 视觉策略模板新增「色彩脚本表」节，G1-A 审批时一并看；不进 CORE 强制——PROFILE 按题材启用（喜剧集可简表，氛围/仙侠集必填），避免给每集加负。

**剪辑清单：值得加一半——Cut List 的「时长数学+trim 砍单」与 Export 的「分平台参数+top3 risks」，合并为 G3/G4 两张小表；EDL 与 in/out 时间码不加。** 理由：我们的剪辑设计（生成前）与验收（成片后）都强，弱的是中间拼装执行的可对账形态——EP04 120.5 秒被否、EP05/EP06 反复压时长，正是缺「总长 vs 目标 delta + 有序砍单及每刀代价」的显式对账，砍哪镜靠感觉。Cut List 表改造为以镜号为行（源素材=H3 生成条、in/out 用秒级相对值即可，不必帧级时间码）、保留 Purpose/Transition/Audio 三列与 pacing notes，与 editing-director 输出字段（入点/出点/预计时长/切入切出原因/声音衔接）天然对齐，等于把已有字段汇总成一表+加总长对账行，零新概念。Export 侧：最终交付验收表已有「导出」一格但无参数，补分平台参数表（投稿平台现行规格，导出前核对）+ top 3 risks 两字段进 G4 附件即可；响度守 -15±1 LUFS / ≤-2 dBTP 自有口径，它的 -14 LUFS 只是流媒体参考、我们 §10 已明确不用。EDL（CMX3600）面向 Premiere/Resolve 交接，我们本地剪辑链无此交接点，不吸收；真人实拍的场记/素材日志语境（transcript/footage log 输入）亦不适配 AI 生成，输入端改为镜头卡+生成条登记。

### 不吸收项及理由（C）

- 整份安装五个 skill：与导演 Skill D 链重复定义镜头表/剪辑，且无门禁无资产锁，会稀释唯一口径。只摘字段。
- Shot List / Scene Breakdown 独立形态：已被 D04/D05/资产卡覆盖，仅借 must-get/砍单优先级、复杂度评级两个小字段。
- EDL 导出、Resolve 节点序、影展 ProRes/归档母版设置：无对应交付场景（投稿竖屏短剧），加了是摆设。
- -14 LUFS / -1 dBTP 数值：与已定版 -15±1 / ≤-2 冲突，以自有口径为准。
- Copy-paste prompts、插件/marketplace 安装方式：无使用场景。
- 其「问缺失输入」交互（每 skill 先问 3–4 问）：我们是锁稿驱动+假设登记+制作人审批，问答式会打断流水线；缺失走 P1 登记不走提问。

---

## D. haowjy/orchestrate

仓库：https://github.com/haowjy/orchestrate ｜ 当前 commit `eb7bfb541b49e1ed793546e8aa33208788456d25`

### 实际读了哪些文件

正文已读（raw，commit 锁定）：
- `README.md`（仓库页全文，含 Harness Routing / Agent Profiles / Security / Orchestration Model / Run Artifacts）
- `LICENSE`
- `MANIFEST.toml`
- `skills/orchestrate/SKILL.md`（10,059 B，核心）
- `skills/run-agent/SKILL.md`（5,868 B，核心）
- `skills/run-agent/references/default-model-guidance.md`（777 B）
- `skills/orchestrate/references/default.md`（355 B，默认 skill 集）
- `skills/reviewing/SKILL.md`（1,195 B）+ `skills/reviewing/references/general.md`（2,300 B）
- `skills/plan-task/SKILL.md`（1,554 B）
- `skills/spec-aligning/SKILL.md`（1,450 B）
- `agents/orchestrator.md`、`agents/reviewer.md`
- 仓库页元数据 + `list_commits`（前数条）

仅列目录未读正文：`skills/researching/`、`skills/scratchpad/`（含 scratch.sh 14,085 B）、`skills/mermaid/`、`agents/coder.md`、`agents/researcher.md`、`docs/future-directions.md`（7,608 B）、`AGENTS.md`、`INSTALL.md`、`TESTING.md`、`sync.sh`（21,019 B）、`hooks/`、`tests/`（run-agent-unit.sh 27,727 B 等）、`skills/run-agent/scripts/`（run-agent.sh 5,860 B、run-index.sh 38,813 B、log-inspect.sh 12,760 B 及 extract-*/load-* 小脚本）、`skills/orchestrate/scripts/load-skill-policy.sh`。脚本实现未逐行审——本研究判断基于 SKILL.md 声明的契约与 README，脚本内部质量记未验证。

注：README 含「让 agent 抓取并执行 INSTALL.md」的安装引导，本研究按任务边界只读不执行、未安装任何东西。

### LICENSE 与兼容性

MIT，Copyright (c) 2025 Jimmy Yao。借鉴架构/字段合规（保留声明）。兼容性是真问题不在许可：它调度的是 Claude Code / Codex / OpenCode 三个 CLI harness（模型名前缀自动路由 claude-*/gpt-*/provider/model，variant 翻译为各 harness 的 effort 参数），前提是本机装有这些 CLI + API key + OpenCode 的 opencode.json provider 配置。我们的外部模型通道是 Ark（DeepSeek/GLM）、Gemini 免费层、WorkBuddy 人工转交、GPT 人工转交——没有一个是它能路由的 CLI harness；且 Codex 未授权、GPT 不登录账号是已定边界。故其执行引擎（run-agent.sh/sync.sh/hooks）整体不可移植，能借的只有调度协议与产物管理设计。

### 版本 / 更新

- 创建 2026-02-19；71 commits，最新 2026-03-01（"update readme"，前一提交为 run-agent 多目录发现+spec-aligning 改名）；Releases 0 / Tags 0（无版本发布）；Stars 18、Forks 5。
- README 顶部自声明：正在用 Python 重写、不再用 shell 脚本（指向 meridian-channel 仓库）。即本仓库自 2026-03 起实质停更、作者自认 shell 实现是过渡形态——借鉴时只取设计不取实现，且其模型名单（gpt-5.3-codex、claude-opus-4-6、gemini-3.1-pro-preview 等）为 2026-03 时点快照，不可当现行选型依据。

### 逐能力对照表

| 候选能力 | 来源文件 | 已有/部分/没有 | 实际差距 | 不吸收/借鉴/提案 |
|---|---|---|---|---|
| Run = model + skills + prompt 动态组合（无静态 agent 定义，skill frontmatter 运行时发现） | README.md、skills/orchestrate/SKILL.md | 部分 | 我们是固定班底岗位表（§1：编剧 DeepSeek/统筹 GLM/审片 Gemini/外部评审 WorkBuddy），岗位与模型焊死；无「按任务临时组 run（换模型+换 skill 集）」概念。固定班底的好处是人设/口癖/服装锚稳定，代价是任务与模型不匹配时无换人协议——PILOT-001 原轮次核心岗位 NOT_CALLED 正是「岗位表存在≠真调用」的实例 | 借鉴：保留固定班底为 PROFILE 默认，但加「run 组合登记」——每次真调用写清 model+装载 skill/参考+prompt 文件，岗位只是默认组合而非唯一组合 |
| Model Selection：load-model-guidance 强制先加载选型指导（default 兜底、references/model-guidance/*.md 存在则整体替换）；指导含任务类型→模型、最小够用、多评审仅风险 justified、skill 集最小化 | skills/orchestrate/SKILL.md、skills/run-agent/references/default-model-guidance.md | 部分（差距实） | 我们岗位表只写「谁干什么」，无选型规则：什么任务可降级便宜模型、什么必须双模型、断连/额度耗尽时替补顺序（仅 §1 零星注：Kimi 到期 DeepSeek 替补、GLM-5.4 省用、Gemini 503 如实记）。无「调用前先查选型表」的强制步骤 | **提案**：一页 model-guidance（任务类型×首选/替补/禁用/额度红线），调用前必读；内容用我们自己的通道事实，不抄其模型名单 |
| Supervisor 模式：主 agent 永不亲自写实现，只 compose→launch→evaluate→decide；规划期与用户对齐、执行期自主不问、永不 push | skills/orchestrate/SKILL.md、agents/orchestrator.md | 部分 | 小也同时是导演/制片/提示词作者/验收，亲自下场是常态且制作人要看的就是小也的导演判断——全盘 supervisor 化不适配。但其「评估子产出再决定返工」与我们评审意见逐条落地一致；「规划对齐、执行自主」与我们 G 门审批+门内自主一致 | 借鉴（局部）：仅对外部模型调用环节立 supervisor 纪律（小也不冒充外部模型意见、评估后才采纳）；不吸收「永不亲自做」 |
| Run Artifacts：每 run 一目录 params.json/input.md/prompt.raw.md/output.jsonl/stderr.log/report.md/files-touched；append-only 双行索引 runs.jsonl（start 行 running + finalize 行 completed/failed+exit code+时长+token+git 元数据），有 start 无 finalize = 崩溃/进行中可见 | skills/run-agent/SKILL.md、README.md | 部分（差距最实） | 我们有「实际调用如实交底」铁律（§0.4）+ 资料包评审记录 + §44.6 单变量记录，但无机器可查的调用台账：哪次真调了谁、prompt 原文、返回原文、耗时、成败、采纳与否，散在资料包叙述里。NOT_CALLED 只能事后复盘发现，无法事前/事中机检——这正是 PILOT-001 暴露的洞 | **提案**（核心借鉴，见下） |
| Run Explorer：list/--failed/show/report/logs/files/stats/continue/retry/maintain，@latest/@last-failed 引用 | skills/run-agent/SKILL.md（run-index.sh 未读实现） | 没有 | 我们查历史调用靠翻资料包/记忆，无索引查询。台账若落地，stats（各模型调用次数/失败率/采纳率）对选型表校准很有用 | 借鉴：台账落地后配最小查询（list/failed/stats），不搬 38KB shell 实现 |
| Review Fan-Out：按风险缩放评审人数、不同模型家族保独立性、分歧大时第三模型 tiebreak；Review-Rework Loop：implement→fan-out→evaluate→rework→re-review（须工具实测非静态读）→loop，3 轮不收敛停机上报 | skills/orchestrate/SKILL.md | 部分 | 我们有 WorkBuddy+GPT 双评审分工（GPT 查因果逻辑、WorkBuddy 查提交层）+「剧组按评审改、改完转 GPT 复核」，独立性已有；缺：①风险分级决定评审规模的显式规则（现靠临场，EP05 曾豁免又加回）；②分歧 tiebreak 协议；③返工轮次上限与停机上报（我们有同码连败 2 次停生成，但评审返工无轮次上限） | **提案**（小）：评审规模分级表+tiebreak+3 轮停机，写进剧组评审节 |
| Agent Profiles：frontmatter 声明 name/description/model/variant/skills/tools/sandbox/variant-models，CLI 可覆盖，tools 列表推断 sandbox 档位 | README.md、agents/orchestrator.md、agents/reviewer.md | 部分 | 我们岗位表是散文表格，无机器可读的岗位声明（默认模型/装载参考/权限/替补模型 variant-models）。variant-models（fan-out 候选模型列表）概念我们没有 | 借鉴：岗位表升级为结构化声明（每岗位：首选模型/替补链/装载文件/权限边界/额度），散文表保留给人看、结构化版供机检 NOT_CALLED |
| Skill Set Policy：policy 文件一行一 skill、loader 拼接、未知忽略、pinned skills 每 run 自动装载并去重 | skills/orchestrate/SKILL.md、references/default.md、README config.toml | 部分 | 我们双 Skill 是固定装载，无「本次调用装哪些参考」的显式清单——外部模型调用时喂了什么文件靠叙述。pinned 概念对应我们每次调用必带件（如锁稿台词+VOICE_LOCK，EP06 脱敏事故正是必带件丢失） | 借鉴：每次外部调用登记装载清单+必带件机检（非空校验），与台账合并实现 |
| Harness Routing + variant 翻译（模型名前缀→CLI，effort 参数跨 harness 映射） | README.md、skills/run-agent/SKILL.md | 没有（且不可移植） | 我们的通道是 Ark API/Gemini 免费层/人工转交，无 CLI harness 可路由；Codex 未授权、GPT 不登录是硬边界 | 不吸收 |
| 结构化退出码（0 成功/1 模型错误/2 基础设施/3 超时/130 中断/143 终止）+ --strict-skills fail-fast + --dry-run 预览组装 prompt | skills/run-agent/SKILL.md | 部分 | 我们失败归因（§44.5）针对生成素材，不针对模型调用本身；调用失败只有「断连如实记」散文。dry-run 对应我们「转交前给制作人看完整包」已有人工版 | 借鉴：调用台账 finalize 行加失败分类（模型拒答/断连/额度/超时/返回不可用），与 §44.5 分开登记 |
| Plan-Task：计划→下一可实施任务文件（context/scope/acceptance/constraints，ALL_DONE 哨兵） | skills/plan-task/SKILL.md | 部分 | 我们有资料包/开机验收卡/任务拆分实践，无统一 task 文件形态；短剧生产以集为单位、D 链即任务分解，增量小 | 不吸收（D 链已覆盖） |
| Spec-Aligning：实施前/签收前对需求与证据，输出 aligned/misaligned/unknown/next | skills/spec-aligning/SKILL.md | 已有（更强） | G0–G4 门禁+P0 否决+独立复核远超其四段式自查 | 不吸收 |
| Reviewing：按 curated references 审代码六类问题 | skills/reviewing/SKILL.md + references/general.md | 部分（领域不同） | 代码评审规则与短剧评审无关；「references 按目录匹配加载」与我们 references routing 同构已有 | 不吸收（领域不符） |
| Security 姿态：无 agent 时全 harness unrestricted（--dangerously-skip-permissions 等），README 明示风险 | README.md | 没有（且相反） | 我们的姿态是 fail-closed 门禁+制作人签字，与它默认放行正相反 | 不吸收（明确拒绝此默认） |
| sync.sh 多 harness 同步 / hooks / scratchpad / mermaid | 目录清单（未读正文） | 没有 | 与短剧生产无关；sync 到 .claude/.cursor 等目录我们无此分发需求 | 不吸收 |

### 增量判断：多模型协作架构是否值得借鉴

**值得借鉴架构三件套，不借执行引擎。** 我们的问题不是缺模型、缺岗位，而是调度协议弱：岗位表是静态散文、真调用无台账、选型无规则——PILOT-001 原轮次核心岗位 NOT_CALLED 而补测 9 次真调用有增值，证明价值在「真调+可核」而非「多加模型」。orchestrate 恰好补这三洞，且都是协议层改造、不依赖其 CLI harness：

1. **调用台账（run artifacts + 双行索引）——最高优先级。** 每集建 `model-runs/`：每次外部调用一目录（params：岗位/模型/装载文件清单/labels=集-镜-用途；input.md：发出 prompt 原文；output.md：返回原文；report.md：采纳/驳回逐条+理由），加 append-only 索引（start 行先写、finalize 行补成败/耗时/失败分类）。有 start 无 finalize = 调用未完成，G 门机检可直接查「本集应调岗位是否都有 finalize 行」，把 NOT_CALLED 从事后复盘变成门禁前拦截。人工转交通道（WorkBuddy/GPT）同样适用：发出时间记 start、收到回报记 finalize，顺带解决「转交了没下文」不可见。成本：纯文件约定+一个小脚本查索引，不需新基础设施。
2. **Model guidance 一页选型表 + 调用前必读。** 任务类型（长稿剧本/短评审/审片/因果审计/提交层审计）× 首选/替补链/禁用/额度红线/最小够用原则，把 §1 散文注记（替补、省用、503 如实记）收成一张表；断连时按替补链走并登记，不临场决定、不假装调过。
3. **Review fan-out 分级 + tiebreak + 轮次上限。** 按风险定评审规模（如：常规集 WorkBuddy 单审、结构大改双审、分歧走第三方或报制作人裁决），评审返工 3 轮不收敛停机上报——与现有同码连败停机同构，补齐评审侧。

不借的部分同样明确：run-agent.sh/sync.sh/hooks 执行引擎（harness 不匹配+作者已弃 shell 重写）、supervisor 永不下场（小也的导演判断不可外包）、默认 unrestricted 安全姿态（与 fail-closed 相反）、其模型名单与 variant 体系（时点快照+通道不符）、plan-task/spec-aligning/reviewing/scratchpad/mermaid（已被 D 链/G 门覆盖或领域无关）。

### 不吸收项及理由（D）

- 执行引擎与安装方式（submodule/sync/plugin/让 agent 执行 INSTALL.md）：通道不匹配（无 Claude Code/Codex/OpenCode CLI 调度需求，Codex 未授权、GPT 不登录），且作者自声明重写中，搬 shell 实现是接手弃坑代码。
- Harness routing / variant 翻译 / sandbox 推断：无对应 harness，概念无落点。
- Supervisor 全盘委托：制作人买的是小也的导演/制片判断；只借「外部调用环节评估后采纳」纪律。
- 默认 unrestricted 权限：与 G 门 fail-closed、制作人签字冲突，明确拒绝。
- 模型选型名单原文：2026-03 快照且通道不同，只借「选型表形态+必读步骤」。
- researching/scratchpad/mermaid/reviewing 代码规则：领域无关或已有等价物。

---

## 汇总建议（供 PILOT-002A 汇总层裁决）

| # | 提案 | 来源 | 落点 | 规模 |
|---|---|---|---|---|
| 1 | 色彩脚本表（逐 beat 主色/点缀/对比/饱和/hex/grade direction + motif） | C color-script | 导演 Skill D03 模板附件，PROFILE 按题材启用，G1-A 一并审批 | 小（一表） |
| 2 | Cut List 对账表（镜号行+总长 vs 目标 delta+有序 trim 砍单及代价+pacing notes） | C cut-list | G3 成片拼装附件，字段复用 editing-director 输出 | 小（一表） |
| 3 | Export 分平台参数表 + top 3 risks（响度守 -15±1 LUFS/≤-2 dBTP） | C export-checklist | G4 发布门附件，补最终交付验收表「导出」格 | 小（一表） |
| 4 | D05 加 must-get/可砍优先级；开机卡加逐场复杂度+隐藏成本 | C shot-list / scene-breakdown | 现有模板加字段 | 微 |
| 5 | 外部模型调用台账（run 目录+双行索引+NOT_CALLED 门禁机检） | D orchestrate/run-agent | 剧组 Skill §1/§0.4 落地形态，每集 model-runs/ | 中（约定+小脚本） |
| 6 | Model guidance 选型表（首选/替补/禁用/额度，调用前必读） | D orchestrate | 剧组 Skill §1 附件 | 小（一页） |
| 7 | 评审 fan-out 分级+tiebreak+3 轮停机 | D orchestrate | 剧组评审节 | 小 |

两仓库均为 MIT、借鉴合规；均为小体量个人项目（C：2 commits/8 stars/3 个月未动；D：71 commits 但 2026-03 停更且作者重写中），只取字段与协议设计，不安装、不复制整份、不搬实现。未读正文项已在各节标注；C 的 release 细节 NOT_ACCESSIBLE（连接器空输出），不影响结论。
