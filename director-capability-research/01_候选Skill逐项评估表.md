# 候选 Skill 逐项评估表

评估方法：本地目录先查（已有 cinematic-director 导演 Skill、muse_director、ai_short_drama_production 等），再查公开市场与 GitHub，打开仓库读结构与说明，不只看介绍。星数/许可为调研时页面数据。

## 方向一、二、三、六：摄影运镜 / 机位调度 / 分镜视觉叙事 / 连续性

### A1. DirectorSKILL（wuwangzhang1216）
- 链接：https://github.com/wuwangzhang1216/DirectorSKILL
- 实际内容：单 Skill+references/assets/evals，13 步（intake→beat→导演阐述→blocking→shot list→keyframe→工具适配→视频提示词→声音→剪辑→QC 修复），44 导演风格参考模块，scripts 校验器需 Python3.10+PyYAML，技能本体无网络无密钥。MIT，609 星，13 commits，3 releases。
- 解决问题：形容词堆砌式提示词、失败盲目重抽、连续性靠希望。
- 给现有导演 Skill 增加：19 编码失败模式诊断表、身份串冻结、关键帧控制点硬门、风格参数 YAML 覆盖机制。
- 重复度：高（与 D01–D15 同构约七成）。工具依赖：无（校验器可选）。
- 适合通用短剧：是，中文文档齐全。值得引入：**摘借三件（失败诊断/身份串/锚图门），不整装**；此前审计已调研、待甲方批准摘装，本次维持。

### A2. Dramake（xixihhhh/ai-short-drama-skill）
- 链接：https://github.com/xixihhhh/ai-short-drama-skill
- 实际内容：12 子技能（人物圣经、分镜空间调度、H3/Seedance/Wan 路由、anti-slop 四门 QA、交付 QA），零依赖本地 MCP+脚本（Python 标准库+FFmpeg），离线粗剪/animatic 预览、跨集连续性检查、15 秒连续性实验室。MIT，169 星，44 commits，19 releases，中文默认。
- 解决问题：生成前抓连续性错、粗剪预览、模型路由与成本控制。
- 增加：离线检查与粗剪预览思路、H3 路由参数对照、anti-slop QA 清单。
- 重复度：中高（全流程与剧组 Skill 重叠）。依赖：本地 Python/FFmpeg，无云密钥可跑检查。
- 适合短剧：非常对口（抖音/快手/红果）。值得引入：**借离线检查+粗剪预览点子自实现，不整装**。

### A3. drama-skills（yuzi001a / worldwonderer）
- 链接：https://github.com/yuzi001a/drama-skills/blob/HEAD/README_EN.md
- 实际内容：8 技能（开发/写作/资产/图片提示词/分镜/视频提示词/独立评审），四层规则体系（结构不变式/评审不变式/手艺默认/品味选项），连续性显式工程、镜头边界精确对照。明确不调用生成服务，纯文本交付。Python3.10+。
- 增加：四层规则分级（确定性检查 vs 手艺评审 vs 创作者品味）与我们 A/B 确认分工高度契合，可作规则治理参考；资产管身份、分镜管呈现的职责切分。
- 重复度：高。值得引入：**借四层分级思想，不引入包**。

### A4. vision_art_creator（ilkaydemiralay）
- 链接：https://shortdramaskills.com/en/skills/ilkaydemiralay/vision_art_creator/
- 实际内容：11 部门技能+主管调度 QC，文件系统共享状态，提示词面向 Nano Banana/Sora/Veo/Kling。MIT，22 星。作者自述单人文本试点、并行成本未验证。
- 增加：摄影岗/分镜岗职责描述对照。重复度：高。值得引入：否，仅参考。

### A5. ai-cinematic-video-director（Adityaraj0421）
- 链接：https://github.com/Adityaraj0421/ai-cinematic-video-director-claude-skill
- 实际内容：4 技能（人物表/导演 5 规则 6 要素提示词/分镜转视频/编排），每 SKILL.md <1000 词，面向 Veo/Runway/Kling/Sora。2026-03 创建。
- 评估：轻量但浅，5 规则我们全有且更严。重复度高、增量低。**不推荐**。

### A6. film-production-team-skills（Changhochien）
- 链接：https://github.com/Changhochien/film-production-team-skills
- 实际内容：13 技能含 film-dp（摄影灯光）、film-gaffer、film-script-supervisor（连续性），带脚本，MiniMax 集成。
- 评估：部门齐全但与现有双 Skill 全面重叠，整装必打架。**不推荐整装**；场记连续性岗概念可参考。

