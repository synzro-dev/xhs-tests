# PILOT-001 检查点（护栏文件，增量更新；证据以落盘文件为准）

## 护栏（甲方爸爸 2027-01-02 批准，主聊转达）
1. 每场景完成或停在阶段边界即更新本文件：进度/SHA状态/关键决定与冲突/已产出清单/失败重试/下一步/当时上下文已用%。
2. 题材隔离：三题材分子任务隔离，部门窗口只收摘要；除专项测试4外不跨题材带风格决定。
3. 水位线：部门窗口已用到60-65%主动回报主聊；70%停安全边界、写交接、回报主聊等甲方爸爸决定，不硬撑到自动压缩，不在生成中途自行清理。
4. 红线不变：不改V1.0.0正式Skill、不动EP06、NOT_INTEGRATED如实保留、不伪造调用与生成。

## 检查点记录
### 2027-01-02 01:28 CST（部门窗口已用36%，约126,311/350,000 token）
- 进度：六场景（A1/A2/B1/B2/C1/C2）剧组分析+导演设计+协同检查+H3提示词包已全部落盘（02_COMEDY/03_SUSPENSE/04_EMOTION 各含 PROJECT_PROFILE 与逐场景11件套）；专项测试 SPECIAL_TESTS.md 与 shot_scorecard.csv 已有初版；生成阶段进行中，已落盘 pilot001-A1-S2.mp4 一段，12镜提示词与参数文件齐（05_GENERATION/prompts+parameters），generation_log.md 记录中。
- SHA状态：导演 Skill 03e828db…、小也剧组 Skill 3d33059e…，与V1.0.0基线一致（00_ENVIRONMENT/skill_version_sha256.md）；导演Skill实际路径与任务书表列路径偏差已记录。
- 关键决定/冲突：以 01_SKILL_CALL_AUDIT/skill_call_log.md 与各场景 CROSS_CHECK.md 为准。
- 失败/重试：以 01_SKILL_CALL_AUDIT/failed_invocations.md 与 05_GENERATION/generation_log.md 为准。
- 下一步：继续串行生成其余11镜→逐镜QC→失败归因→08_FINAL_REPORT六份+MANIFEST增量更新。

### 2027-01-02 01:30 CST（执行子代理增量）
- 代表镜验证：A1-S2 已生成并抽帧核对（0.5/2/3.5s）：人物身份/服装/左右位/蛋糕居中一致，礼让手势与桌下暗手接近可见，机位固定。链路通过，扩批。
- 批次：其余 5 张关键帧 + 11 段视频已以脱离 SSH 会话方式在工作站串行队列启动（driver.py + job.json，日志 C:\tela\pilot001\batch.log，状态 state.json），单段约 320s，预计约 60 分钟。生成中途不清理任何东西。
- 关键决定：8765 仅 R2V/I2V 无 T2V 入口，采用 FLUX 关键帧锚图 + Ref2VA 六段式；理由已写入各 H3_PROMPT_PACK 与 generation_log.md。
- 失败/重试：驱动首版 GBK 编码崩溃 1 次（图片任务服务端完成，已修复）；SSH Broken pipe 1 次重试成功。无生成失败。
- 下一步：监控批次→逐段回传抽帧 QC→失败归因（复测上限6）→六份最终报告→MANIFEST 增量。

### 2027-01-02 01:36 CST（执行子代理增量）
- 已生成 2/12：A1-S2（320s）、A1-S5（约310s），均已回传并抽帧核对。A1-S5 空盘+丙灰卫衣持叉+双人抬头+摊手，反转可读。
- 批次方式修正：Start-Process 子进程随 SSH 会话被杀（A1-S5 提交后驱动退出，生成在服务端完成）；剩余 10 段改 WMI Win32_Process.Create 脱离会话启动（PID 103968，日志 batch2.log），01:35:59 已提交 A2 关键帧。
- 下一步：约每 5-6 分钟一段串行完成其余 10 段；逐段回传抽帧 QC；失败保留原片写 FAILURE-REPORT，复测≤6。

### 2027-01-02 01:52 CST（对照组补测增量，甲方爸爸批准）
- 对照组目录 09_MODEL_CONTROL/ 已建，原轮次 Muse 独角戏版未覆盖。
- DeepSeek-V4-Pro（deepseek-v4-pro-ga-260813）编剧 3 场景完成：A1 9127 tok、B1 首试空返回（7834 tok，留档 attempt1）重试成功 10309 tok、C1 8677 tok。原始提示词/返回/usage 全存 prompts/ 与 raw/。
- GLM-5.2（glm-5-2-260617）统筹短评审 3 场景完成：A1 3838 tok、C1 5209 tok、B1 5184 tok，均为有条件通过并抓到真实连续性/容量问题。
- Gemini（gemini-3.5-flash-lite 免费层）审片 A1 完成 3013 tok：指出 A1-S5 丙与甲撞脸、A1-S2 暗手传达弱。B1/C1 审片待对应片段生成后补。
- WorkBuddy 本轮不补（需甲方爸爸转交），登记 NOT_CALLED。
- 生成进度：已完成回传 4/12（A1-S2、A1-S5、A2-S2、A2-S4）；A2-S2 有 CRITICAL 重复人物，A2-S4 双回头成立；B1-S1 生成中。

### 2027-01-02 02:45 CST（收尾增量）
- 生成全完成：首轮12/12产出+复测2段，两CRITICAL（A2-S2重复人物、A1-S5撞脸）复测均消除；原片保留。
- 对照组9次真调用完成（DeepSeek×3+1失败重试、GLM×3、Gemini×3），WorkBuddy NOT_CALLED。
- QC/失败/六份最终报告/对照报告已落盘；MANIFEST 最终刷新。
- 三关：调用 PARTIAL（原轮次）/补测真调用跑通；导演设计 PASS；真实成片 PARTIAL。
