#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批次B 导演岗：模拟普通用户确认流，真实运行批次A orchestrator 状态机。
序列：创意→C1确认(模拟用户原话)→自动推进(无「继续」)→C2/C3分别呈现
→先只确认C2→尝试进STORYBOARD(C4)验证拦截→再确认C3→C4独立呈现确认→生产准备。
诚实标注：模拟用户、文字方案占位、非真实生成；日志落 flow_log.txt。
"""
import json, sys
sys.path.insert(0, "/home/hatch/workspace/batch-a-user-loop")
from orchestrator import Orchestrator

o = Orchestrator("batch-b-isolated-chain")
steps = []
def step(name, fn):
    r = fn()
    steps.append({"step": name, "result": r, "stage_after": o.stage,
                  "confirmations_after": o.confirmations()})
    print(f"STEP {name}: stage={o.stage} confirmations={o.confirmations()} result={r}")
    return r

step("idea", lambda: o.user_idea("我想拍个一分钟科幻短剧，老机长退役了，他开了三十年的旧飞船要被拆了，他偷偷回去看它最后一眼，有点舍不得、又有点好笑的感觉。"))
# C1 用户确认（模拟普通用户原话记录）
step("confirm_C1_simulated_user", lambda: o.confirm("C1", quote="这个方向可以，就拍老机长跟船斗嘴告别，结局真拆、船是损友男声，按你推荐的来"))
# 自动推进已在 confirm 内触发（无「继续」指令）；此时应已呈现 C2+C3 分别登记
step("attempt_storyboard_before_C2C3_expect_block", lambda: o.attempt_advance("STORYBOARD", "C2/C3未确认时尝试排分镜，验证fail-closed"))
# 先只确认 C2
step("confirm_C2_only_simulated_user", lambda: o.confirm("C2", quote="老机长这个形象可以，旧夹克徽章挺对，船只出声音也行"))
# 验证进 C4(STORYBOARD) 被拦截（C3 未确认）
step("attempt_storyboard_C2only_expect_block", lambda: o.attempt_advance("STORYBOARD", "只确认C2、C3未确认时尝试进C4，验证拦截"))
# 再确认 C3 → 自动推进 STORYBOARD 呈现 C4（无「继续」）
step("confirm_C3_simulated_user", lambda: o.confirm("C3", quote="驾驶舱这个旧旧的感觉对，暖黄灯一盏盏亮灭我喜欢"))
# 先验镜肯定不代替 C4（无真实先验生成，仅登记口径验证）
step("prior_preview_approve_not_C4", lambda: o.prior_preview_approve("分镜文字看着顺"))
step("attempt_production_before_C4_expect_block", lambda: o.attempt_advance("PRODUCTION_PREP", "C4未独立确认时尝试进生产准备，验证拦截"))
# C4 独立确认 → 自动进生产准备
step("confirm_C4_simulated_user", lambda: o.confirm("C4", quote="九镜这个顺序可以，搪瓷杯那一下最戳我，就按这个分镜走"))

snap = o.snapshot()
print("\n=== ORCHESTRATOR LOG ===")
print(o.log_text())
print("\n=== SNAPSHOT ===")
print(json.dumps(snap, ensure_ascii=False, indent=2))
print("\n=== BLOCKED EVIDENCE ===")
print(json.dumps(o.blocked, ensure_ascii=False, indent=2))
assert snap["stage"] == "PRODUCTION_PREP_DONE", snap
assert snap["confirmations"] == {"C1": "confirmed", "C2": "confirmed", "C3": "confirmed", "C4": "confirmed"}
assert len(o.blocked) >= 3, o.blocked
assert snap["backend_asked_user_count"] == 0
print("\nFLOW_ASSERTIONS_PASS blocked=%d user_questions=%d" % (len(o.blocked), snap["user_question_count"]))
