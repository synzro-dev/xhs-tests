# AI短剧双Skill R04 第四轮独立审计包

请 ChatGPT 做第四轮独立审计：不要自行宣布冻结，逐项核对 R04 任务书的 P0/P1、20 项负向测试证据、唯一生产门禁执行器、D07 SHA 审批绑定、STALE 级联、复杂度阈值、双包一致性，并按 P0/P1/P2 输出问题与是否可冻结的建议。

## 阅读顺序
1. `05_FINAL_REPORT/R04整改报告.md`、`05_FINAL_REPORT/自测报告.md`、`05_FINAL_REPORT/未解决问题.md`
2. `03_Evidence/`（差异报告、SHA256 清单、test-logs/T01–T21.log 原始日志、失败码对照、双包一致性）
3. `01_Audit_Package/`（双 Skill 全文、Schema、Validator、测试 manifest/prompt）
4. `02_Deploy_Package/`（生产版双 Skill、`production/gate_executor.py` 唯一入口）
5. `04_EP06/`（五镜 PENDING_APPROVAL 待签清单，未签 SHA、未生成）

## 说明
- 本仓库为 R04 完整交付包的文本版（脱敏：本地绝对路径已替换，无密钥/账号信息），供在线阅读审计。
- 测试图片（jpg）与嵌套 zip 为二进制，未纳入仓库；其 SHA256 见 `03_Evidence/` 与 `05_FINAL_REPORT/SHA256SUMS.txt`，测试结论与原始日志完整保留。
- 唯一入口：`python3 production/gate_executor.py MANIFEST.json [--exec --authorized-by '甲方爸爸（制作人）' -- CMD]`
- EP06 五镜保持 PENDING_APPROVAL，未自动签署、未进入生成。
