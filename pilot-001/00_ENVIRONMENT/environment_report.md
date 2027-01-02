# PILOT-001 环境报告（开跑时实测，2027-01-02 01:14 CST）

- 执行端：Muse 云端 VM（Linux），工作目录 /home/hatch
- 云端磁盘：150G 总量，114G 可用（25% 已用）
- 云端内存：7.8Gi 总量，约 0.56Gi available（紧；重活串行，不靠删记忆腾空间）
- 云端 CPU：4 核；云端无 GPU（生成走用户工作站）
- 工作站（据既有交接记录，待本轮实测复核）：RTX 4090 D 24GB；ComfyUI 工作台 8765、引擎 8188、Ollama 11434；MiniMax H3 Ref2VA 锁身份 + FL2VA 首帧锁；8765 本地 POST 需 X-Requested-With: fetch 头；连接走 Tailscale+SSH（云端 ZeroTier 已放弃）；Ollama 不得自动卸载；大下载须先经甲方爸爸批准。
- H3 实测口径（既有记录）：768x1344、240 帧、8 步约 17 分 19 秒/镜、峰值显存约 24GB。本轮 4-6 秒片段耗时以实测为准，不预估承诺。
- 待实测：Tailscale 在线、SSH 可达、8765/8188 响应、GPU/显存占用、H3 模型文件与工作流版本——由执行子代理在本轮核验并回填 model_configuration.md；不可达则生成关记 NOT_EXECUTED 并保留证据，不伪造。
