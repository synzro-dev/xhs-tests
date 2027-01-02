# PILOT-001 Skill 版本与 SHA 核验（2027-01-02 01:14 CST 开跑时实测）

- 发布锚点（任务书给定）：975a4107cbf3676c9360e92cf6145d2877a13586
- 导演 Skill（技术 ID cinematic-director）
  - 任务书表列安装位置：.agents/skills/cinematic-director/ —— 本机该路径不存在（实测 ls 无此目录）
  - 实际安装位置：~/workspace/custom-skills/cinematic-director/（2027-01-02 V1.0.0 安装切换落点，与记忆记录一致）
  - SKILL.md：281 行 / 23302 字节
  - SHA256：03e828dbd1626b72ad02dee0d80b75e0fe05da2242bccf0e89ad327034d53d2d
  - 与发布基线记录前缀 03e828db 一致；内部技术版本 2.0.3（与套装 V1.0.0 为不同版本维度）
  - 卷首仍留 R06.8 PROPOSED 横幅（冻结内容未擅改，V1.0.1 清理项）
- 小也剧组 Skill（技术 ID xiaoye-juzu-skill）
  - 实际安装位置：~/workspace/custom-skills/xiaoye-juzu-skill/（与任务书一致）
  - SKILL.md：698 行 / 112072 字节
  - SHA256：3d33059e8bc721fbce16252e66ed3592f142e5a1c7ac10130f18d56f4d4755ae
  - 与发布基线记录前缀 3d33059e 一致；CORE 版本标注 V1.0.0-RC（基线 R06.8.3）
- 旧版备份：~/workspace/skill-backups/pre-v1.0.0-20270102/（含两套旧版，可回滚）
- 结论：两套 Skill SHA 与 V1.0.0 发布基线记录一致，可开跑；唯一偏差为导演 Skill 实际路径与任务书表列路径不同，已如实记录，不移动/不改名正式文件。
