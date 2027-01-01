# 导演 Skill 2.0 审计包（director2-audit）

当前实际调用版 Version 2.0.0。给独立审计方（ChatGPT）阅读。

## 阅读顺序
1. `SKILL.md` — 主入口：六问、决策优先级、调用规则（新剧本全链 / 单镜分类 / 成片四层评审）
2. `references/coverage-director.md` — 模块A 镜头覆盖导演
3. `references/performance-director.md` — 模块B 演员表演导演
4. `references/action-director.md` — 模块C 动作导演
5. `references/editing-director.md` — 模块D 剪辑导演
6. `references/d11-*.md` ~ `d15-*.md` — 原有 D11-D15（运镜/调度/镜头组/QC/一致性）
7. `templates/director-shot-card.md` — 统一导演镜头卡
8. `evals/director-capability-evals.md` — 十项评测（1-10分附视频证据）
9. `EP06-test/` — EP06 三段导演设计/提示词/评分（旧版基准评分，新版视频未生成、未冒充验证）
10. 其余 references/templates/evals、CHANGELOG.md、MANIFEST.md

## 状态如实标注
- 四模块+镜头卡+评测已实际落入 Skill 文件，非升级计划。
- EP06 三段新版视频尚未生成（待制作人批准），评分为旧版基准+设计预期。
- EP06 五镜返修先验已生成待制作人目判；不擅自批准、不冻结。
- 本包为脱敏文本版：本地绝对路径已替换，扫描无密钥/邮箱/私钥；versions/ 旧备份未纳入。
