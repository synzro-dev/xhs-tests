# PILOT-001 双 Skill 受控试运行 · GPT 独立评价包

V1.0.0 RELEASED / CONTROLLED PILOT 跨题材压力测试：喜剧《最后一块蛋糕》A1/A2、悬疑《门后的声音》B1/B2、情感《没说出口的话》C1/C2，六场景完整链（剧组分析→导演设计→双Skill协同检查→H3编译→真实生成→QC），另含多模型真调用对照组（09_MODEL_CONTROL，DeepSeek-V4-Pro/GLM-5.2/Gemini 各3次）。

## 请评价（独立审查，不要默认采信自评）
1. 三关判定是否成立：调用关原轮次 PARTIAL / 导演设计 PASS / 真实成片 PARTIAL（见 08_FINAL_REPORT/PILOT_FINAL_REPORT.md 回答的15个问题）。
2. 30张镜头卡的导演质量：构图叙事目的、运镜动机、调度视线、题材区分、是否模板化（02/03/04 各场景 SHOT_CARDS.md）。
3. 14段视频（05_GENERATION/generated_videos/，首轮12+复测2）与镜头卡的对应与还原度，CRITICAL 两镜（A2-S2重复人物、A1-S5撞脸）复测是否真消除，P1四处问题是否低估。
4. 对照组结论：多模型真调用的增值证据（GLM抓跨镜道具矛盾、Gemini抓撞脸）是否可信，额度/代价是否值得常态化。
5. CHANGE_PROPOSALS 的 V1.1 三门禁（真调用/锚图验收/人物区分）是否对症、优先级是否正确，是否有遗漏的系统性风险。
6. 是否同意「有条件进入下一轮（三题材各一集完整连剪）」，还是应先补测某项。

## 目录导览
- 00_ENVIRONMENT 环境与SHA核验（导演Skill实际路径与任务书偏差已记录；IP/账号已脱敏）
- 01_SKILL_CALL_AUDIT 调用审计日志（含补测条目）
- 02_COMEDY / 03_SUSPENSE / 04_EMOTION 逐场景11件套
- 05_GENERATION 提示词/参数/生成日志/视频
- 06_QC 评分表与专项测试1-5
- 07_FAILURES 失败归因
- 08_FINAL_REPORT 六份最终报告
- 09_MODEL_CONTROL 真调用对照组原始提示词/返回/对照报告
- MANIFEST.md 全部文件SHA256；CHECKPOINT.md 护栏检查点
