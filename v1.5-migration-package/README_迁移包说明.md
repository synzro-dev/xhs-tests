# AI短剧导演视频工作台 V1.5 完整迁移包
正式版 V1.5（2027-01-02 发布，补丁 a9507d6a，证据收尾 b3d9e512）；V1.0 STABLE BASELINE 回滚基线随包。
导演 SKILL.md SHA256 3312edb8e1c256425bc8cf84d18583d5523815c0eae2f98c33df5df28abd5f47
编剧 SKILL.md SHA256 55df2ce66d383d7148f045ef980fb697851c63848d4db4555c1e48074463d692
## 目录
- skills/cinematic-director/ 导演Skill完整（含references/templates/evals）
- skills/xiaoye-juzu-skill/ 编剧/剧组Skill完整（含references/skill.yaml）
- rollback-v1.0/ V1.0完整基线+ROLLBACK.md+SHA清单
- docs/ 安装配置验证排障/能力边界/验收任务书/V1.5交付报告
- workstation/部署清单与协议.md 工作站硬件/软件模型/远程连接/显存铁律/验收步骤（脱敏，无IP/账号/密钥）
- MANIFEST_SHA256.txt 全包校验；check_integrity.py 依赖完整性检查
## 发现/加载/调用
将 skills/ 两目录复制到新账号 custom-skills 目录（Muse: ~/workspace/custom-skills/），保持目录名 cinematic-director 与 xiaoye-juzu-skill 不变；新会话中按任务描述自动匹配加载，或显式点名调用。剧组=总制片/编剧调度，导演=创作中枢；剧组锁稿后交导演做分镜，导演不改锁稿台词，联动带台词原文+VOICE_LOCK。
## 交互协议（随包生效）
自然语言创意入口；C1剧情/C2人物图/C3场景图/C4分镜图四确认分别登记；普通可逆自主推进不需反复"继续"；沉默≠同意；授权默认单次不扩展。详见两Skill references/interaction-protocol-v15.md。
