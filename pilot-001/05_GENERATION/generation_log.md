# PILOT-001 生成日志

## 模式选择（重要）
- 工作站 8765 工作台实测仅支持 R2V（参考图生视频）与 I2V（首帧生视频）两种视频模式（前端 genMode 选项 r2v/i2v 实测），无纯文本 T2V 入口。
- 本项目为新题材、无既有定妆参考图。采用：FLUX.1 schnell 文生图生成每场景 1 张关键帧锚图（1344x768、steps 4、seed 20270102）→ H3 Ref2VA 六段式 R2V 生成（1344x768、length 96 帧=4.0s、steps 8、turbo LoRA minimax_h3_ref2v_turbo_4step_v0.1 强度1.0、seed 20270102）。
- T2VA 基础三字段因无执行入口不采用；此为环境约束下的真实选择，非跳过 Adapter。六段式词数机检：12 镜 detailed_description 365-446 词，全部在 350-500 内。
- 队列纪律：串行；先代表镜 A1-S2 验证链路，核对成片后再扩其余 11 镜；上限 12 镜，复测上限追加 6 镜。
- 资源：GPU RTX 4090 D 24GB，生成前已用 10456MiB（Ollama/ComfyUI 常驻，未卸载）；free 13.4GB 低于工作台 video 阈值 20GB（warn_only=true），按既有 EP06 同条件运行先例执行并全程监控，异常即停。

## 逐镜记录
| 镜号 | 关键帧 | 提交 | 完成 | 耗时 | 结果文件 | 状态 |
|---|---|---|---|---|---|---|
| A1-S2 | kf_A1.png（STUDIOIMG_20270102_012048_01_00001_.png，FLUX 约12s） | 01:21:58 | 01:27:15 | 320s | pilot001-A1-S2.mp4 | 成功（暗手传达弱 P1） |
| A1-S5 | kf_A1.png | 01:28:57 | 01:34:07 | ~310s | pilot001-A1-S5.mp4 | 成功（丙撞脸 CRITICAL，见 FAILURE-002） |
| A2-S2 | kf_A2.png | 01:36:19 | ~01:41:40 | ~320s | pilot001-A2-S2.mp4 | 成功（重复人物 CRITICAL，见 FAILURE-001） |
| A2-S4 | kf_A2.png | ~01:41:50 | ~01:47:10 | ~320s | pilot001-A2-S4.mp4 | 成功，双回头成立 |
| B1-S1 | kf_B1.png | ~01:47:20 | 01:52:40 | 320s | pilot001-B1-S1.mp4 | 成功，纵深成立 |
| B1-S5 | kf_B1.png | 01:52:40 | ~01:58:00 | ~320s | pilot001-B1-S5.mp4 | 成功，盯门成立 |
| B2-S1 | kf_B2.png | 01:58:21 | ~02:03:40 | ~320s | pilot001-B2-S1.mp4 | 成功（门缝光偏蓝 P1） |
| B2-S4 | kf_B2.png | 02:03:41 | ~02:09:00 | ~320s | pilot001-B2-S4.mp4 | 成功，水迹脚印成立 |
| C1-S4 | kf_C1.png | ~02:09:20 | ~02:14:40 | ~320s | pilot001-C1-S4.mp4 | 成功（男主年龄偏大，台词未 ASR 核） |
| C1-S5 | kf_C1.png | 02:14:42 | ~02:20:00 | ~320s | pilot001-C1-S5.mp4 | 成功，列车入画成立 |
| C2-S1 | kf_C2.png | 02:20:22 | 02:25:43 | 320s | pilot001-C2-S1.mp4 | 成功（人物居左镜像偏差 P1） |
| C2-S3 | kf_C2.png | 02:25:43 | 02:31:03 | 320s | pilot001-C2-S3.mp4 | 成功（手机伪文字 P1） |
| A2-S2-retest1 | kf_A2R.png（新锚图） | ~02:32:50 | ~02:38:10 | ~320s | pilot001-A2-S2-retest1.mp4 | 复测成功，重复人物消除 |
| A1-S5-retest1 | kf_A1.png | 02:38:13 | 02:43:33 | 320s | pilot001-A1-S5-retest1.mp4 | 复测成功，撞脸消除 |

首轮 12/12 产出，0 任务失败；复测 2 段（上限6内），两 CRITICAL 均消除。原始文件名与工作站 STUDIO_ 名对应见 parameters/workstation_state.json；本地副本 SHA256 见 MANIFEST。
