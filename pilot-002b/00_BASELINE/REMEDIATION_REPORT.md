# PILOT-002B 开跑前整改报告（2027-01-02，G1 阶段）
基线：002A审计 3269322509ac5ce19e99420154d231bc45d7b7f7；V1.0.0 975a4107cbf3676c9360e92cf6145d2877a13586。整改登记只在本目录，不回改 002A 原包。

## a) 002A MANIFEST 两个关键帧文件登记问题
核查方法：脚本复算 PILOT-002A/MANIFEST.md 44 条登记 vs 本地实际 44 文件，SHA256/大小逐条一致，本地无缺失。
问题定位：MANIFEST 登记了 02_EXTERNAL_EXPERT_TEST/materials/contact_A1-S5.png（699537B）与 contact_A2-S2.png（595272B），但 GitHub 推送走文本快照通道（二进制不入快照），实际推送 43 个文本文件，两张 PNG 未随包上仓。审计方按 MANIFEST 在仓内找文件会判定缺失——登记与仓内实物不一致。
正确登记应为：MANIFEST 对二进制文件标注「本地留存/未随文本快照推送，SHA 以本地为准」，或经网页上传补推后更新登记。本轮更正记录在此；002B 的 MANIFEST 对每文件标注 pushed/local-only，推送后按仓内实物复核再定稿。

## b) 002A 模型调用对账
6 次真调用逐条核：call_log 登记的输入文件（raw_calls/testA_prompt.txt、testB_prompt.txt、testC 两份 prompt+两张 contact PNG）、输出文件（raw_outputs/ 对应 md/json+usage/err）、usage 数字与 usage 文件内容一致（A1 13163 / A2 6690 / B1 6625 / B2 2010 / C1 2435 / C2 2401 tok），状态全成功，WorkBuddy NOT_CONFIGURED、B 统筹无独立轮均如实登记。不一致项：①call_log 未登记输入 SHA256（本轮台账补齐字段）；②testC 输入含 PNG 但仓内缺失（见 a）；③耗时为人工记录无机检时间戳（本轮台账用脚本计时）。

## c) 机器可检查台账
05_EXPERT_CALLS/call_ledger.csv + validate_ledger.py：字段完整性、prompt/output 文件存在性、input_sha256 复算、status 枚举校验。本轮新调用全部经脚本计时入账。

## d) 审片提示词资产核对
05_EXPERT_CALLS/REVIEW_PROMPT_ASSET_CHECKLIST.md：发送前逐项核人物卡/服装卡/道具卡/性别/角色/身份串，核对人/时间/结果必填，任一不一致禁止发送。

## e) 人工审批记录
04_APPROVALS/APPROVAL_RECORD_TEMPLATE.md + approvals.csv（G1-G5 台账，含审批人/文件版本/SHA256/结论/时间/驳回原因）。G1 行已预登记为 PENDING。
