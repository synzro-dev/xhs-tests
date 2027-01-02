# D01–D10 标准中间产物模板索引（2027-01-01 制作人批准实施）
> 四层架构：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER。当前PROFILE默认MODEL ADAPTER:H3，输出完整六段式H3 Prompt Pack；通用规则不含模型专属强制。

正式交付用 D01–D10（统一文件头：编号/版本/集场/输入版本/日期/制作状态/
审核状态/修改记录/关联镜号；状态机 DRAFT→REVIEW→APPROVED，退回 REVISION，
否决 REJECTED，APPROVED 只有制作人明示）。

| 编号 | 模板 | 阶段/关卡 | 旧模板对应（起草辅助） |
|---|---|---|---|
| D01 | EPxx-D01-director-book-v1.0.md | P2 / G1-A（§45.1） | director-book.md |
| D02 | EPxx-D02-emotional-beats-v1.0.md | P2 / G1-A（§45.1） | —（新建） |
| D03 | EPxx-D03-visual-strategy-v1.0.md | P3 / G1-A（§45.1） | —（新建） |
| D04 | EPxx-D04-blocking-v1.0.md | P4 / G1-B（§45.1） | blocking-sheet.md |
| D05 | EPxx-D05-shot-plan-v1.0.md | P5 / G1-B（§45.1） | shot-plan.csv |
| D06 | EPxx-D06-movement-register-v1.0.md | P5 / G1-B（§45.1） | movement-exception-register.csv |
| D07 | EPxx-D07-keyframe-pack-v1.0.md | P6 / G1-C（§45.1） | keyframe-brief.md |
| D08 | D08-universal-shot-card.md（通用输入）→ EPxx-D08-H3-prompt-pack-v1.0.md（H3编译输出，当前默认） | P7 / G2-A（§45.1） | h3-shot-prompt.md（H3专属） |
| D09 | EPxx-D09-shot-QC-v1.0.md | P9 / G2-B（§45.1） | cinematic-qc.md |
| D10 | EPxx-D10-episode-director-review-v1.0.md | P10 / G3-A/G3-B（§45.1） | —（新建） |

存放：各集现有目录的导演子目录，不建冲突生产根目录；命名
`EPxx-D01-director-book-v1.0.md` … `EPxx-D10-episode-director-review-v1.0.md`。
D08 硬规：台词原文 `<d>[Chinese]台词</d>` + VOICE_LOCK，空/纯标点台词
gate_check 机检 P0 BLOCK（EP06 脱敏事故修复）。
