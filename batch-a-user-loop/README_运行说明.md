# 批次A 普通用户闭环编排器 — 运行说明

> 依据：`~/workspace/user-first-production-r11/` 修订版 04/05/06（甲方批准批次A）。
> 模拟生成器：不耗真实预算、不生成图片视频；人物/场景/分镜为文字方案+占位标注，非真实生成。

## 运行命令（Python 3 标准库，零依赖）

```bash
cd ~/workspace/batch-a-user-loop
python3 orchestrator.py                    # 编排器自带演示（四确认全流程）
python3 simulations/run_simulations.py     # 五模拟 + 三负向实跑，生成报告与原始日志
python3 creative_c1/run_c1.py              # 四题材 C1 实证，生成汇总与原始日志
```

## 预期输出

- `orchestrator.py`：打印全流程日志（呈现/确认/自动推进）+ 终态 JSON，
  终态 `stage=PRODUCTION_PREP_DONE`、C1–C4 全部 `confirmed`、拦截 0。
- `run_simulations.py`：逐场景打印 PASS/FAIL 与断言数，末行 `ALL PASS 断言 39/39`，
  退出码 0；生成 `simulations/SIMULATION_REPORT.md` 与 `simulations/logs/*.log`（8 个）。
- `run_c1.py`：四题材逐行 PASS，末行 `ALL PASS`，退出码 0；
  生成 `creative_c1/C1_EVIDENCE.md` 与 `creative_c1/logs/*.log`（4 个）。

## 编排器能力（orchestrator.py）

输入模拟用户事件序列（`run_script`：idea / confirm / silence / modify /
authorize / attempt_advance / attempt_auth_expand / prior_preview_approve / backend），
自动执行：

| 规则 | 实现 |
|---|---|
| C1剧情/C2人物/C3场景/C4分镜分别确认 | 按对象分别登记；C2/C3 合并展示、分别请表态；只表态一项另一项保持未确认；整体表态「都行」可同时登记两项；先验镜肯定不登记为 C4 |
| 沉默≠同意 | 沉默暂停创作节点、登记等待确认（非批准）、只做无成本可逆准备、提醒至多一次 |
| 部分确认不越点 | 阶段前置确认表 `STAGE_REQUIRES`，缺一 fail-closed 拦截、状态不变、留证据 |
| 修改只重做受影响 | 对象依赖图传递闭包算失效范围；未受影响已确认不重审；前置重确认后只重呈受影响项 |
| 授权单次/项目级 | 默认单次只覆盖明确对象；明确表示才项目级（本项目该类）；单次扩展到其他人物/场景/剧情的尝试一律拦截 |
| 后台不请示 | Gate/SHA/模型/参数/提示词/审片/剪辑/归档只进后台日志 `asked_user=False`；向用户问题只允许 C1–C4 审美确认与关键问题（≤2） |
| 确认后自动继续 | 确认齐全自动进入下一阶段，无需用户再下「继续」指令 |

## 能力边界 L1 / L2 / L3（如实标注）

| 级别 | 本交付状态 |
|---|---|
| L1 已真实运行 | 本编排器状态机与五模拟+负向、四题材 C1 在**模拟事件序列**下实跑通过（报告+原始日志可复现）。仅此范围。 |
| L2 规则已写、未接入 | **SSCP 全部**（注册表/信封/机检/14×14 失效矩阵/单写者）仍为 PROPOSED，未接入真实生产链；本编排器的依赖失效是批次A模拟实现（对象级依赖图），不等同 SSCP 已生效、不是机器强制门禁在生产运行。正式 Skill 未修改。 |
| L3 需补工具/模型 | 真实人物/场景/分镜图生成与锚图验收、真实视频生成与审片返修、成片审美检查、可信启动器/签名凭证——均未在本交付内验证；文字占位不证明生成质量与成片好看。 |

## 文件清单

```
batch-a-user-loop/
├── orchestrator.py                  # 状态机编排器（标准库）
├── README_运行说明.md               # 本文件
├── simulations/
│   ├── run_simulations.py           # 五模拟+三负向实跑器
│   ├── SIMULATION_REPORT.md         # 实跑报告（脚本/预期/实际迁移/断言/拦截证据）
│   └── logs/*.log                   # 8 个原始日志（含输入脚本与终态快照）
└── creative_c1/
    ├── run_c1.py                    # 四题材 C1 实证运行器
    ├── C1_EVIDENCE.md               # 四题材汇总（创意/方案/关键问题/确认后状态）
    └── logs/*.log                   # 4 个原始日志
```
