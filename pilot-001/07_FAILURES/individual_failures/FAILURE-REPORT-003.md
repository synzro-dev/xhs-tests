# FAILURE-REPORT-003 其余质量问题汇总（P1，未复测）
- A1-S2 暗手传达弱（ACT）：礼让手势成立，桌下暗手接近不明显。根因：中景深焦下暗手面积小、动作幅度被模型收敛。改进方向：暗手改走桌面下缘可见区或加 Insert 镜（设计已有 A1-S3 未生成）。不复测理由：复测预算优先 CRITICAL 两镜；记 CHANGE_PROPOSAL。
- B2-S1 门缝霓虹蓝（LGT）：冷光被模型饱和化。改进：提示词写 pale cold white, never saturated blue。
- C2-S1 人物居左比例大（构图偏差）：锚图构图与设计镜像。改进：关键帧 brief 写死人物画面百分比位置并验收锚图后再生成。
- C2-S3 手机伪文字（ART）：屏幕未虚化。改进：屏幕朝向偏转+明确 blank blurred screen no keyboard。
- C1-S4 男主年龄偏大（关键帧锚图）：FLUX 锚图人物约50岁与设定34岁不符，R2V 继承。改进：锚图验收环节查年龄/服装/左右位，不合格先重出锚图。
