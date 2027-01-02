# PILOT-001 模型与工作站配置（2027-01-02 01:15-01:20 CST 实测）

## 通道实测
- Tailscale：Connected，本机 <cloud-tailscale-ip>；工作站 <workstation-host> = <workstation-tailscale-ip> 在线。
- 直连探活：8765 GET / 返回 HTTP 302（工作台在线）；8765 /api/progress 未带凭据返回 401 unauthorized（与 2026-12-16 记录一致，Token 在 Secure Vault，未读取明文）；8188 直连空回复（引擎只监听 127.0.0.1，符合预期）。
- SSH：经隧道代理 CONNECT + 既有驱动脚本 ws.sh（ts-proxy.py）以 <ssh-user>@<workstation-tailscale-ip> 私钥免密登录成功，主机名 <workstation-host>。云端调用 8765 走 SSH 本地侧（127.0.0.1），本地 /api/progress 无需 Token 可读。
- 端口监听：8765（127.0.0.1/ZeroTier/Tailscale）、8188（127.0.0.1，ComfyUI 引擎）、11434（127.0.0.1，Ollama，未卸载、未触碰）。

## GPU / 磁盘
- NVIDIA GeForce RTX 4090 D，24564 MiB；实测已用 10456 MiB、利用率 0%（Ollama+ComfyUI 常驻占用，未擅自卸载任何服务）。
- ComfyUI system_stats：vram_total 25756696576 B，vram_free 6683595143 B（约 6.2 GiB 空闲，含缓存口径）。
- 磁盘：C 盘 Free 约 1.97 TB，D 盘 Free 约 0.95 TB，空间充足。

## 生成队列状态
- 8765 /api/progress：running=false，上一单 ep06gpt-S10-take1 已于 22:23:08 完成（ok=true），队列空闲。本轮不触碰 EP06 任何资产，仅读队列状态确认无占用。

## H3 模型与工作流（既有实测口径 + 本轮沿用参数）
- 引擎：MiniMax H3（本地 ComfyUI，8765 工作台入口，8188 引擎）。
- 已验证参数基线（预告 v2 / 六段驱动实测）：mode r2v、1344x768、length 96 帧（24fps=4.0s）、steps 8、ref_image_size match、video LoRA minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors 强度 1.0；单段纯生成约 315-330 秒（横屏口径），竖屏 768x1344/240帧约 17 分钟——本轮选横屏 96 帧以适配 4-6 秒要求与资源安全。
- 本轮新项目无定妆参考图，生成模式（T2VA 基础三字段 vs Ref2VA 六段）选择与理由见各项目 H3_PROMPT_PACK 与 05_GENERATION/generation_log.md；模式可用性以工作台实际接口核查为准，不假设。
- 禁止项执行情况：未下载任何模型/LoRA/依赖，未升级 ComfyUI/节点，未卸载 Ollama，未修改正式 Skill 与 EP06 资产。