### A7. cinema-skills（DenisHumen）
- 链接：https://githot.net/projects/DenisHumen/cinema-skills
- 实际内容：按学科分文件夹（导演/摄影/剪辑/调色/声音/AI 生成），148 本书目，官方标注 structure first、技能逐个添加中。
- 评估：现在是架子+书单，无可执行技能。**不引入，列关注**。

### A8. DirectorSkills 教材蒸馏库（geegl）
- 链接：https://www.corpusiq.io/docs/hermes/skills/catalog/geegl-directorskills-setup
- 实际内容：十本影视教材蒸馏成 98 个单技巧技能（如 180 度规则、调色镜头匹配、三点布光），中文触发词，带路由测试。MIT，99 星。
- 增加：单技巧检查条目可作我们检查清单的选题库（如轴线、镜头匹配）。
- 风险：教材蒸馏的版权边界、98 个技能碎片化。值得引入：**按需摘条目改写，不整装**。

## 方向五：灯光与色彩

### B1. AI Cinematography（inshakhan6593）
- 链接：https://skillmd.com/skills/inshakhan6593/ai-cinematography
- 实际内容：LIGHT/CAMERA/DEPTH/GRADE 四段式，references 含灯光九规则、12 情绪配色、10 电影定调；强色须有光源来源；电影模式与手机模式二选一不混。
- 增加：灯光色彩可执行写法+对照表，正补短板。依赖：无。风险：平台标注安全审查未完成。
- 值得引入：**借写法改写进副本，不直接安装**。

### B2. cinematic-video-prompt-skill（Rylaispirit）
- 链接：https://github.com/Rylaispirit/cinematic-video-prompt-skill
- 实际内容：700+ 术语词表（机位/运镜/灯光/构图/焦段/调色），越南语解释，提示词公式。
- 评估：词表非判断，增量低。**不推荐**（焦段表可瞄一眼）。

### B3. cinematic-script-writer（praveenspeaks）
- 链接：https://github.com/lord1egypt/ra-skills/blob/HEAD/skills/community/skills_sh/s/skills-sh_praveenspeaks_cinematic-script-writer_cinematic-script-writer/SKILL.md
- 实际内容：175+ 技巧数据库+Node CLI+Google Drive 集成，MIT。
- 评估：数据库式堆砌，依赖重。**不推荐**。

## 方向四：3D 场景与虚拟拍摄

### C1. cc-blender-skill（RobLe3）
- 链接：https://github.com/RobLe3/cc-blender-skill
- 实际内容：30 链式技能驱动 Blender 5.x（建模/材质/灯光/摄影机/渲染/动画），双 MCP 通道，6 类场景验证，v1.4.0，MIT。官方通道需 Blender 5.1+插件+独立进程。
- 解决问题：场景只是一张图、空间不一致、机位靠猜。搭一次场景多机位出图，天然一致。
- 依赖：工作站装 Blender+连接插件，渲染耗时，未在我们机器验证。
- 值得引入：**先小演示验证再决定**，不现在承诺。

### C2. BlenderXAlpha-3DGenSkill（ig-shadow-walker）
- 链接：https://github.com/ig-shadow-walker/BlenderXAlpha-3DGenSkill
- 实际内容：自然语言→Alpha3D/Tripo/Meshy 生成三维模型→Blender 摆放。需付费账号积分。
- 评估：付费依赖+生成质量不可控。**不推荐**（现阶段）。

### C3. blender-skills 94 包（arjun988，经第三方介绍核）
- 链接：https://www.aisystemsbyjon.com/guides/blender
- 实际内容：94 技能大包+blender-director 路由，MIT，约 6.2k 星；连接插件默认匿名遥测。
- 评估：数量堆叠、遥测需关、与 C1 重叠。**不推荐**，C1 更聚焦。

### C4. BlendRelay MCP（shefq）
- 链接：https://github.com/shefq/blendrelay-mcp
- 实际内容：Blender 内聊天面板+多 agent 连接，偏工具而非技能。
- 评估：与 C1 同层工具，二选一时优先 C1 的技能组织。**暂不引入**。

## 本地已有（不重复建设）
cinematic-director（导演 Skill 本体）、muse_director（视频提示词导演）、ai_short_drama_production、realistic_video_standards、workstation_video_generation。本地无独立灯光色彩、三维场景技能——与调研缺口一致。
