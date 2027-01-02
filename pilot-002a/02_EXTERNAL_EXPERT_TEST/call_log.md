# 外部专家真实调用日志（PILOT-002A，2027-01-02）
原始提示词存 raw_calls/，原始返回存 raw_outputs/。密钥不落盘。WorkBuddy NOT_CONFIGURED（无直连）；无模拟调用。

| Call ID | 时间(CST) | Provider | Model ID | 岗位/测试 | 输入 | 入口 | 状态 | Usage | 耗时 | 采纳 |
|---|---|---|---|---|---|---|---|---|---|---|
| 002A-A1 | 09:00 | 火山Ark | deepseek-v4-pro-ga-260813 | A编剧/测试A盲评 | testA_prompt.txt(剧本全文) | ark_chat.py | 成功 | 13163 tok | 3m25s | 见裁决日志 |
| 002A-A2 | 09:04 | 火山Ark | glm-5-2-260617 | A编剧/测试A盲评(同题) | testA_prompt.txt | ark_chat.py | 成功 | 6690 tok | 1m17s | 见裁决日志 |
| 002A-B1 | 09:06 | 火山Ark | glm-5-2-260617 | C导演/测试B | testB_prompt.txt | ark_chat.py | 成功 | 6625 tok | 1m12s | 见裁决日志 |
| 002A-B2 | 09:07 | Google免费层 | gemini-3.5-flash-lite | C导演/测试B(同题) | testB_prompt.txt | gemini.py | 成功 | 2010 tok | 6s | 见裁决日志 |
| 002A-C1 | 09:08 | Google免费层 | gemini-3.5-flash-lite | D审片/测试C A2-S2原版 | contact_A2-S2.png(4帧拼图)+镜头卡摘要 | gemini.py --image | 成功 | 2435 tok | 7s | 见裁决日志 |
| 002A-C2 | 09:08 | Google免费层 | gemini-3.5-flash-lite | D审片/测试C A1-S5原版 | contact_A1-S5.png(4帧拼图)+镜头卡摘要 | gemini.py --image | 成功 | 2401 tok | 6s | 见裁决日志 |

说明：测试C实际接收形态=关键帧拼图（每秒1帧×4），不是完整视频，报告中如实标注；Gemini通道不支持直接视频输入。测试A/B外部模型未看Claude独立结论（盲评）。PILOT-001对照组9次调用为 HISTORICAL_REFERENCE，不计入本轮。
