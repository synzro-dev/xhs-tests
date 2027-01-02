# PILOT-002A 基线核验（2027-01-02 开跑实测）

- V1.0.0 发布 Commit：975a4107cbf3676c9360e92cf6145d2877a13586（GitHub synzro-dev/xhs-tests）
- PILOT-001 审计 Commit：f5e8e5e7ad4bd5ae6db625ecf71ee3ddbe48f54f（报告 996035c5 + 视频 f5e8e5e7）
- 导演 Skill（cinematic-director）实际路径 ~/workspace/custom-skills/cinematic-director/，SKILL.md SHA256 03e828dbd1626b72ad02dee0d80b75e0fe05da2242bccf0e89ad327034d53d2d
- 小也剧组 Skill（xiaoye-juzu-skill）实际路径 ~/workspace/custom-skills/xiaoye-juzu-skill/，SKILL.md SHA256 3d33059e8bc721fbce16252e66ed3592f142e5a1c7ac10130f18d56f4d4755ae
- 与 V1.0.0 基线一致，未修改。Muse 调用机制：无独立运行时，完整读取 SKILL.md 并按规则执行，调用证据以落盘日志为准。
- 外部模型已配置通道（PILOT-001 对照组实测可用）：DeepSeek-V4-Pro/GLM-5.2 经火山 Ark 连接器（安心体验免费额度），Gemini 免费层经 custom.gemini 连接器；WorkBuddy 需甲方爸爸转交，无直连通道。
