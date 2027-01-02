# FAILURE-REPORT-001 A2-S2 重复人物
- 原始场景：喜剧 A2 假装不在意，甲前景沙发、乙后景通道走来、绿植前景遮挡。
- 原始镜头设计：中景 LOCK，遮挡占画宽1/6，观众先于甲发现乙。见 02_COMEDY/A2/SHOT_CARDS.md。
- 原始提示词：05_GENERATION/prompts/A2-S2.txt（六段式，detailed 400词）。
- 失败视频：05_GENERATION/generated_videos/pilot001-A2-S2.mp4（保留原片）。
- 失败类别：D 模型执行（CHAR 重复人物）+ 关键帧锚图遮挡面积过大。
- 根因分析：关键帧 kf_A2.png 中绿植已占约40%画幅（FLUX 文生图未守住1/6约束），R2V 继承大遮挡；背景人物在行走中被复制为两人，人数锁（尾部连续性句）不足以抑制。
- 修正方案：单变量——只换关键帧锚图（新锚图强调 exactly two people、绿植仅极角落<1/6），提示词不变，隔离变量验证锚图根因。负责修正：导演 Skill（关键帧 brief）+ H3 Adapter。
- 是否复测：是，A2-S2-retest1。
- 复测结果：A2-S2-retest1 无重复人物（单乙入画），甲整理仪容与乙接近成立；绿植遮挡仍偏大但较原版收敛。CRITICAL 已消除，遮挡面积记 P2 残留。
