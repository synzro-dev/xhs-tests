# PILOT-001 Skill 调用审计日志

> 调用入口统一说明：Muse 中 Skill 无独立运行时，调用 = 完整读取 SKILL.md（及强制 references）并按其规则执行、产出落盘文件。只引用名称不记调用成功；未真读的记 NOT_CALLED。本日志逐次登记，时间均为 Asia/Shanghai。

## 前置核验（父代理已完成，本轮引用登记）
| Call ID | 时间 | 项目 | Skill | 调用入口 | 输入文件 | 执行任务 | 输出文件 | 状态 | 错误 | 后续传递 |
|---|---|---|---|---|---|---|---|---|---|---|
| PRE-001 | 2027-01-02 01:14 | 全局 | 双 Skill | 读取文件核 SHA | 两套 SKILL.md | 版本/SHA/安装位置核验 | 00_ENVIRONMENT/skill_version_sha256.md、environment_report.md | 成功 | 导演 Skill 实际路径与任务书表列 .agents/skills/ 不符，已记录偏差不移动正式文件 | 进入 CALL-001 |

## 本轮调用
| Call ID | 时间 | 项目 | Skill | 调用入口 | 输入文件 | 执行任务 | 输出文件 | 状态 | 错误 | 后续传递 |
|---|---|---|---|---|---|---|---|---|---|---|
| CALL-001 | 01:15 | 全局 | 导演 cinematic-director | 完整读取 SKILL.md 全文（281行） | ~/workspace/custom-skills/cinematic-director/SKILL.md | 确认 Mission/十一原则/权威序/When invoked 强制 references/九步工作流/镜头卡契约 | 本日志登记；规则应用于全部导演输出 | 成功 | 无 | CALL-002 |
| CALL-002 | 01:16 | 全局 | 导演 | 读取强制 references | decision-engine.md、camera-movement.md、continuity.md | 决策链/22运镜词表与例外登记/轴线与首尾帧契约 | 应用于 DIRECTOR_ANALYSIS 与镜头卡 | 成功 | 无 | CALL-003 |
| CALL-003 | 01:16 | 全局 | 导演 | 读取按需 references | h3-adapter.md、lens-composition.md、blocking.md、performance-director.md | 六段式/LOCK-MOVE语言/构图焦点/调度/表演六步 | 应用于镜头卡与提示词编译 | 成功 | 无 | CALL-004 |
| CALL-004 | 01:17 | 全局 | 导演 | 读取按需 references | editing-director.md、lighting-color.md、qc-repair.md、coverage-director.md | 剪辑节奏/光色/ P0-P2与失败码/覆盖与删镜测试 | 应用于 EDITING_PLAN 与 QC | 成功 | 无 | CALL-005 |
| CALL-005 | 01:17 | 全局 | 剧组 xiaoye-juzu-skill | 分段完整读取 SKILL.md 全文（698行，3段） | ~/workspace/custom-skills/xiaoye-juzu-skill/SKILL.md | §0铁律/四层架构/§43治理/§44 DG01-12/§45门禁/失败码与单变量迭代 | 应用于全部阶段1与协同检查 | 成功 | 无 | CALL-006 |
| CALL-006 | 01:18 | 全局 | H3 Adapter（h3-prompt-writing） | 读取 SKILL.md + references/base-en.txt | ~/workspace/custom-skills/h3-prompt-writing/ | 模式判定 T2VA/Ref2VA、三字段与六段结构、台词标记 | 模式选择结论写入各 H3_PROMPT_PACK | 成功 | ref-en.txt 未读（六段结构以导演 h3-adapter+剧组§5为准，登记为部分读取） | CALL-007 |
| CALL-007 | 01:15-01:20 | 全局 | —（环境核验，非 Skill） | Tailscale/SSH/8765/8188 实测 | 交接文档 workstation-shortdrama-handover.md、既有驱动 ws.sh | 通道/GPU/显存/磁盘/队列核验 | 00_ENVIRONMENT/model_configuration.md | 成功 | 直连8765 API 401（预期鉴权）、8188直连空回复（仅监听127.0.0.1）、SSH 一次 Broken pipe 后重试成功 | CALL-008 |
| CALL-008 | 01:20 | 喜剧A1 | 剧组+导演 | 按规则执行（资产→镜头卡→提示词） | 任务书 A1 剧本 | A1 阶段1/2/3 与生成镜提示词编译 | 02_COMEDY/A1/ 全部文件；05_GENERATION/prompts/A1-S2.txt、A1-S5.txt | 成功 | 无 | 生成队列 |
| CALL-009 | 01:20 | 喜剧A2 | 剧组+导演 | 同上 | 任务书 A2 剧本 | A2 阶段1/2/3 与提示词 | 02_COMEDY/A2/；prompts/A2-S2.txt、A2-S4.txt | 成功 | 无 | 生成队列 |
| CALL-010 | 01:21 | 悬疑B1 | 剧组+导演 | 同上 | 任务书 B1 剧本 | B1 阶段1/2/3 与提示词 | 03_SUSPENSE/B1/；prompts/B1-S1.txt、B1-S5.txt | 成功 | 无 | 生成队列 |
| CALL-011 | 01:21 | 悬疑B2 | 剧组+导演 | 同上 | 任务书 B2 剧本 | B2 阶段1/2/3 与提示词 | 03_SUSPENSE/B2/；prompts/B2-S1.txt、B2-S4.txt | 成功 | 无 | 生成队列 |
| CALL-012 | 01:22 | 情感C1 | 剧组+导演 | 同上 | 任务书 C1 剧本 | C1 阶段1/2/3 与提示词 | 04_EMOTION/C1/；prompts/C1-S4.txt、C1-S5.txt | 成功 | 无 | 生成队列 |
| CALL-013 | 01:22 | 情感C2 | 剧组+导演 | 同上 | 任务书 C2 剧本 | C2 阶段1/2/3 与提示词 | 04_EMOTION/C2/；prompts/C2-S1.txt、C2-S3.txt | 成功 | 无 | 生成队列 |
| CALL-014 | 01:23 | 专项1-5 | 导演+剧组 | 按规则执行 | 任务书第七节五项输入 | 模糊需求/意图冲突/模型边界/跨题材迁移/反模板 | 06_QC/SPECIAL_TESTS.md | 成功 | 无 | QC |
| CALL-015 | 01:20- | 生成 | H3 Adapter 执行 | 工作站 8765 API（SSH 本地侧） | 关键帧提示词、六段式提示词、参数 JSON | FLUX 关键帧 + H3 R2V 视频生成，串行队列 | 05_GENERATION/（见 generation_log.md） | 进行中 | 驱动首版 GBK 编码崩溃（图片任务服务端已完成，驱动已修复并登记） | QC |

