# PILOT-002A 基线报告（2027-01-02）
- V1.0.0 发布 Commit 975a4107cbf3676c9360e92cf6145d2877a13586；PILOT-001 审计 Commit f5e8e5e7ad4bd5ae6db625ecf71ee3ddbe48f54f（GitHub synzro-dev/xhs-tests main）。
- 本轮分支 pilot-002a-capability-research（自 main f5e8e5e7 创建），成果目录 pilot-002a/；本地工作目录 ~/workspace/PILOT-002A/。
- 两 Skill SHA 与基线一致（见 skill_hashes.md），正式安装目录、V1.0.0 快照、EP06、PILOT-001 原包均不修改；不安装依赖、不下载模型、不改 API 配置、不发布 V1.1.0、本轮不生成新视频。
- Muse 调用机制：无独立运行时，完整读取 SKILL.md 并按规则执行；规则执行与真实外部调用证据分开登记（PILOT-001 教训）。
- 外部模型通道：DeepSeek-V4-Pro / GLM-5.2 经火山 Ark 连接器 custom.volcengine-ark（安心体验免费额度，绝不关闭、不付费）；Gemini 免费层 custom.gemini；WorkBuddy 无直连 NOT_CONFIGURED（需甲方爸爸转交）。