## NOT_CALLED 登记
- h3-prompt-writing/references/ref-en.txt：NOT_CALLED（六段结构依据导演 h3-adapter.md 与剧组 Skill §5，两者与 ref-en 同源；如实登记不冒充已读）。
- 导演 references 中 action-director.md、d11-d15、shot-language.md、editing-sound.md、comfyui-workflow.md、source-integration.md：NOT_CALLED（本轮任务类型未触发，When invoked 强制项已全读）。
- 剧组 Skill 引用的外部协作模型（DeepSeek/GLM/Gemini/WorkBuddy）：NOT_CALLED（本轮为双 Skill 受控试运行，未调用外部评审，不冒充打磨）。

## 补测对照组（甲方爸爸批准，09_MODEL_CONTROL/）
| Call ID | 时间 | 项目 | Skill/岗位 | 调用入口 | 输入 | 任务 | 输出 | 状态 | 错误/用量 |
|---|---|---|---|---|---|---|---|---|---|
| CTRL-001 | 01:38-01:40 | A1 | 剧组编剧 DeepSeek-V4-Pro | Ark 连接器 ark_chat.py，model deepseek-v4-pro-ga-260813 | prompts/deepseek_A1_prompt.txt | 阶段1五部分 | raw/deepseek_A1_output.md | 成功 | 9127 tok |
| CTRL-002 | 01:42-01:45 | B1 | 编剧 DeepSeek | 同上 | deepseek_B1_prompt.txt | 阶段1 | raw/deepseek_B1_output_empty_attempt1.md | 失败（空返回） | 7834 tok，留档 |
| CTRL-003 | 01:47-01:50 | B1 | 编剧 DeepSeek 重试 | 同上 max-tokens 24000 | 同上 | 阶段1 | raw/deepseek_B1_output.md | 成功 | 10309 tok |
| CTRL-004 | 01:45-01:47 | C1 | 编剧 DeepSeek | 同上 | deepseek_C1_prompt.txt | 阶段1 | raw/deepseek_C1_output.md | 成功 | 8677 tok |
| CTRL-005 | 01:40-01:42 | A1 | 统筹 GLM-5.2 | Ark，model glm-5-2-260617 | glm_A1_prompt.txt（含DeepSeek产出） | 短评审 | raw/glm_A1_output.md | 成功 | 3838 tok |
| CTRL-006 | 01:50-01:52 | B1 | 统筹 GLM | 同上 | glm_B1_prompt.txt | 短评审 | raw/glm_B1_output.md | 成功 | 5184 tok |
| CTRL-007 | 01:47-01:49 | C1 | 统筹 GLM | 同上 | glm_C1_prompt.txt | 短评审 | raw/glm_C1_output.md | 成功 | 5209 tok |
| CTRL-008 | 01:51 | A1 | 审片 Gemini | gemini.py 免费层 gemini-3.5-flash-lite +2接触表 | gemini_A1_prompt.txt | 审片 | raw/gemini_A1_output.json | 成功 | 3013 tok |
| CTRL-009 | 01:59 | B1 | 审片 Gemini | 同上 | gemini_B1_prompt.txt | 审片 | raw/gemini_B1_output.json | 成功 | 2956 tok |
| CTRL-010 | 02:21 | C1 | 审片 Gemini | 同上 | gemini_C1_prompt.txt | 审片 | raw/gemini_C1_output.json | 成功 | 3035 tok |
| CTRL-011 | — | — | WorkBuddy 外部评审 | 需甲方爸爸转交 | — | — | — | NOT_CALLED | 本轮不补，如实登记 |
